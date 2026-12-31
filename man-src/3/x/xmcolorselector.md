---
title: "xmcolorselector(3)"
name: "xmcolorselector"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmcolorselector/"
description: "XmColorSelector – The Color Selector widget"
---

<p>XmColorSelector – The Color Selector widget</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/ColorS.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The Color Selector widget allows users to choose a color by using either a set of RGB sliders or choosing from a list of all colors available in the rgb database. The name or rgb value, as well as the color selected, are dynamically displayed to the user as they pick and choose different colors.</p> <h2>Normal Resources</h2>
<table> <tr> <td>Name</td> <td>Class</td> <td>Type</td> <td>Initial Value</td> </tr> <tr> <td>blueSliderLabel</td> <td>SliderLabel</td> <td>XmString</td> <td>&quot;Blue&quot;</td> </tr> <tr> <td>colorListTogLabel</td> <td>TogLabel</td> <td>XmString</td> <td>&quot;Color List&quot;</td> </tr> <tr> <td>colorMode</td> <td>ColorMode</td> <td>XiColorMode</td> <td>XmScaleMode</td> </tr> <tr> <td>colorName</td> <td>String</td> <td>String</td> <td>White</td> </tr> <tr> <td>fileReadError</td> <td>FileReadError</td> <td>XmString</td> <td>&quot;Could not read</td> </tr> <tr> <td></td> <td></td> <td></td> <td> RGB.txt file&quot;</td> </tr> <tr> <td>greenSliderLabel</td> <td>SliderLabel</td> <td>XmString</td> <td>&quot;Green&quot;</td> </tr> <tr> <td>marginHeight</td> <td>MarginHeight</td> <td>VerticalDimension</td> <td>2</td> </tr> <tr> <td>marginWidth</td> <td>MarginWidth</td> <td>HorizontalDimension</td> <td>2</td> </tr> <tr> <td>noCellError</td> <td>NoCellError</td> <td>XmString</td> <td>&quot;No Color Cell</td> </tr> <tr> <td></td> <td></td> <td></td> <td> Available&quot;</td> </tr> <tr> <td>redSliderLabel</td> <td>SliderLabel</td> <td>XmString</td> <td>&quot;Red&quot;</td> </tr> <tr> <td>rgbFile</td> <td>String</td> <td>String</td> <td>/etc/X11/rgb.txt</td> </tr> <tr> <td>sliderTogLabel</td> <td>TogLabel</td> <td>XmString</td> <td>&quot;Color Sliders&quot;</td> </tr>
</table>
<p>All resource names begin with XmN and all resource class names begin with XmC.</p> <h2>blueSliderLabel</h2>
<p>The string appearing for the label of the blue slider</p> <h2>colorListTogLabel</h2>
<p>The string appearing for the label of the color list toggle</p> <h2>colorMode</h2>
<p>The color list can be used in either slider or list mode. Acceptable values are XmListMode and XmScaleMode. This resource allows the application to determine the mode that the color selector should use when it is created. After this point, the user may freely change modes by utilizing a pair of radio buttons in the color selector. A type converter is registered to convert the strings &quot;ScaleMode&quot; and &quot;ListMode&quot; to color modes for use with the resource database.</p> <h2>colorName</h2>
<p>This resource controls the color name that is currently displayed to the user. This value can be modified to change the color displayed in the color selector or queried to find the color the user has selected. The string returned here is either a color name or a pound sign (#) followed by a set of rgb values as specified in the Xlib specification.</p> <h2>fileReadError</h2>
<p>The message which is displayed when the Color Selector cannot read the rgb.txt file. The message is displayed at the top of the window in which the color list would normally appear.</p> <h2>greenSliderLabel</h2>
<p>The string appearing for the label of the green slider</p>  <h2>marginWidth</h2>
<p>This is the amount of space left between each of the children in the color selector and between the outside children and the edge of the color selector widget.</p> <h2>noCellError</h2>
<p>This resource controls the message which is displayed in the sample color field when the Color Selector cannot allocate a read/write color cell</p> <h2>redSliderLabel</h2>
<p>The string appearing for the label of the red slider</p> <h2>rgbFile</h2>
<p>This is the name of the file to be loaded, which contains the valid color names. Each of these names is sorted and the duplicates removed before being shown to the user.</p> <h2>sliderTogLabel</h2>
<p>The string appearing for the label of the color slider toggle</p>  <h2>XmCreateColorSelector - Widget creation convenience routine</h2>
<pre>Widget XmCreateColorSelector( 
	Widget parent,     /* Widget id of parent for ColorSelector */
	String name,       /* Name of the created widget */
	ArgList args,      /* argument list */
	Cardinal num_args  /* number of items in argument list */
	)				 
</pre> <h2>Children</h2>
<p>The color selector is composed of many sub-widgets. As with all widgets, most values are passed to this widget through the argument list at creation time or via set values and are passed to each of this widget's children, although get values requests must be made on a child-by-child basis. The children of the color selector are listed below. The documentation for each of the children should be consulted for a list of resources for each child.</p>

<p>XmColorSelector	&lt;named by application&gt;</p>
<p>	XmScrolledWindow	scrolled</p>
<p>		XmScrollBar	ListvScrollBar</p>
<p>		XmScrollBar	ListhScrollBar</p>
<p>		XmList	list</p>
<p>	XmButtonBox	buttonBox</p>
<p>		XmScale	scale</p>
<p>			XmLabelGadget	scale_title</p>
<p>			XmScrollBar	scale_scrollbar</p>
<p>		XmRowColumn	radioBox</p>
<p>			XmToggleButton	colorListToggle</p>
<p>			XmToggleButton	colorSlidersToggle</p>
<p>		XmFrame	colorFrame</p>
<p>			XmLabel	colorWindow <br/>
</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1992 by Integrated Computer Solutions, Inc.</p>
