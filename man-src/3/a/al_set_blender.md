---
title: "al_set_blender(3)"
name: "al_set_blender"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_set_blender/"
description: "al_set_blender – Allegro 5 API"
---

<p>al_set_blender – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_set_blender(int op, int src, int dst)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Sets the function to use for blending for the current thread.</p>
<p>Blending means, the source and destination colors are combined in drawing operations.</p>
<p>Assume the source color (e.g. color of a rectangle to draw, or pixel of a bitmap to draw) is given as its red/green/blue/alpha components (if the bitmap has no alpha it always is assumed to be fully opaque, so 255 for 8-bit or 1.0 for floating point): <i>s = s.r, s.g, s.b, s.a</i>. And this color is drawn to a destination, which already has a color: <i>d = d.r, d.g, d.b, d.a</i>.</p>
<p>The conceptional formula used by Allegro to draw any pixel then depends on the op parameter:</p>
<dl> 
<dt>•</dt> 
<dd>ALLEGRO_ADD</dd>
<dd> <pre>   r = d.r * df.r + s.r * sf.r
   g = d.g * df.g + s.g * sf.g
   b = d.b * df.b + s.b * sf.b
   a = d.a * df.a + s.a * sf.a
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>ALLEGRO_DEST_MINUS_SRC</dd>
<dd> <pre>   r = d.r * df.r - s.r * sf.r
   g = d.g * df.g - s.g * sf.g
   b = d.b * df.b - s.b * sf.b
   a = d.a * df.a - s.a * sf.a
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>ALLEGRO_SRC_MINUS_DEST</dd>
<dd> <pre>   r = s.r * sf.r - d.r * df.r
   g = s.g * sf.g - d.g * df.g
   b = s.b * sf.b - d.b * df.b
   a = s.a * sf.a - d.a * df.a
    </pre> </dd></dl> <p>Valid values for the factors sf and df passed to this function are as follows, where s is the source color, d the destination color and cc the color set with al_set_blend_color(3alleg5) (white by default)</p>
<dl> 
<dt>•</dt> 
<dd>ALLEGRO_ZERO</dd>
<dd> <pre>   f = 0, 0, 0, 0
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>ALLEGRO_ONE</dd>
<dd> <pre>   f = 1, 1, 1, 1
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>ALLEGRO_ALPHA</dd>
<dd> <pre>   f = s.a, s.a, s.a, s.a
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>ALLEGRO_INVERSE_ALPHA</dd>
<dd> <pre>   f = 1 - s.a, 1 - s.a, 1 - s.a, 1 - s.a
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>ALLEGRO_SRC_COLOR (since: 5.0.10, 5.1.0)</dd>
<dd> <pre>   f = s.r, s.g, s.b, s.a
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>ALLEGRO_DEST_COLOR (since: 5.0.10, 5.1.8)</dd>
<dd> <pre>   f = d.r, d.g, d.b, d.a
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>ALLEGRO_INVERSE_SRC_COLOR (since: 5.0.10, 5.1.0)</dd>
<dd> <pre>   f = 1 - s.r, 1 - s.g, 1 - s.b, 1 - s.a
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>ALLEGRO_INVERSE_DEST_COLOR (since: 5.0.10, 5.1.8)</dd>
<dd> <pre>   f = 1 - d.r, 1 - d.g, 1 - d.b, 1 - d.a
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>ALLEGRO_CONST_COLOR (since: 5.1.12, not supported on OpenGLES 1.0)</dd>
<dd> <pre>   f = cc.r, cc.g, cc.b, cc.a
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>ALLEGRO_INVERSE_CONST_COLOR (since: 5.1.12, not supported on OpenGLES 1.0)</dd>
<dd> <pre>   f = 1 - cc.r, 1 - cc.g, 1 - cc.b, 1 - cc.a
    </pre> </dd></dl> <p>Blending examples:</p>
<p>So for example, to restore the default of using premultiplied alpha blending, you would use:</p>
<dl> 
 
<dd> <pre>al_set_blender(ALLEGRO_ADD, ALLEGRO_ONE, ALLEGRO_INVERSE_ALPHA);
    </pre> </dd>
</dl>
<p>As formula:</p>
<dl> 
 
<dd> <pre>r = d.r * (1 - s.a) + s.r * 1
g = d.g * (1 - s.a) + s.g * 1
b = d.b * (1 - s.a) + s.b * 1
a = d.a * (1 - s.a) + s.a * 1
    </pre> </dd>
</dl>
<p>If you are using non-pre-multiplied alpha, you could use</p>
<dl> 
 
<dd> <pre>al_set_blender(ALLEGRO_ADD, ALLEGRO_ALPHA, ALLEGRO_INVERSE_ALPHA);
    </pre> </dd>
</dl>
<p>Additive blending would be achieved with</p>
<dl> 
 
<dd> <pre>al_set_blender(ALLEGRO_ADD, ALLEGRO_ONE, ALLEGRO_ONE);
    </pre> </dd>
</dl>
<p>Copying the source to the destination (including alpha) unmodified</p>
<dl> 
 
<dd> <pre>al_set_blender(ALLEGRO_ADD, ALLEGRO_ONE, ALLEGRO_ZERO);
    </pre> </dd>
</dl>
<p>Multiplying source and destination components</p>
<dl> 
 
<dd> <pre>al_set_blender(ALLEGRO_ADD, ALLEGRO_DEST_COLOR, ALLEGRO_ZERO)
    </pre> </dd>
</dl>
<p>Tinting the source (like al_draw_tinted_bitmap(3alleg5))</p>
<dl> 
 
<dd> <pre>al_set_blender(ALLEGRO_ADD, ALLEGRO_CONST_COLOR, ALLEGRO_ONE);
al_set_blend_color(al_map_rgb(0, 96, 255)); /* nice Chrysler blue */
    </pre> </dd>
</dl>
<p>Averaging source and destination pixels</p>
<dl> 
 
<dd> <pre>al_set_blender(ALLEGRO_ADD, ALLEGRO_CONST_COLOR, ALLEGRO_CONST_COLOR);
al_set_blend_color(al_map_rgba_f(0.5, 0.5, 0.5, 0.5));
    </pre> </dd>
</dl>
<p>As formula:</p>
<dl> 
 
<dd> <pre>r = d.r * 0 + s.r * d.r
g = d.g * 0 + s.g * d.g
b = d.b * 0 + s.b * d.b
a = d.a * 0 + s.a * d.a
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p>al_set_separate_blender(3alleg5), al_set_blend_color(3alleg5), al_get_blender(3alleg5)</p>
