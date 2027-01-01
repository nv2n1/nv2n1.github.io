---
title: "Align(7)"
name: "align"
section: "7"
letter: "a"
url: "/docs/linux/man/7-align/"
description: "Align – Afterstep Align"
---

<p><b>Align</b> - Afterstep Align</p>

 <h2>CONFIGURATION OPTIONS</h2>
<dl> 
<dt>Bottom</dt> 
<dd> <p>Align contents to the bottom of the widget.</p>   </dd> 
<dt>Center</dt> 
<dd> <p>Align contents to the center of the widget. This is the same as combination of all of the Left,Right,Bottom,Top</p>   </dd> 
<dt>HCenter</dt> 
<dd> <p>Horizontally align contents to the center. Same as combination of Left,Right.</p>   </dd> 
<dt>HScaled</dt> 
<dd> <p>Scale contents to the width of the widget. If used in combination with LabelWidth - width of the text will be used insted of the width of the widget.</p>   </dd> 
<dt>HTiled</dt> 
<dd> <p>Tiles image to fill entire widget's width.</p>   </dd> 
<dt>LabelHeight</dt> 
<dd> <p>Has to be appplied to background image of the widget - it will cause this image to be resized (tiled or scaled) to the height of the widget's label (such as titlebar text).</p>   </dd> 
<dt>LabelSize</dt> 
<dd> <p>Same as the combination of LabelWidth,LabelHeight.</p>   </dd> 
<dt>LabelWidth</dt> 
<dd> <p>Has to be appplied to background image of the widget - it will cause this image to be resized (tiled or scaled) to the width of the widget's label (such as titlebar text).</p>   </dd> 
<dt>Left</dt> 
<dd> <p>Aligns image, text or block of buttons to the left of the widget.</p>   </dd> 
<dt>None</dt> 
<dd> <p>FIXME: add proper description here.</p>   </dd> 
<dt>Right</dt> 
<dd> <p>Aligns image, text or block of buttons to the right of the widget.</p>   </dd> 
<dt>Top</dt> 
<dd> <p>Aligns image, text or block of buttons to the top of the widget.</p>   </dd> 
<dt>VCenter</dt> 
<dd> <p>Vertically align contents to the center. Same as combination of Top,Bottom.</p>   </dd> 
<dt>VScaled</dt> 
<dd> <p>Scale contents to the height of the widget. If used in combination with LabelHeight - height of the text will be used insted of the height of the widget.</p>   </dd> 
<dt>VTiled</dt> 
<dd> <p>Tiles image to fill entire widget's height.</p>  <p>Align flags specify how contents of the widget should be aligned. Each widget is divided into the grid of 8x8 cells. Each of widget's visible items occupy one of the cells. Widget attempts to determine the size of each row and column, by using size of visible elements that occupy it's cells and its align flags.</p> <p>Note that some visible items ( such as icons, images, text, buttons ) may occupy same cell that affecting the size of it.</p>    </dd>
</dl>
