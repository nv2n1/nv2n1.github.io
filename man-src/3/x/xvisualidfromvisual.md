---
title: "xvisualidfromvisual(3)"
name: "xvisualidfromvisual"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xvisualidfromvisual/"
description: "XGetVisualInfo, XMatchVisualInfo, XVisualIDFromVisual, XVisualInfo – obtain visual information and visual structure"
---

<p>XGetVisualInfo, XMatchVisualInfo, XVisualIDFromVisual, XVisualInfo – obtain visual information and visual structure</p> <h2>SYNTAX</h2>
<p>XVisualInfo *XGetVisualInfo(Display *<i>display</i>, long <i>vinfo_mask</i>, XVisualInfo *<i>vinfo_template</i>, int *<i>nitems_return</i>);</p>
<p>Status XMatchVisualInfo(Display *<i>display</i>, int <i>screen</i>, int <i>depth</i>, int <i>class</i>, XVisualInfo *<i>vinfo_return</i>);</p>
<p>VisualID XVisualIDFromVisual(Visual *<i>visual</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>class</i></dt> 
<dd>Specifies the class of the screen.</dd> 
<dt><i>depth</i></dt> 
<dd>Specifies the depth of the screen.</dd> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>nitems_return</i></dt> 
<dd>Returns the number of matching visual structures.</dd> 
<dt><i>screen</i></dt> 
<dd>Specifies the screen.</dd> 
<dt><i>visual</i></dt> 
<dd>Specifies the visual type.</dd> 
<dt><i>vinfo_mask</i></dt> 
<dd>Specifies the visual mask value.</dd> 
<dt><i>vinfo_return</i></dt> 
<dd>Returns the matched visual information.</dd> 
<dt><i>vinfo_template</i></dt> 
<dd>Specifies the visual attributes that are to be used in matching the visual structures.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XGetVisualInfo</b> function returns a list of visual structures that have attributes equal to the attributes specified by vinfo_template. If no visual structures match the template using the specified vinfo_mask, <b>XGetVisualInfo</b> returns a NULL. To free the data returned by this function, use <b>XFree</b>.</p>
<p>The <b>XMatchVisualInfo</b> function returns the visual information for a visual that matches the specified depth and class for a screen. Because multiple visuals that match the specified depth and class can exist, the exact visual chosen is undefined. If a visual is found, <b>XMatchVisualInfo</b> returns nonzero and the information on the visual to vinfo_return. Otherwise, when a visual is not found, <b>XMatchVisualInfo</b> returns zero.</p>
<p>The <b>XVisualIDFromVisual</b> function returns the visual ID for the specified visual type.</p> <h2>STRUCTURES</h2>
<p>The <b>XVisualInfo</b> structure contains:</p>
<p>/* Visual information mask bits */</p>
<table> <tr> <td>#define</td> <td>VisualNoMask</td> <td>0x0</td> </tr> <tr> <td>#define</td> <td>VisualIDMask</td> <td>0x1</td> </tr> <tr> <td>#define</td> <td>VisualScreenMask</td> <td>0x2</td> </tr> <tr> <td>#define</td> <td>VisualDepthMask</td> <td>0x4</td> </tr> <tr> <td>#define</td> <td>VisualClassMask</td> <td>0x8</td> </tr> <tr> <td>#define</td> <td>VisualRedMaskMask</td> <td>0x10</td> </tr> <tr> <td>#define</td> <td>VisualGreenMaskMask</td> <td>0x20</td> </tr> <tr> <td>#define</td> <td>VisualBlueMaskMask</td> <td>0x40</td> </tr> <tr> <td>#define</td> <td>VisualColormapSizeMask</td> <td>0x80</td> </tr> <tr> <td>#define</td> <td>VisualBitsPerRGBMask</td> <td>0x100</td> </tr> <tr> <td>#define</td> <td>VisualAllMask</td> <td>0x1FF</td> </tr>
</table>
<pre>/* Values */
typedef struct {
        Visual *visual;
        VisualID visualid;
        int screen;
        int depth;
        int class;
        unsigned long red_mask;
        unsigned long green_mask;
        unsigned long blue_mask;
        int colormap_size;
        int bits_per_rgb;
} XVisualInfo;
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xfree/">XFree</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>
