---
title: "blt::eps(3)"
name: "blt-eps"
section: "3"
letter: "b"
url: "/docs/linux/man/3-blt-eps/"
description: "eps – Encapsulated PostScript canvas item."
---

<p>eps – Encapsulated PostScript canvas item.</p> <h2>SYNOPSIS</h2>
<p>canvas create eps x y ?option value?...</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>eps</b> canvas item lets you place encapulated PostScript (EPS) on a canvas, controlling its size and placement. The EPS item is displayed either as a solid rectangle or a preview image. The preview image is designated in one of two ways: 1) the EPS file contains an ASCII hexidecimal preview, or 2) a Tk photo image. When the canvas generates PostScript output, the EPS will be inserted with the proper translation and scaling to match that of the EPS item. So can use the canvas widget as a page layout tool.</p> <h2>EXAMPLE</h2>
<p>Let's say you have for PostScript files of four graphs which you want to tile two-by-two on a single page. Maybe you'd like to annotate the graphs by putting a caption at the bottom of each graph.</p>
<p>Normally, you would have to resort to an external tool or write your own PostScript program. The <b>eps</b> canvas item lets you do this through Tk's canvas widget. An <b>eps</b> item displays an image (or rectangle) representing the encapsulated PostScript file. It also scales and translates the EPS file when the canvas is printed.</p>
 <h2>SYNTAX</h2> <pre><i>canvas </i><b>create eps </b><i>x y </i>?<i>option value</i>?...</pre> <p>The <b>eps</b> item creates a new canvas item. <i>Canvas</i> is the name of a <b>canvas</b> widget. You must supply the X-Y coordinate of the new eps item. How the coordinate is exactly interpreted is controlled by the <b>-anchor</b> option (see below).</p>
<p>Additional options may be specified on the command line to configure aspects of the eps item such as its color, stipple, and font. The following <i>option</i> and <i>value</i> pairs are valid.</p>
<dl> 
<dt><b>-anchor </b><i>anchor</i></dt> 
<dd>Tells how to position the EPS item relative to its X-Y coordinate. The default is <b>center</b>.</dd> 
<dt><b>-background </b><i>color</i></dt> 
<dd>Sets the background color of the EPS rectangle.</dd> 
<dt><b>-borderwidth </b><i>pixels</i></dt> 
<dd>Sets the width of the 3-D border around the outside edge of the item. The <b>-relief</b> option determines if the border is to be drawn. The default is <b>0</b>.</dd> 
<dt><b>-file </b><i>fileName</i></dt> 
<dd>Specifies the name of the EPS file. The first line of an EPS file must start with &quot;%!PS&quot; and contain a &quot;EPS&quot; version specification. The other requirement is that there be a &quot;%%BoundingBox:&quot; entry which contains four integers representing the lower-left and upper-right coordinates of the area bounding the EPS. The default is <b>&quot;&quot;</b>.</dd> 
<dt><b>-font </b><i>fontName</i></dt> 
<dd>Specifies the font of the title. The default is <b>*-Helvetica-Bold-R-Normal-*-18-180-*</b>.</dd> 
<dt><b>-foreground </b><i>color</i></dt> 
<dd>Specifies the foreground color of the EPS rectangle. The option matters only when the <b>-stipple</b> option is set. The default is <b>white</b>.</dd> 
<dt><b>-height </b><i>pixels</i></dt> 
<dd>Specifies the height EPS item. If <i>pixels</i> is <b>0</b>, then the height is determined from the PostScript &quot;BoundingBox:&quot; entry in the EPS file. The default is <b>0</b>.</dd> 
<dt><b>-image </b><i>photo</i></dt> 
<dd>Specifies the name of a Tk photo image to be displayed as in the item as a preview image. This option overrides any preview specification found in the EPS file. The default is <b>&quot;&quot;</b>.</dd> 
<dt><b>-justify </b><i>justify</i></dt> 
<dd>Specifies how the title should be justified. This matters only when the title contains more than one line of text. <i>Justify</i> must be <b>left</b>, <b>right</b>, or <b>center</b>. The default is <b>center</b>.</dd> 
<dt><b>-relief </b><i>relief</i></dt> 
<dd>Specifies the 3-D effect for the EPS item. <i>Relief</i> specifies how the item should appear relative to canvas; for example, <b>raised</b> means the item should appear to protrude. The default is <b>flat</b>.</dd> 
<dt><b>-shadowcolor </b><i>color</i></dt> 
<dd>Specifies the color of the drop shadow used for the title. The option with the <b>-shadowoffset</b> option control how the title's drop shadow appears. The default is <b>grey</b>.</dd> 
<dt><b>-shadowoffset </b><i>pixels</i></dt> 
<dd>Specifies the offset of the drop shadow from the title's text. If <i>pixels</i> is <b>0</b>, no shadow will be seen. The default is <b>0</b>.</dd> 
<dt><b>-showimage </b><i>boolean</i></dt> 
<dd>Indicates whether to display the image preview (if one exists), or a simple rectangle. The default is <b>yes</b>.</dd> 
<dt><b>-stipple </b><i>bitmap</i></dt> 
<dd>Specifies a bitmap to used to stipple the rectangle representing the EPS item. The default is <b>&quot;&quot;</b>.</dd> 
<dt><b>-title </b><i>string</i></dt> 
<dd>Sets the title of the EPS item. If <i>string</i> is <b>&quot;&quot;</b>, then the title specified by the PostScript &quot;Title:&quot; entry is used. You can set the string a single space to display no title. The default is <b>&quot;&quot;</b>.</dd> 
<dt><b>-titleanchor </b><i>anchor</i></dt> 
<dd>Tells how to position the title within EPS item. The default is <b>n</b>.</dd> 
<dt><b>-titlecolor </b><i>color</i></dt> 
<dd>Specifies the color of the title. The default is <b>white</b>.</dd> 
<dt><b>-titlerotate </b><i>degrees</i></dt> 
<dd>Sets the rotation of the title. <i>Degrees</i> is a real number representing the angle of rotation. The title is first rotated in space and then placed according to the <b>-titleanchor</b> position. The default rotation is <b>0.0</b>.</dd> 
<dt><b>-width </b><i>pixels</i></dt> 
<dd>Specifies the width EPS item. If <i>pixels</i> is <b>0</b>, then the width is determined from the PostScript &quot;BoundingBox:&quot; entry in the EPS file. The default is <b>0</b>. <b>5i</b>.</dd>
</dl>
