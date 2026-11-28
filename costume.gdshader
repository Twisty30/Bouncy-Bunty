// Bear Shop costumes (see skins.gd). The bear sprite still draws its own 32 x 32 frames, but
// every pixel comes from the costume's sheets, which use the same layout at twice the size.
// So a costume has double the detail while its size, squash, hats and afterimages stay the
// bear's. glow adds a pulsing green aura, a green sheen and a shine that sweeps across.
shader_type canvas_item;
uniform sampler2D walk_hd : filter_nearest;   // little-bear-walk.png's layout at 2x
uniform sampler2D idle_hd : filter_nearest;   // little-bear-idle.png's layout at 2x
uniform vec4 glow_color : source_color = vec4(0.3, 1.0, 0.42, 1.0);
uniform float glow = 0.0;
varying vec4 tint;

void vertex() {
	tint = COLOR;
}

vec4 hd(vec2 uv, bool walk) {
	return walk ? texture(walk_hd, uv) : texture(idle_hd, uv);
}

void fragment() {
	// the walk sheet is 4 frames wide (128 px), the idle sheet one (32 px)
	bool walk = TEXTURE_PIXEL_SIZE.x < 1.0 / 64.0;
	vec2 px = walk ? vec2(1.0 / 256.0, 1.0 / 64.0) : vec2(1.0 / 64.0);
	vec4 c = hd(UV, walk);
	float pulse = 0.5 + 0.5 * sin(TIME * 3.0);
	vec3 g = glow_color.rgb;
	if (glow > 0.0) {
		if (c.a > 0.0) {
			float lum = dot(c.rgb, vec3(0.299, 0.587, 0.114));
			// green light washing over the darker parts
			c.rgb += g * (0.08 + 0.08 * pulse) * glow * (1.0 - lum);
			// a shine sweeping diagonally across
			float band = smoothstep(0.88, 1.0, sin((FRAGCOORD.x + FRAGCOORD.y) * 0.03 - TIME * 2.5));
			c.rgb = min(c.rgb + g * 0.5 * band * glow, vec3(1.0));
			// the white outline glows green
			if (min(c.r, min(c.g, c.b)) > 0.9) {
				c.rgb = mix(vec3(1.0), g, (0.3 + 0.3 * pulse) * glow);
			}
		} else {
			// soft aura around him
			float a = 0.0;
			for (int i = -3; i <= 3; i++) {
				for (int j = -3; j <= 3; j++) {
					float d = length(vec2(float(i), float(j)));
					a = max(a, hd(UV + vec2(float(i), float(j)) * px, walk).a * (1.0 - d / 4.5));
				}
			}
			c = vec4(g, a * (0.4 + 0.35 * pulse) * glow);
		}
	}
	COLOR = c * tint;
}
