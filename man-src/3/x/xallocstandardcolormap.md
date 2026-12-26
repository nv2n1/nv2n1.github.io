---
title: "xallocstandardcolormap(3)"
name: "xallocstandardcolormap"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xallocstandardcolormap/"
description: "XAllocStandardColormap, XSetRGBColormaps, XGetRGBColormaps, XStandardColormap – allocate, set, or read a standard colormap structure"
---

<p>XAllocStandardColormap, XSetRGBColormaps, XGetRGBColormaps, XStandardColormap – allocate, set, or read a standard colormap structure</p> <h2>SYNTAX</h2>
<p>XStandardColormap *XAllocStandardColormap(void);</p>
<p>void XSetRGBColormaps(Display *<i>display</i>, Window <i>w</i>, XStandardColormap *<i>std_colormap</i>, int <i>count</i>, Atom <i>property</i>);</p>
<p>Status XGetRGBColormaps(Display *<i>display</i>, Window <i>w</i>, XStandardColormap **<i>std_colormap_return</i>, int *<i>count_return</i>, Atom <i>property</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>count</i></dt> 
<dd>Specifies the number of colormaps.</dd> 
<dt><i>count_return</i></dt> 
<dd>Returns the number of colormaps.</dd> 
<dt><i>property</i></dt> 
<dd>Specifies the property name.</dd> 
<dt><i>std_colormap</i></dt> 
<dd>Specifies the <b>XStandardColormap</b> structure to be used.</dd> 
<dt><i>std_colormap_return</i></dt> 
<dd>Returns the <b>XStandardColormap</b> structure.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XAllocStandardColormap</b> function allocates and returns a pointer to a <b>XStandardColormap</b> structure. Note that all fields in the <b>XStandardColormap</b> structure are initially set to zero. If insufficient memory is available, <b>XAllocStandardColormap</b> returns NULL. To free the memory allocated to this structure, use <b>XFree</b>.</p>
<p>The <b>XSetRGBColormaps</b> function replaces the RGB colormap definition in the specified property on the named window. If the property does not already exist, <b>XSetRGBColormaps</b> sets the RGB colormap definition in the specified property on the named window. The property is stored with a type of RGB_COLOR_MAP and a format of 32. Note that it is the caller's responsibility to honor the ICCCM restriction that only RGB_DEFAULT_MAP contain more than one definition.</p>
<p>The <b>XSetRGBColormaps</b> function usually is only used by window or session managers. To create a standard colormap, follow this procedure:</p>
<dl> 
<dt>1.</dt> 
<dd>Open a new connection to the same server.</dd> 
<dt>2.</dt> 
<dd>Grab the server.</dd> 
<dt>3.</dt> 
<dd>See if the property is on the property list of the root window for the screen.</dd> 
<dt>4.</dt> 
<dd>If the desired property is not present:</dd>
</dl> <ul> <li>Create a colormap (unless you are using the default colormap of the screen).</li> <li>Determine the color characteristics of the visual.</li> <li>Allocate cells in the colormap (or create it with <b>AllocAll</b>).</li> <li>Call <b>XStoreColors</b> to store appropriate color values in the colormap.</li> <li>Fill in the descriptive members in the <b>XStandardColormap</b> structure.</li> <li>Attach the property to the root window.</li> <li>Use <b>XSetCloseDownMode</b> to make the resource permanent.</li>
</ul> <dl> 
<dt>5.</dt> 
<dd>Ungrab the server.</dd>
</dl>
<p><b>XSetRGBColormaps</b> can generate <b>BadAlloc</b>, <b>BadAtom</b>, and <b>BadWindow</b> errors.</p>
<p>The <b>XGetRGBColormaps</b> function returns the RGB colormap definitions stored in the specified property on the named window. If the property exists, is of type RGB_COLOR_MAP, is of format 32, and is long enough to contain a colormap definition, <b>XGetRGBColormaps</b> allocates and fills in space for the returned colormaps and returns a nonzero status. If the visualid is not present, <b>XGetRGBColormaps</b> assumes the default visual for the screen on which the window is located; if the killid is not present, <b>None</b> is assumed, which indicates that the resources cannot be released. Otherwise, none of the fields are set, and <b>XGetRGBColormaps</b> returns a zero status. Note that it is the caller's responsibility to honor the ICCCM restriction that only RGB_DEFAULT_MAP contain more than one definition.</p>
<p><b>XGetRGBColormaps</b> can generate <b>BadAtom</b> and <b>BadWindow</b> errors.</p> <h2>STRUCTURES</h2>
<p>The <b>XStandardColormap</b> structure contains:</p>
<p>/* Hints */</p>
<table> <tr> <td>#define</td> <td>ReleaseByFreeingColormap</td> <td>( (XID) 1L)</td> </tr>
</table><p>/* Values */</p><pre>typedef struct {
        Colormap colormap;
        unsigned long red_max;
        unsigned long red_mult;
        unsigned long green_max;
        unsigned long green_mult;
        unsigned long blue_max;
        unsigned long blue_mult;
        unsigned long base_pixel;
        VisualID visualid;
        XID killid;
} XStandardColormap;
</pre>
<p>The colormap member is the colormap created by the <b>XCreateColormap</b> function. The red_max, green_max, and blue_max members give the maximum red, green, and blue values, respectively. Each color coefficient ranges from zero to its max, inclusive. For example, a common colormap allocation is 3/3/2 (3 planes for red, 3 planes for green, and 2 planes for blue). This colormap would have red_max = 7, green_max = 7, and blue_max = 3. An alternate allocation that uses only 216 colors is red_max = 5, green_max = 5, and blue_max = 5.</p>
<p>The red_mult, green_mult, and blue_mult members give the scale factors used to compose a full pixel value. (See the discussion of the base_pixel members for further information.) For a 3/3/2 allocation, red_mult might be 32, green_mult might be 4, and blue_mult might be 1. For a 6-colors-each allocation, red_mult might be 36, green_mult might be 6, and blue_mult might be 1.</p>
<p>The base_pixel member gives the base pixel value used to compose a full pixel value. Usually, the base_pixel is obtained from a call to the <b>XAllocColorPlanes</b> function. Given integer red, green, and blue coefficients in their appropriate ranges, one then can compute a corresponding pixel value by using the following expression:</p>

<pre>(r * red_mult + g * green_mult + b * blue_mult + base_pixel) &amp; 0xFFFFFFFF
</pre>
<p>For <b>GrayScale</b> colormaps, only the colormap, red_max, red_mult, and base_pixel members are defined. The other members are ignored. To compute a <b>GrayScale</b> pixel value, use the following expression:</p>

<pre>(gray * red_mult + base_pixel) &amp; 0xFFFFFFFF
</pre>
<p>Negative multipliers can be represented by converting the 2's complement representation of the multiplier into an unsigned long and storing the result in the appropriate _mult field. The step of masking by 0xFFFFFFFF effectively converts the resulting positive multiplier into a negative one. The masking step will take place automatically on many machine architectures, depending on the size of the integer type used to do the computation,</p>
<p>The visualid member gives the ID number of the visual from which the colormap was created. The killid member gives a resource ID that indicates whether the cells held by this standard colormap are to be released by freeing the colormap ID or by calling the <b>XKillClient</b> function on the indicated resource. (Note that this method is necessary for allocating out of an existing colormap.)</p>
<p>The properties containing the <b>XStandardColormap</b> information have the type RGB_COLOR_MAP.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>BadAlloc</b></dt> 
<dd>The server failed to allocate the requested resource or server memory.</dd> 
<dt><b>BadAtom</b></dt> 
<dd>A value for an Atom argument does not name a defined Atom.</dd> 
<dt><b>BadWindow</b></dt> 
<dd>A value for a Window argument does not name a defined Window.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xalloccolor/">XAllocColor</a></b>(3), <b><a href="/docs/linux/man/3-xcreatecolormap/">XCreateColormap</a></b>(3), <b><a href="/docs/linux/man/3-xfree/">XFree</a></b>(3), <b><a href="/docs/linux/man/3-xsetclosedownmode/">XSetCloseDownMode</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>
