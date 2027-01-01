---
title: "caca_stretch_right(3)"
name: "caca_stretch_right"
section: "3"
letter: "c"
url: "/docs/linux/man/3-caca_stretch_right/"
description: "caca_transform – libcaca canvas transformation"
---

<p>caca_transform – libcaca canvas transformation</p> <h2>SYNOPSIS</h2>
<h3>Topics</h3><p>libcaca attribute conversions</p><h3>Functions</h3><pre><code>__extern int caca_invert (caca_canvas_t *)
Invert a canvas' colours. __extern int caca_flip (caca_canvas_t *)
Flip a canvas horizontally. __extern int caca_flop (caca_canvas_t *)
Flip a canvas vertically. __extern int caca_rotate_180 (caca_canvas_t *)
Rotate a canvas. __extern int caca_rotate_left (caca_canvas_t *)
Rotate a canvas, 90 degrees counterclockwise. __extern int caca_rotate_right (caca_canvas_t *)
Rotate a canvas, 90 degrees counterclockwise. __extern int caca_stretch_left (caca_canvas_t *)
Rotate and stretch a canvas, 90 degrees counterclockwise. __extern int caca_stretch_right (caca_canvas_t *)
Rotate and stretch a canvas, 90 degrees clockwise.</code></pre><h2>Detailed Description</h2>
<p>These functions perform horizontal and vertical canvas flipping.</p> <h2>Function Documentation</h2> <h3>__extern int caca_invert (<b>caca_canvas_t</b> * cv)</h3>
<p>Invert a canvas' colours (black becomes white, red becomes cyan, etc.) without changing the characters in it.</p>

<p>This function never fails.</p>

<p><b>Parameters</b></p>
<p><i>cv</i> The canvas to invert.</p>
<p><b>Returns</b></p>
<p>This function always returns 0.</p>
<p>References <b>caca_add_dirty_rect()</b>.</p> <h3>__extern int caca_flip (<b>caca_canvas_t</b> * cv)</h3>
<p>Flip a canvas horizontally, choosing characters that look like the mirrored version wherever possible. Some characters will stay unchanged by the process, but the operation is guaranteed to be involutive: performing it again gives back the original canvas.</p>

<p>This function never fails.</p>

<p><b>Parameters</b></p>
<p><i>cv</i> The canvas to flip.</p>
<p><b>Returns</b></p>
<p>This function always returns 0.</p>
<p>References <b>caca_add_dirty_rect()</b>, and <b>CACA_MAGIC_FULLWIDTH</b>.</p> <h3>__extern int caca_flop (<b>caca_canvas_t</b> * cv)</h3>
<p>Flip a canvas vertically, choosing characters that look like the mirrored version wherever possible. Some characters will stay unchanged by the process, but the operation is guaranteed to be involutive: performing it again gives back the original canvas.</p>

<p>This function never fails.</p>

<p><b>Parameters</b></p>
<p><i>cv</i> The canvas to flop.</p>
<p><b>Returns</b></p>
<p>This function always returns 0.</p>
<p>References <b>caca_add_dirty_rect()</b>.</p> <h3>__extern int caca_rotate_180 (<b>caca_canvas_t</b> * cv)</h3>
<p>Apply a 180-degree transformation to a canvas, choosing characters that look like the upside-down version wherever possible. Some characters will stay unchanged by the process, but the operation is guaranteed to be involutive: performing it again gives back the original canvas.</p>

<p>This function never fails.</p>

<p><b>Parameters</b></p>
<p><i>cv</i> The canvas to rotate.</p>
<p><b>Returns</b></p>
<p>This function always returns 0.</p>
<p>References <b>caca_add_dirty_rect()</b>, and <b>CACA_MAGIC_FULLWIDTH</b>.</p> <h3>__extern int caca_rotate_left (<b>caca_canvas_t</b> * cv)</h3>
<p>Apply a 90-degree transformation to a canvas, choosing characters that look like the rotated version wherever possible. Characters cells are rotated two-by-two. Some characters will stay unchanged by the process, some others will be replaced by close equivalents. Fullwidth characters at odd horizontal coordinates will be lost. The operation is not guaranteed to be reversible at all.</p>

