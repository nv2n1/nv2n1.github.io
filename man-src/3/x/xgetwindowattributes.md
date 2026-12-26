---
title: "xgetwindowattributes(3)"
name: "xgetwindowattributes"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xgetwindowattributes/"
description: "XGetWindowAttributes, XGetGeometry, XWindowAttributes – get current window attribute or geometry and current window attributes structure"
---

<p>XGetWindowAttributes, XGetGeometry, XWindowAttributes – get current window attribute or geometry and current window attributes structure</p> <h2>SYNTAX</h2>
<p>Status XGetWindowAttributes(Display *<i>display</i>, Window <i>w</i>, XWindowAttributes *<i>window_attributes_return</i>);</p>
<p>Status XGetGeometry(Display *<i>display</i>, Drawable <i>d</i>, Window *<i>root_return</i>, int *<i>x_return</i>, int *<i>y_return</i>, unsigned int *<i>width_return</i>, unsigned int *<i>height_return</i>, unsigned int *<i>border_width_return</i>, unsigned int *<i>depth_return</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>border_width_return</i></dt> 
<dd>Returns the border width in pixels.</dd> 
<dt><i>d</i></dt> 
<dd>Specifies the drawable, which can be a window or a pixmap.</dd> 
<dt><i>depth_return</i></dt> 
<dd>Returns the depth of the drawable (bits per pixel for the object).</dd> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>root_return</i></dt> 
<dd>Returns the root window.</dd> 
<dt><i>w</i></dt> 
<dd>Specifies the window whose current attributes you want to obtain.</dd> 
<dt><i>width_return</i></dt> 
<dd></dd> 
<dt><i>height_return</i></dt> 
<dd>Return the drawable's dimensions (width and height).</dd> 
<dt><i>window_attributes_return</i></dt> 
<dd>Returns the specified window's attributes in the <b>XWindowAttributes</b> structure.</dd> 
<dt><i>x_return</i></dt> 
<dd></dd> 
<dt><i>y_return</i></dt> 
<dd>Return the x and y coordinates that define the location of the drawable. For a window, these coordinates specify the upper-left outer corner relative to its parent's origin. For pixmaps, these coordinates are always zero.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XGetWindowAttributes</b> function returns the current attributes for the specified window to an <b>XWindowAttributes</b> structure. It returns a nonzero status on success; otherwise, it returns a zero status.</p>
<p><b>XGetWindowAttributes</b> can generate <b>BadDrawable</b> and <b>BadWindow</b> errors.</p>
<p>The <b>XGetGeometry</b> function returns the root window and the current geometry of the drawable. The geometry of the drawable includes the x and y coordinates, width and height, border width, and depth. These are described in the argument list. It is legal to pass to this function a window whose class is <b>InputOnly</b>. It returns a nonzero status on success; otherwise, it returns a zero status.</p> <h2>STRUCTURES</h2>
<p>The <b>XWindowAttributes</b> structure contains:</p>

<pre>typedef struct {
        int x, y;       /* location of window */
        int width, height;      /* width and height of window */
        int border_width;       /* border width of window */
        int depth;      /* depth of window */
        Visual *visual; /* the associated visual structure */
        Window root;    /* root of screen containing window */
        int class;      /* InputOutput, InputOnly*/
        int bit_gravity;        /* one of the bit gravity values */
        int win_gravity;        /* one of the window gravity values */
        int backing_store;      /* NotUseful, WhenMapped, Always */
        unsigned long backing_planes;   /* planes to be preserved if possible */
        unsigned long backing_pixel;    /* value to be used when restoring planes */
        Bool save_under;        /* boolean, should bits under be saved? */
        Colormap colormap;      /* color map to be associated with window */
        Bool map_installed;     /* boolean, is color map currently installed*/
        int map_state;  /* IsUnmapped, IsUnviewable, IsViewable */
        long all_event_masks;   /* set of events all people have interest in*/
        long your_event_mask;   /* my event mask */
        long do_not_propagate_mask;     /* set of events that should not propagate */
        Bool override_redirect; /* boolean value for override-redirect */
        Screen *screen; /* back pointer to correct screen */
} XWindowAttributes;
</pre>
<p>The x and y members are set to the upper-left outer corner relative to the parent window's origin. The width and height members are set to the inside size of the window, not including the border. The border_width member is set to the window's border width in pixels. The depth member is set to the depth of the window (that is, bits per pixel for the object). The visual member is a pointer to the screen's associated <b>Visual</b> structure. The root member is set to the root window of the screen containing the window. The class member is set to the window's class and can be either <b>InputOutput</b> or <b>InputOnly</b>.</p>
<p>The bit_gravity member is set to the window's bit gravity and can be one of the following:</p>

<table> <tr> <td>ForgetGravity</td> <td>EastGravity</td> </tr> <tr> <td>NorthWestGravity</td> <td>SouthWestGravity</td> </tr> <tr> <td>NorthGravity</td> <td>SouthGravity</td> </tr> <tr> <td>NorthEastGravity</td> <td>SouthEastGravity</td> </tr> <tr> <td>WestGravity</td> <td>StaticGravity</td> </tr> <tr> <td>CenterGravity</td> </tr>
</table>
<p>The win_gravity member is set to the window's window gravity and can be one of the following:</p>

<table> <tr> <td>UnmapGravity</td> <td>EastGravity</td> </tr> <tr> <td>NorthWestGravity</td> <td>SouthWestGravity</td> </tr> <tr> <td>NorthGravity</td> <td>SouthGravity</td> </tr> <tr> <td>NorthEastGravity</td> <td>SouthEastGravity</td> </tr> <tr> <td>WestGravity</td> <td>StaticGravity</td> </tr> <tr> <td>CenterGravity</td> </tr>
</table>
<p>For additional information on gravity, see section 3.3.</p>
<p>The backing_store member is set to indicate how the X server should maintain the contents of a window and can be <b>WhenMapped</b>, <b>Always</b>, or <b>NotUseful</b>. The backing_planes member is set to indicate (with bits set to 1) which bit planes of the window hold dynamic data that must be preserved in backing_stores and during save_unders. The backing_pixel member is set to indicate what values to use for planes not set in backing_planes.</p>
<p>The save_under member is set to <b>True</b> or <b>False</b>. The colormap member is set to the colormap for the specified window and can be a colormap ID or <b>None</b>. The map_installed member is set to indicate whether the colormap is currently installed and can be <b>True</b> or <b>False</b>. The map_state member is set to indicate the state of the window and can be <b>IsUnmapped</b>, <b>IsUnviewable</b>, or <b>IsViewable</b>. <b>IsUnviewable</b> is used if the window is mapped but some ancestor is unmapped.</p>
<p>The all_event_masks member is set to the bitwise inclusive OR of all event masks selected on the window by all clients. The your_event_mask member is set to the bitwise inclusive OR of all event masks selected by the querying client. The do_not_propagate_mask member is set to the bitwise inclusive OR of the set of events that should not propagate.</p>
<p>The override_redirect member is set to indicate whether this window overrides structure control facilities and can be <b>True</b> or <b>False</b>. Window manager clients should ignore the window if this member is <b>True</b>.</p>
<p>The screen member is set to a screen pointer that gives you a back pointer to the correct screen. This makes it easier to obtain the screen information without having to loop over the root window fields to see which field matches.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>BadDrawable</b></dt> 
<dd>A value for a Drawable argument does not name a defined Window or Pixmap.</dd> 
<dt><b>BadWindow</b></dt> 
<dd>A value for a Window argument does not name a defined Window.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xquerypointer/">XQueryPointer</a></b>(3), <b><a href="/docs/linux/man/3-xquerytree/">XQueryTree</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>
