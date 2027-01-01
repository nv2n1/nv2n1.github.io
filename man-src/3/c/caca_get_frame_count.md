---
title: "caca_get_frame_count(3)"
name: "caca_get_frame_count"
section: "3"
letter: "c"
url: "/docs/linux/man/3-caca_get_frame_count/"
description: "caca_frame – libcaca canvas frame handling"
---

<p>caca_frame – libcaca canvas frame handling</p> <h2>SYNOPSIS</h2>
<h3>Topics</h3><p>libcaca bitmap dithering</p><h3>Functions</h3><pre><code>__extern int caca_get_frame_count (caca_canvas_t const *)
Get the number of frames in a canvas. __extern int caca_set_frame (caca_canvas_t *, int)
Activate a given canvas frame. __extern char const * caca_get_frame_name (caca_canvas_t const *)
Get the current frame's name. __extern int caca_set_frame_name (caca_canvas_t *, char const *)
Set the current frame's name. __extern int caca_create_frame (caca_canvas_t *, int)
Add a frame to a canvas. __extern int caca_free_frame (caca_canvas_t *, int)
Remove a frame from a canvas.</code></pre><h2>Detailed Description</h2>
<p>These functions provide high level routines for canvas frame insertion, removal, copying etc.</p> <h2>Function Documentation</h2> <h3>__extern int caca_get_frame_count (<b>caca_canvas_t</b> const * cv)</h3>
<p>Return the current canvas' frame count.</p>

<p>This function never fails.</p>

<p><b>Parameters</b></p>
<p><i>cv</i> A libcaca canvas</p>
<p><b>Returns</b></p>
<p>The frame count</p>
<p>Referenced by <b>caca_set_canvas_boundaries()</b>.</p> <h3>__extern int caca_set_frame (<b>caca_canvas_t</b> * cv, int id)</h3>
<p>Set the active canvas frame. All subsequent drawing operations will be performed on that frame. The current painting context set by <b>caca_set_attr()</b> is inherited.</p>

<p>If the frame index is outside the canvas' frame range, nothing happens.</p>

<p>If an error occurs, -1 is returned and <b>errno</b> is set accordingly:</p>
<dl> 
<dt>•</dt> 
<dd>EINVAL Requested frame is out of range.</dd>
</dl>
<p><b>Parameters</b></p>
<p><i>cv</i> A libcaca canvas
<br/>
<i>id</i> The canvas frame to activate</p>
<p><b>Returns</b></p>
<p>0 in case of success, -1 if an error occurred.</p>
<p>References <b>caca_add_dirty_rect()</b>.</p>
<p>Referenced by <b>caca_set_canvas_boundaries()</b>.</p> <h3>__extern char const * caca_get_frame_name (<b>caca_canvas_t</b> const * cv)</h3>
<p>Return the current frame's name. The returned string is valid until the frame is deleted or <b>caca_set_frame_name()</b> is called to change the frame name again.</p>

<p>This function never fails.</p>

<p><b>Parameters</b></p>
<p><i>cv</i> A libcaca canvas.</p>
<p><b>Returns</b></p>
<p>The current frame's name.</p> <h3>__extern int caca_set_frame_name (<b>caca_canvas_t</b> * cv, char const * name)</h3>
<p>Set the current frame's name. Upon creation, a frame has a default name of &quot;frame#xxxxxxxx&quot; where xxxxxxxx is a self-incrementing hexadecimal number.</p>

<p>If an error occurs, -1 is returned and <b>errno</b> is set accordingly:</p>
<dl> 
<dt>•</dt> 
<dd>ENOMEM Not enough memory to allocate new frame.</dd>
</dl>
<p><b>Parameters</b></p>
<p><i>cv</i> A libcaca canvas.
<br/>
<i>name</i> The name to give to the current frame.</p>
<p><b>Returns</b></p>
<p>0 in case of success, -1 if an error occurred.</p> <h3>__extern int caca_create_frame (<b>caca_canvas_t</b> * cv, int id)</h3>
<p>Create a new frame within the given canvas. Its contents and attributes are copied from the currently active frame.</p>

<p>The frame index indicates where the frame should be inserted. Valid values range from 0 to the current canvas frame count. If the frame index is greater than or equals the current canvas frame count, the new frame is appended at the end of the canvas. If the frame index is less than zero, the new frame is inserted at index 0.</p>

<p>The active frame does not change, but its index may be renumbered due to the insertion.</p>

<p>If an error occurs, -1 is returned and <b>errno</b> is set accordingly:</p>
<dl> 
<dt>•</dt> 
<dd>ENOMEM Not enough memory to allocate new frame.</dd>
</dl>
<p><b>Parameters</b></p>
<p><i>cv</i> A libcaca canvas
<br/>
<i>id</i> The index where to insert the new frame</p>
<p><b>Returns</b></p>
<p>0 in case of success, -1 if an error occurred.</p>
<p>Referenced by <b>caca_set_canvas_boundaries()</b>.</p> <h3>__extern int caca_free_frame (<b>caca_canvas_t</b> * cv, int id)</h3>
<p>Delete a frame from a given canvas.</p>

<p>The frame index indicates the frame to delete. Valid values range from 0 to the current canvas frame count minus 1. If the frame index is greater than or equals the current canvas frame count, the last frame is deleted.</p>

<p>If the active frame is deleted, frame 0 becomes the new active frame. Otherwise, the active frame does not change, but its index may be renumbered due to the deletion.</p>

<p>If an error occurs, -1 is returned and <b>errno</b> is set accordingly:</p>
<dl> 
<dt>•</dt> 
<dd>EINVAL Requested frame is out of range, or attempt to delete the last frame of the canvas.</dd>
</dl>
<p><b>Parameters</b></p>
<p><i>cv</i> A libcaca canvas
<br/>
<i>id</i> The index of the frame to delete</p>
<p><b>Returns</b></p>
<p>0 in case of success, -1 if an error occurred.</p>
<p>References <b>caca_add_dirty_rect()</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for libcaca from the source code.</p>
