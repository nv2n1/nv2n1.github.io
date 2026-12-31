---
title: "xmdragicon(3)"
name: "xmdragicon"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmdragicon/"
description: "XmDragIcon – The DragIcon widget class \"XmDragIcon\" \"widget class\" \"DragIcon\""
---

<p><b>XmDragIcon</b> – The DragIcon widget class &quot;XmDragIcon&quot; &quot;widget class&quot; &quot;DragIcon&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/DragDrop.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>A DragIcon is a component of the visual used to represent the source data in a drag and drop transaction. During a drag operation, a real or simulated X cursor provides drag-over visuals consisting of a static portion that represents the object being dragged, and dynamic cues that provide visual feedback during the drag operation. The visual is attained by blending together various <b>XmDragIcons</b> specified in the <b>XmDragContext</b> associated with the drag operation.</p>
<p>The static portion of the drag-over visual is the graphic representation that identifies the drag source. For example, when a user drags several items within a list, a DragIcon depicting a list might be supplied as the visual. The <b>XmDragContext</b> resources, <b>XmNsourceCursorIcon</b> or <b>XmNsourcePixmapIcon</b>, specify a DragIcon to use for the static portion of the visual.</p>
<p>A drag-over visual incorporates dynamic cues in order to provide visual feedback in response to the user's actions. For instance, the drag-over visual might use different indicators to identify the type of operation (copy, link, or move) being performed. Dynamic cues could also alert the user that a drop site is valid or invalid as the pointer traverses the drop site. The <b>XmNoperationCursorIcon</b> and <b>XmNstateCursorIcon</b> resources of <b>XmDragContext</b> specify DragIcons for dynamic cues.</p>
<p>A drag-over visual typically consists of a source, operation and state DragIcon. The <b>XmNblendModel</b> resource of <b>XmDragContext</b> offers several options that determine which icons are blended to produce the drag-over visual. DragIcon resources control the relative position of the operation and state icons (if used). If a particular DragIcon is not specified, the toolkit uses the <b>XmScreen</b> default DragIcons.</p>
<p>An application initializes a DragIcon with the function <b>XmCreateDragIcon</b> or through entries in the resource database. If a pixmap and its mask (optional) are specified in the resource database, the toolkit converts the values in the X11 Bitmap file format and assigns values to the corresponding resources.</p> <h3>Classes</h3>
<p>DragIcon inherits behavior and a resource from <b>Object</b>.</p>
<p>The class pointer is <b>xmDragIconObjectClass</b>.</p>
<p>The class name is <b>XmDragIcon</b>.</p> <h3>New Resources</h3>
<p>The following table defines a set of widget resources used by the programmer to specify data. The programmer can also set the resource values for the inherited classes to set attributes for this widget. To reference a resource by name or by class in a <b>.Xdefaults</b> file, remove the <b>XmN</b> or <b>XmC</b> prefix and use the remaining letters. To specify one of the defined values for a resource in a <b>.Xdefaults</b> file, remove the <b>Xm</b> prefix and use the remaining letters (in either lowercase or uppercase, but include any underscores between words). The codes in the access column indicate if the given resource can be set at creation time (C), set by using <b>XtSetValues</b> (S), retrieved by using <b>XtGetValues</b> (G), or is not applicable (N/A).</p>

