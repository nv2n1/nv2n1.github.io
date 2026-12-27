---
title: "place(3)"
name: "place"
section: "3"
letter: "p"
url: "/docs/linux/man/3-place/"
description: "place – Geometry manager for fixed or rubber-sheet placement"
---

<p>place – Geometry manager for fixed or rubber-sheet placement</p> <h2>SYNOPSIS</h2>
<p>place option arg ?arg ...?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The placer is a geometry manager for Tk. It provides simple fixed placement of windows, where you specify the exact size and location of one window, called the <i>content</i>, within another window, called the <i>container</i>. The placer also provides rubber-sheet placement, where you specify the size and location of the content in terms of the dimensions of the container, so that the content changes size and location in response to changes in the size of the container. Lastly, the placer allows you to mix these styles of placement so that, for example, the content has a fixed width and height but is centered inside the container.</p>
<dl> 
<dt><b>place </b><i>window option value </i>?<i>option value ...</i>?</dt> 
<dd>Arrange for the placer to manage the geometry of a content whose pathName is <i>window</i>. The remaining arguments consist of one or more <i>option-value</i> pairs that specify the way in which <i>window</i>'s geometry is managed. <i>Option</i> may have any of the values accepted by the <b>place configure</b> command.</dd> 
<dt><b>place configure </b><i>window </i>?<i>option</i>? ?<i>value option value ...</i>?</dt> 
<dd>Query or modify the geometry options of the content given by <i>window</i>. If no <i>option</i> is specified, this command returns a list describing the available options (see <b>Tk_ConfigureInfo</b> for information on the format of this list). If <i>option</i> is specified with no <i>value</i>, then the command returns a list describing the one named option (this list will be identical to the corresponding sublist of the value returned if no <i>option</i> is specified). If one or more <i>option-value</i> pairs are specified, then the command modifies the given option(s) to have the given value(s); in this case the command returns an empty string.</dd>
</dl> <p>The following <i>option-value</i> pairs are supported:</p>
<dl> 
<dt><b>-anchor </b><i>where</i></dt> 
<dd><i>Where</i> specifies which point of <i>window</i> is to be positioned at the (x,y) location selected by the <b>-x</b>, <b>-y</b>, <b>-relx</b>, and <b>-rely</b> options. The anchor point is in terms of the outer area of <i>window</i> including its border, if any. Thus if <i>where</i> is <b>se</b> then the lower-right corner of <i>window</i>'s border will appear at the given (x,y) location in the container. The anchor position defaults to <b>nw</b>.</dd> 
<dt><b>-bordermode </b><i>mode</i></dt> 
<dd><i>Mode</i> determines the degree to which borders within the container are used in determining the placement of the content. The default and most common value is <b>inside</b>. In this case the placer considers the area of the container to be the innermost area of the container, inside any border: an option of <b>-x 0</b> corresponds to an x-coordinate just inside the border and an option of <b>-relwidth 1.0</b> means <i>window</i> will fill the area inside the container's border.</dd>
</dl> <p>If <i>mode</i> is <b>outside</b> then the placer considers the area of the container to include its border; this mode is typically used when placing <i>window</i> outside its container, as with the options <b>-x 0 -y 0 -anchor ne</b>. Lastly, <i>mode</i> may be specified as <b>ignore</b>, in which case borders are ignored: the area of the container is considered to be its official X area, which includes any internal border but no external border. A bordermode of <b>ignore</b> is probably not very useful.</p> <dl> 
<dt><b>-height </b><i>size</i></dt> 
<dd><i>Size</i> specifies the height for <i>window</i> in screen units (i.e. any of the forms accepted by <b>Tk_GetPixels</b>). The height will be the outer dimension of <i>window</i> including its border, if any. If <i>size</i> is an empty string, or if no <b>-height</b> or <b>-relheight</b> option is specified, then the height requested internally by the window will be used.</dd> 
<dt><b>-in </b><i>container</i></dt> 
<dd><i>Container</i> specifies the path name of the window relative to which <i>window</i> is to be placed. <i>Container</i> must either be <i>window</i>'s parent or a descendant of <i>window</i>'s parent. In addition, <i>container</i> and <i>window</i> must both be descendants of the same top-level window. These restrictions are necessary to guarantee that <i>window</i> is visible whenever <i>container</i> is visible. If this option is not specified then the other window defaults to <i>window</i>'s parent.</dd> 
<dt><b>-relheight </b><i>size</i></dt> 
<dd><i>Size</i> specifies the height for <i>window</i>. In this case the height is specified as a floating-point number relative to the height of the container: 0.5 means <i>window</i> will be half as high as the container, 1.0 means <i>window</i> will have the same height as the container, and so on. If both <b>-height</b> and <b>-relheight</b> are specified for a content, their values are summed. For example, <b>-relheight 1.0 -height -2</b> makes the content 2 pixels shorter than the container.</dd> 
<dt><b>-relwidth </b><i>size</i></dt> 
<dd><i>Size</i> specifies the width for <i>window</i>. In this case the width is specified as a floating-point number relative to the width of the container: 0.5 means <i>window</i> will be half as wide as the container, 1.0 means <i>window</i> will have the same width as the container, and so on. If both <b>-width</b> and <b>-relwidth</b> are specified for a content, their values are summed. For example, <b>-relwidth 1.0 -width 5</b> makes the content 5 pixels wider than the container.</dd> 
<dt><b>-relx </b><i>location</i></dt> 
<dd><i>Location</i> specifies the x-coordinate within the container window of the anchor point for <i>window</i>. In this case the location is specified in a relative fashion as a floating-point number: 0.0 corresponds to the left edge of the container and 1.0 corresponds to the right edge of the container. <i>Location</i> need not be in the range 0.0-1.0. If both <b>-x</b> and <b>-relx</b> are specified for a content then their values are summed. For example, <b>-relx 0.5 -x -2</b> positions the left edge of the content 2 pixels to the left of the center of its container.</dd> 
<dt><b>-rely </b><i>location</i></dt> 
<dd><i>Location</i> specifies the y-coordinate within the container window of the anchor point for <i>window</i>. In this case the value is specified in a relative fashion as a floating-point number: 0.0 corresponds to the top edge of the container and 1.0 corresponds to the bottom edge of the container. <i>Location</i> need not be in the range 0.0-1.0. If both <b>-y</b> and <b>-rely</b> are specified for a content then their values are summed. For example, <b>-rely 0.5 -x 3</b> positions the top edge of the content 3 pixels below the center of its container.</dd> 
<dt><b>-width </b><i>size</i></dt> 
<dd><i>Size</i> specifies the width for <i>window</i> in screen units (i.e. any of the forms accepted by <b>Tk_GetPixels</b>). The width will be the outer width of <i>window</i> including its border, if any. If <i>size</i> is an empty string, or if no <b>-width</b> or <b>-relwidth</b> option is specified, then the width requested internally by the window will be used.</dd> 
<dt><b>-x </b><i>location</i></dt> 
<dd><i>Location</i> specifies the x-coordinate within the container window of the anchor point for <i>window</i>. The location is specified in screen units (i.e. any of the forms accepted by <b>Tk_GetPixels</b>) and need not lie within the bounds of the container window.</dd> 
<dt><b>-y </b><i>location</i></dt> 
<dd><i>Location</i> specifies the y-coordinate within the container window of the anchor point for <i>window</i>. The location is specified in screen units (i.e. any of the forms accepted by <b>Tk_GetPixels</b>) and need not lie within the bounds of the container window.</dd>
</dl>
<p>If the same value is specified separately with two different options, such as <b>-x</b> and <b>-relx</b>, then the most recent option is used and the older one is ignored.</p> <dl> 
<dt><b>place forget </b><i>window</i></dt> 
<dd>Causes the placer to stop managing the geometry of <i>window</i>. As a side effect of this command <i>window</i> will be unmapped so that it does not appear on the screen. If <i>window</i> is not currently managed by the placer then the command has no effect. This command returns an empty string.</dd> 
<dt><b>place info </b><i>window</i></dt> 
<dd>Returns a list giving the current configuration of <i>window</i>. The list consists of <i>option-value</i> pairs in exactly the same form as might be specified to the <b>place configure</b> command.</dd> 
<dt><b>place slaves </b><i>window</i></dt> 
<dd>Returns a list of all the content windows for which <i>window</i> is the container. If there is no content for <i>window</i> then an empty string is returned.</dd> 
<dt><b>place content </b><i>window</i></dt> 
<dd>Synonym for <b>place slaves </b><i>window</i>.</dd>
</dl>
<p>If the configuration of a window has been retrieved with <b>place info</b>, that configuration can be restored later by first using <b>place forget</b> to erase any existing information for the window and then invoking <b>place configure</b> with the saved information.</p> <h2>FINE POINTS</h2>
<p>It is not necessary for the container window to be the parent of the content window. This feature is useful in at least two situations. First, for complex window layouts it means you can create a hierarchy of subwindows whose only purpose is to assist in the layout of the parent. The “real children” of the parent (i.e. the windows that are significant for the application's user interface) can be children of the parent yet be placed inside the windows of the geometry-management hierarchy. This means that the path names of the “real children” do not reflect the geometry-management hierarchy and users can specify options for the real children without being aware of the structure of the geometry-management hierarchy.</p>
<p>A second reason for having a container different than the content's parent is to tie two siblings together. For example, the placer can be used to force a window always to be positioned centered just below one of its siblings by specifying the configuration</p> <pre><b>-in </b><i>sibling</i><b> -relx 0.5 -rely 1.0 -anchor n -bordermode outside</b></pre><p>Whenever the sibling is repositioned in the future, the content will be repositioned as well.</p><p>Unlike many other geometry managers (such as the packer) the placer does not make any attempt to manipulate the geometry of the container windows or the parents of content windows (i.e. it does not set their requested sizes). To control the sizes of these windows, make them windows like frames and canvases that provide configuration options for this purpose.</p> <h2>EXAMPLE</h2>
<p>Make the label occupy the middle bit of the toplevel, no matter how it is resized:</p> <pre>label .l -text &quot;In the\nMiddle!&quot; -bg black -fg white
<b>place</b> .l -relwidth .3 -relx .35 -relheight .3 -rely .35</pre> <h2>SEE ALSO</h2>
<p>grid(3tk), pack(3tk)</p> <h2>KEYWORDS</h2>
<p>geometry manager, height, location, container, place, rubber sheet, content, width</p>
