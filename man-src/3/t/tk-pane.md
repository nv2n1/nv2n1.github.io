---
title: "Tk::Pane(3)"
name: "tk-pane"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk-pane/"
description: "Tk::Pane – A window panner"
---

<p>Tk::Pane – A window panner</p> <h2>SYNOPSIS</h2>
<pre><code>    use Tk::Pane;
    $pane = $mw-&gt;Scrolled("Pane", Name =&gt; 'fred',
        -scrollbars =&gt; 'soe',
        -sticky =&gt; 'we',
        -gridded =&gt; 'y'
    );
    $pane-&gt;Frame;
    $pane-&gt;pack;</code></pre><h2>DESCRIPTION</h2>
<p><b>Tk::Pane</b> provides a scrollable frame widget. Once created it can be treated as a frame, except it is scrollable.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-gridded</b> =&gt; <i>direction</i></dt> 
<dd>Specifies if the top and left edges of the pane should snap to a grid column. This option is only useful if the widgets in the pane are managed by the <i>grid</i> geometry manager. Possible values are <b>x</b>, <b>y</b> and <b>xy</b>.</dd> 
<dt><b>-sticky</b> =&gt; <i>style</i></dt> 
<dd>If Pane is larger than its requested dimensions, this option may be used to position (or stretch) the slave within its cavity. <i>Style</i> is a string that contains zero or more of the characters n, s, e or w. The string can optionally contains spaces or commas, but they are ignored. Each letter refers to a side (north, south, east, or west) that the slave will &quot;stick&quot; to. If both n and s (or e and w) are specified, the slave will be stretched to fill the entire height (or width) of its cavity.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt><i>$pane</i><i></i>-&gt;<b>see</b>(<i></i><i>$widget</i><i></i> ?,<i>options</i>?)</dt> 
<dd>Adjusts the view so that <i>$widget</i><i></i> is visable. Additional parameters in <i>options-value</i> pairs can be passed, each <i>option-value</i> pair must be one of the following</dd>
</dl> <dl> 
<dt><b>-anchor</b> =&gt; <i>anchor</i></dt> 
<dd>Specifies how to make the widget visable. If not given then as much of the widget as possible is made visable. <p>Possible values are <b>n</b>, <b>s</b>, <b>w</b>, <b>e</b>, <b>nw</b>, <b>ne</b>, <b>sw</b> and <b>se</b>. This will cause an edge on the widget to be aligned with the corresponding edge on the pane. for example <b>nw</b> will cause the top left of the widget to be placed at the top left of the pane. <b>s</b> will cause the bottom of the widget to be placed at the bottom of the pane, and as much of the widget as possible made visable in the x direction.</p> </dd>
</dl> 
<dl> 
<dt><i>$pane</i><i></i>-&gt;<b>xview</b></dt> 
<dd>Returns a list containing two elements, both of which are real fractions between 0 and 1. The first element gives the position of the left of the window, relative to the Pane as a whole (0.5 means it is halfway through the Pane, for example). The second element gives the position of the right of the window, relative to the Pane as a whole.</dd> 
<dt><i>$pane</i><i></i>-&gt;<b>xview</b>(<i></i><i>$widget</i><i></i>)</dt> 
<dd>Adjusts the view in the window so that <i>widget</i> is displayed at the left of the window.</dd> 
<dt><i>$pane</i><i></i>-&gt;<b>xview</b>(<b>moveto</b> =&gt; <i>fraction</i>)</dt> 
<dd>Adjusts the view in the window so that <i>fraction</i> of the total width of the Pane is off-screen to the left. fraction must be a fraction between 0 and 1.</dd> 
<dt><i>$pane</i><i></i>-&gt;<b>xview</b>(<b>scroll</b> =&gt; <i>number</i>, <i>what</i>)</dt> 
<dd>This command shifts the view in the window left or right according to <i>number</i> and <i>what</i>. <i>Number</i> must be an integer. <i>What</i> must be either <b>units</b> or <b>pages</b> or an abbreviation of one of these. If <i>what</i> is <b>units</b>, the view adjusts left or right by <i>number</i>*10 screen units on the display; if it is <b>pages</b> then the view adjusts by number screenfuls. If number is negative then widgets farther to the left become visible; if it is positive then widgets farther to the right become visible.</dd> 
<dt><i>$pane</i><i></i>-&gt;<b>yview</b></dt> 
<dd>Returns a list containing two elements, both of which are real fractions between 0 and 1. The first element gives the position of the top of the window, relative to the Pane as a whole (0.5 means it is halfway through the Pane, for example). The second element gives the position of the bottom of the window, relative to the Pane as a whole.</dd> 
<dt><i>$pane</i><i></i>-&gt;<b>yview</b>(<i></i><i>$widget</i><i></i>)</dt> 
<dd>Adjusts the view in the window so that <i>widget</i> is displayed at the top of the window.</dd> 
<dt><i>$pane</i><i></i>-&gt;<b>yview</b>(<b>moveto</b> =&gt; <i>fraction</i>)</dt> 
<dd>Adjusts the view in the window so that <i>fraction</i> of the total width of the Pane is off-screen to the top. fraction must be a fraction between 0 and 1.</dd> 
<dt><i>$pane</i><i></i>-&gt;<b>yview</b>(<b>scroll</b> =&gt; <i>number</i>, <i>what</i>)</dt> 
<dd>This command shifts the view in the window up or down according to <i>number</i> and <i>what</i>. <i>Number</i> must be an integer. <i>What</i> must be either <b>units</b> or <b>pages</b> or an abbreviation of one of these. If <i>what</i> is <b>units</b>, the view adjusts up or down by <i>number</i>*10 screen units on the display; if it is <b>pages</b> then the view adjusts by number screenfuls. If number is negative then widgets farther up become visible; if it is positive then widgets farther down become visible.</dd>
</dl> <h2>AUTHOR</h2>
<p>Graham Barr &lt;<i>gbarr@pobox.com</i>&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1997-1998 Graham Barr. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