<table style="border-style: solid;"> <tr> <td colspan="5" style="text-align: center;"><b>XmDragIcon Resource Set</b></td> </tr> <tr> <td style="border-right-style: solid;"><b>Name</b></td> <td style="border-right-style: solid;"><b>Class</b></td> <td style="border-right-style: solid;"><b>Type</b></td> <td style="border-right-style: solid;"><b>Default</b></td> <td><b>Access</b></td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNattachment</td> <td style="border-right-style: solid;">XmCAttachment</td> <td style="border-right-style: solid;">unsigned char</td> <td style="border-right-style: solid;">XmATTACH_NORTH_WEST</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNdepth</td> <td style="border-right-style: solid;">XmCDepth</td> <td style="border-right-style: solid;">int</td> <td style="border-right-style: solid;">1</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNheight</td> <td style="border-right-style: solid;">XmCHeight</td> <td style="border-right-style: solid;">Dimension</td> <td style="border-right-style: solid;">0</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNhotX</td> <td style="border-right-style: solid;">XmCHot</td> <td style="border-right-style: solid;">Position</td> <td style="border-right-style: solid;">0</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNhotY</td> <td style="border-right-style: solid;">XmCHot</td> <td style="border-right-style: solid;">Position</td> <td style="border-right-style: solid;">0</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNmask</td> <td style="border-right-style: solid;">XmCPixmap</td> <td style="border-right-style: solid;">Pixmap</td> <td style="border-right-style: solid;">XmUNSPECIFIED_PIXMAP</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNoffsetX</td> <td style="border-right-style: solid;">XmCOffset</td> <td style="border-right-style: solid;">Position</td> <td style="border-right-style: solid;">0</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNoffsetY</td> <td style="border-right-style: solid;">XmCOffset</td> <td style="border-right-style: solid;">Position</td> <td style="border-right-style: solid;">0</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNpixmap</td> <td style="border-right-style: solid;">XmCPixmap</td> <td style="border-right-style: solid;">Pixmap</td> <td style="border-right-style: solid;">XmUNSPECIFIED_PIXMAP</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNwidth</td> <td style="border-right-style: solid;">XmCWidth</td> <td style="border-right-style: solid;">Dimension</td> <td style="border-right-style: solid;">0</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr>
</table>
<dl> 
<dt><b>XmNattachment</b></dt> 
<dd>Specifies a relative location on the source icon for the attachment of the state or operation icon. The origin of the state and operation icons is aligned with the specified compass point on the source icon. The <b>XmNoffsetX</b> and <b>XmNoffsetY</b> resources can be used to further refine the icon positions. The possible values are</dd>
</dl> <dl> 
<dt><b>XmATTACH_NORTH_WEST</b></dt> 
<dd>Attaches the origin of the state or operation icon to the northwest point on the source icon.</dd> 
<dt><b>XmATTACH_NORTH</b></dt> 
<dd>Attaches the origin of the state or operation icon to the north point on the source icon.</dd> 
<dt><b>XmATTACH_NORTH_EAST</b></dt> 
<dd>Attaches the origin of the state or operation icon to the northeast point on the source icon.</dd> 
<dt><b>XmATTACH_EAST</b></dt> 
<dd>Attaches the origin of the state or operation icon to the east point on the source icon.</dd> 
<dt><b>XmATTACH_SOUTH_EAST</b></dt> 
<dd>Attaches the origin of the state or operation icon to the southeast point on the source icon.</dd> 
<dt><b>XmATTACH_SOUTH</b></dt> 
<dd>Attaches the origin of the state or operation icon to the south point on the source icon.</dd> 
<dt><b>XmATTACH_SOUTH_WEST</b></dt> 
<dd>Attaches the origin of the state or operation icon to the southwest point on the source icon.</dd> 
<dt><b>XmATTACH_WEST</b></dt> 
<dd>Attaches the origin of the state or operation icon to the west point on the source icon.</dd> 
<dt><b>XmATTACH_CENTER</b></dt> 
<dd>Attaches the origin of the state or operation icon to the center of the source icon. The <b>XmNoffsetX</b> and <b>XmNoffsetY</b> resources may be used to center the attached icon.</dd> 
<dt><b>XmATTACH_HOT</b></dt> 
<dd>Attaches the hotspot coordinates of a state or operation DragIcon to an x,y position on the source icon. The x,y coordinate is taken from the event passed to the <b>XmDragStart</b> function, and made relative to the widget passed as an argument to the same function.</dd>
</dl> <dl> 
<dt><b>XmNdepth</b></dt> 
<dd>Specifies the depth of the pixmap.</dd> 
<dt><b>XmNheight</b></dt> 
<dd>Specifies the height of the pixmap.</dd> 
<dt><b>XmNhotX</b></dt> 
<dd>Specifies the x-coordinate of the hotspot of a cursor DragIcon in relation to the origin of the pixmap bounding box.</dd> 
<dt><b>XmNhotY</b></dt> 
<dd>Specifies the y-coordinate of the hotspot of a cursor DragIcon in relation to the origin of the pixmap bounding box.</dd> 
<dt><b>XmNmask</b></dt> 
<dd>Specifies a pixmap of depth 1 to use as the DragIcon mask pixmap.</dd> 
<dt><b>XmNoffsetX</b></dt> 
<dd>Specifies a horizontal offset (in pixels) of the origin of the state or operation icon relative to the attachment point on the source icon. A positive offset value moves the origin to the right; a negative value moves the origin to the left.</dd> 
<dt><b>XmNoffsetY</b></dt> 
<dd>Specifies a vertical offset (in pixels) of the origin of the state or operation icon relative to the attachment point on the source icon. A positive offset value moves the origin down; a negative value moves the origin up.</dd> 
<dt><b>XmNpixmap</b></dt> 
<dd>Specifies a pixmap to use as the DragIcon pixmap.</dd> 
<dt><b>XmNwidth</b></dt> 
<dd>Specifies the width of the pixmap.</dd>
</dl> <h3>Inherited Resources</h3>
<p>DragIcon inherits behavior and a resource from <b>Object</b>. For a complete description of this resource, refer to the <b>Object</b> reference page.</p>

<table style="border-style: solid;"> <tr> <td colspan="5" style="text-align: center;"><b>Object Resource Set</b></td> </tr> <tr> <td style="border-right-style: solid;"><b>Name</b></td> <td style="border-right-style: solid;"><b>Class</b></td> <td style="border-right-style: solid;"><b>Type</b></td> <td style="border-right-style: solid;"><b>Default</b></td> <td><b>Access</b></td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNdestroyCallback</td> <td style="border-right-style: solid;">XmCCallback</td> <td style="border-right-style: solid;">XtCallbackList</td> <td style="border-right-style: solid;">NULL</td> <td>C</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr>
</table> <h2>RELATED INFORMATION</h2>
<p><b><a href="/docs/linux/man/3-object/">Object</a></b>(3), <b><a href="/docs/linux/man/3-xmcreatedragicon/">XmCreateDragIcon</a></b>(3), <b><a href="/docs/linux/man/3-xmdisplay/">XmDisplay</a></b>(3), <b><a href="/docs/linux/man/3-xmdragcontext/">XmDragContext</a></b>(3), <b><a href="/docs/linux/man/3-xmdropsite/">XmDropSite</a></b>(3), <b><a href="/docs/linux/man/3-xmdroptransfer/">XmDropTransfer</a></b>(3), and <b><a href="/docs/linux/man/3-xmscreen/">XmScreen</a></b>(3).</p>