<p>Note that the width of the canvas is divided by two and becomes the new height. Height is multiplied by two and becomes the new width. If the original width is an odd number, the division is rounded up.</p>

<p>If an error occurs, -1 is returned and <b>errno</b> is set accordingly:</p>
<ul> <li>EBUSY The canvas is in use by a display driver and cannot be rotated.</li> <li>ENOMEM Not enough memory to allocate the new canvas size. If this happens, the previous canvas handle is still valid.</li>
</ul>
<p><b>Parameters</b></p>
<p><i>cv</i> The canvas to rotate left.</p>
<p><b>Returns</b></p>
<p>0 in case of success, -1 if an error occurred.</p>
<p>References <b>caca_add_dirty_rect()</b>.</p> <h3>__extern int caca_rotate_right (<b>caca_canvas_t</b> * cv)</h3>
<p>Apply a 90-degree transformation to a canvas, choosing characters that look like the rotated version wherever possible. Characters cells are rotated two-by-two. Some characters will stay unchanged by the process, some others will be replaced by close equivalents. Fullwidth characters at odd horizontal coordinates will be lost. The operation is not guaranteed to be reversible at all.</p>

<p>Note that the width of the canvas is divided by two and becomes the new height. Height is multiplied by two and becomes the new width. If the original width is an odd number, the division is rounded up.</p>

<p>If an error occurs, -1 is returned and <b>errno</b> is set accordingly:</p>
<ul> <li>EBUSY The canvas is in use by a display driver and cannot be rotated.</li> <li>ENOMEM Not enough memory to allocate the new canvas size. If this happens, the previous canvas handle is still valid.</li>
</ul>
<p><b>Parameters</b></p>
<p><i>cv</i> The canvas to rotate right.</p>
<p><b>Returns</b></p>
<p>0 in case of success, -1 if an error occurred.</p>
<p>References <b>caca_add_dirty_rect()</b>.</p> <h3>__extern int caca_stretch_left (<b>caca_canvas_t</b> * cv)</h3>
<p>Apply a 90-degree transformation to a canvas, choosing characters that look like the rotated version wherever possible. Some characters will stay unchanged by the process, some others will be replaced by close equivalents. Fullwidth characters will be lost. The operation is not guaranteed to be reversible at all.</p>

<p>Note that the width and height of the canvas are swapped, causing its aspect ratio to look stretched.</p>

<p>If an error occurs, -1 is returned and <b>errno</b> is set accordingly:</p>
<ul> <li>EBUSY The canvas is in use by a display driver and cannot be rotated.</li> <li>ENOMEM Not enough memory to allocate the new canvas size. If this happens, the previous canvas handle is still valid.</li>
</ul>
<p><b>Parameters</b></p>
<p><i>cv</i> The canvas to rotate left.</p>
<p><b>Returns</b></p>
<p>0 in case of success, -1 if an error occurred.</p>
<p>References <b>caca_add_dirty_rect()</b>.</p> <h3>__extern int caca_stretch_right (<b>caca_canvas_t</b> * cv)</h3>
<p>Apply a 270-degree transformation to a canvas, choosing characters that look like the rotated version wherever possible. Some characters will stay unchanged by the process, some others will be replaced by close equivalents. Fullwidth characters will be lost. The operation is not guaranteed to be reversible at all.</p>

<p>Note that the width and height of the canvas are swapped, causing its aspect ratio to look stretched.</p>

<p>If an error occurs, -1 is returned and <b>errno</b> is set accordingly:</p>
<ul> <li>EBUSY The canvas is in use by a display driver and cannot be rotated.</li> <li>ENOMEM Not enough memory to allocate the new canvas size. If this happens, the previous canvas handle is still valid.</li>
</ul>
<p><b>Parameters</b></p>
<p><i>cv</i> The canvas to rotate right.</p>
<p><b>Returns</b></p>
<p>0 in case of success, -1 if an error occurred.</p>
<p>References <b>caca_add_dirty_rect()</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for libcaca from the source code.</p>
