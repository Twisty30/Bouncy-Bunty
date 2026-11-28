// Bear Shop fur colours: recolours the bear sprite (see skins.gd).
shader_type canvas_item;
uniform float hue = 0.0;
uniform float sat = 1.0;
uniform float val = 1.0;
uniform float rainbow = 0.0;
uniform float shine = 0.0;
// DOOMSDAY skin: an iron face mask under a green hood, an iron-and-green body, glowing green
// eyes and a pulsing green aura where the white outline was.
uniform float doom = 0.0;
varying vec4 tint;

vec3 rgb2hsv(vec3 c) {
	vec4 K = vec4(0.0, -1.0 / 3.0, 2.0 / 3.0, -1.0);
	vec4 p = mix(vec4(c.bg, K.wz), vec4(c.gb, K.xy), step(c.b, c.g));
	vec4 q = mix(vec4(p.xyw, c.r), vec4(c.r, p.yzx), step(p.x, c.r));
	float d = q.x - min(q.w, q.y);
	return vec3(abs(q.z + (q.w - q.y) / (6.0 * d + 1.0e-10)), d / (q.x + 1.0e-10), q.x);
}

vec3 hsv2rgb(vec3 c) {
	vec3 p = abs(fract(c.xxx + vec3(1.0, 2.0 / 3.0, 1.0 / 3.0)) * 6.0 - 3.0);
	return c.z * mix(vec3(1.0), clamp(p - 1.0, 0.0, 1.0), c.y);
}

void vertex() {
	tint = COLOR;
}

void fragment() {
	vec4 tex = texture(TEXTURE, UV);
	vec3 c = tex.rgb;
	float lo = min(c.r, min(c.g, c.b));
	float hi = max(c.r, max(c.g, c.b));
	if (doom > 0.5 && tex.a > 0.0) {
		// rows 0-23 of the 32 x 32 bear frame are the head, the rest is the body
		float row = floor(UV.y / TEXTURE_PIXEL_SIZE.y);
		bool head = mod(row, 32.0) < 23.5;
		bool brow = mod(row, 32.0) < 17.5;   // ears and forehead: always under the hood
		float pulse = 0.5 + 0.5 * sin(TIME * 4.0);
		if (lo >= 0.95) {
			// outline: a glowing green aura
			c = mix(vec3(0.1, 0.7, 0.25), vec3(0.6, 1.0, 0.55), pulse);
		} else if (hi <= 0.04) {
			// eyes behind the mask glow; the rest of the black stays dark
			c = head ? mix(vec3(0.45, 1.0, 0.45), vec3(0.9, 1.0, 0.8), pulse) : c;
		} else {
			float lum = dot(c, vec3(0.299, 0.587, 0.114));
			bool light = lum > 0.4;
			if (head) {
				c = (light && !brow) ? vec3(0.62, 0.66, 0.7) * (0.75 + lum * 0.5)   // iron mask
					: vec3(0.1, 0.42, 0.16) * (0.6 + lum * 1.6);          // green hood
			} else {
				c = light ? vec3(0.14, 0.55, 0.22) * (0.7 + lum * 0.6)   // green tunic
					: vec3(0.3, 0.32, 0.36) * (0.6 + lum * 1.6);          // iron armour
			}
			c += vec3(0.05, 0.22, 0.08) * pulse * 0.5;   // green light spilling over
			if (shine > 0.0) {
				float band = smoothstep(0.9, 1.0, sin((FRAGCOORD.x + FRAGCOORD.y) * 0.035 - TIME * 3.0));
				c = min(c + band * shine, vec3(1.0));
			}
		}
	}
	// the white outline and the black eyes stay as they are
	else if (lo < 0.95 && hi > 0.04) {
		vec3 h = rgb2hsv(c);
		h.x = fract(h.x + hue + rainbow * (TIME * 0.35 + FRAGCOORD.y * 0.006));
		h.y = clamp(h.y * sat, 0.0, 1.0);
		h.z = clamp(h.z * val, 0.0, 1.0);
		c = hsv2rgb(h);
		if (shine > 0.0) {
			float band = smoothstep(0.9, 1.0, sin((FRAGCOORD.x + FRAGCOORD.y) * 0.035 - TIME * 3.0));
			c = min(c + band * shine, vec3(1.0));
		}
	}
	COLOR = vec4(c, tex.a) * tint;
}
