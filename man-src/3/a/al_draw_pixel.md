---
title: "al_draw_pixel(3)"
name: "al_draw_pixel"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_draw_pixel/"
description: "al_draw_pixel – Allegro 5 API"
---

<p>al_draw_pixel – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_draw_pixel(float x, float y, ALLEGRO_COLOR color)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Draws a single pixel at x, y. This function, unlike al_put_pixel(3alleg5), does blending and, unlike al_put_blended_pixel(3alleg5), respects the transformations (that is, the pixel’s position is transformed, but its size is unaffected - it remains a pixel). This function can be slow if called often; if you need to draw a lot of pixels consider using al_draw_prim(3alleg5) with ALLEGRO_PRIM_POINT_LIST from the primitives addon.</p>
<dl> 
<dt>•</dt> 
<dd>x - destination x</dd> 
<dt>•</dt> 
<dd>y - destination y</dd> 
<dt>•</dt> 
<dd>color - color of the pixel</dd>
</dl> <p><i>Note:</i> This function may not draw exactly where you expect it to. See the pixel-precise output section on the primitives addon documentation for details on how to control exactly where the pixel is drawn.</p> <h2>SEE ALSO</h2>
<p>ALLEGRO_COLOR(3alleg5), al_put_pixel(3alleg5)</p>
