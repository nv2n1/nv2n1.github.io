---
title: "Tk::ProgressBar(3)"
name: "tk-progressbar"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk-progressbar/"
description: "Tk::ProgressBar – A graphical progress bar"
---

<p>Tk::ProgressBar – A graphical progress bar</p> <h2>SYNOPSIS</h2>
<pre><code>    use Tk::ProgressBar;
    $progress = $parent-&gt;ProgressBar(
        -width =&gt; 20,
        -length =&gt; 200,
        -anchor =&gt; 's',
        -from =&gt; 0,
        -to =&gt; 100,
        -blocks =&gt; 10,
        -colors =&gt; [0, 'green', 50, 'yellow' , 80, 'red'],
        -variable =&gt; \$percent_done
    );
    $progress-&gt;value($position);</code></pre><h2>DESCRIPTION</h2>
<p><b>Tk::ProgressBar</b> provides a widget which will show a graphical representation of a value, given maximum and minimum reference values.</p> <h2>STANDARD OPTIONS</h2>
<p>The following standard widget options are supported:</p>
<dl> 
<dt><b>-borderwidth</b></dt> 
 
<dt><b>-highlightthickness</b></dt> 
<dd>Defaults to 0.</dd> 
<dt><b>-padx</b></dt> 
<dd>Defaults to 0.</dd> 
<dt><b>-pady</b></dt> 
<dd>Defaults to 0.</dd> 
<dt><b>-relief</b></dt> 
<dd>Defaults to &quot;sunken&quot;</dd> 
<dt><b>-troughcolor</b></dt> 
<dd>The color to be used for the background (trough) of the progress bar. Default is to use grey55.</dd>
</dl> <h2>WIDGET-SPECIFIC OPTIONS</h2>
<dl> 
<dt><b>-anchor</b></dt> 
<dd>This can be used to position the start point of the bar. Default is 'w' (horizontal bar starting from the left). A vertical bar can be configured by using either 's' or 'n'.</dd> 
<dt><b>-blocks</b></dt> 
<dd>This controls the number of blocks to be used to construct the progress bar. The default is to break the bar into 10 blocks.</dd> 
<dt><b>-colors</b></dt> 
<dd>Controls the colors to be used for different positions of the progress bar. The colors should be supplied as a reference to an array containing pairs of positions and colors.  <pre>  -colors =&gt; [ 0, 'green', 50, 'red' ]
    </pre> <p>means that for the range 0 to 50 the progress bar should be green and for higher values it should be red.</p> </dd> 
<dt><b>-from</b></dt> 
<dd>This sets the lower limit of the progress bar. If the bar is set to a value below the lower limt no bar will be displayed. Defaults to 0. See the &quot;-to&quot; description for more information.</dd> 
<dt><b>-gap</b></dt> 
<dd>This is the spacing (in pixels) between each block. Defaults to 1. Use 0 to get a continuous bar.</dd> 
<dt><b>-length</b></dt> 
<dd>Specifies the desired long dimension of the ProgressBar in screen units (i.e. any of the forms acceptable to Tk_GetPixels). For vertical ProgressBars this is the ProgressBars height; for horizontal scales it is the ProgressBars width. The default length is calculated from the values of &quot;-padx&quot;, &quot;-borderwidth&quot;, &quot;-highlightthickness&quot; and the difference between &quot;-from&quot; and &quot;-to&quot;.</dd> 
<dt><b>-resolution</b></dt> 
<dd>A real value specifying the resolution for the scale. If this value is greater than zero then the scale's value will always be rounded to an even multiple of this value, as will tick marks and the endpoints of the scale. If the value is less than zero then no rounding occurs. Defaults to 1 (i.e., the value will be integral).</dd> 
<dt><b>-to</b></dt> 
<dd>This sets the upper limit of the progress bar. If a value is specified (for example, using the &quot;value&quot; method) that lies above this value the full progress bar will be displayed. Defaults to 100.</dd> 
<dt><b>-variable</b></dt> 
<dd>Specifies the reference to a scalar variable to link to the ProgressBar. Whenever the value of the variable changes, the ProgressBar will update to reflect this value. (See also the <b>value</b> method below.)</dd> 
<dt><b>-value</b></dt> 
<dd>This can be used to set the current position of the progress bar when used in conjunction with the standard &quot;configure&quot;. It is usually recommended to use the <b>value</b> method instead.</dd> 
<dt><b>-width</b></dt> 
<dd>Specifies the desired narrow dimension of the ProgressBar in screen units (i.e. any of the forms acceptable to Tk_GetPixels). For vertical ProgressBars this is the ProgressBars width; for horizontal bars this is the ProgressBars height. The default width is derived from the values of &quot;-borderwidth&quot; and &quot;-pady&quot; and &quot;-highlightthickness&quot;.</dd>
</dl> <h2>WIDGET METHODS</h2>
<dl> 
<dt><i>$ProgressBar</i><i></i>-&gt;<b>value</b>(?<i>value</i>?)</dt> 
<dd>If <i>value</i> is omitted, returns the current value of the ProgressBar. If <i>value</i> is given, the value of the ProgressBar is set. If <i>$value</i><i></i> is given but undefined the value of the option <b>-from</b> is used.</dd>
</dl> <h2>AUTHOR</h2>
<p>Graham Barr &lt;<i>gbarr@pobox.com</i>&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1997-1998 Graham Barr. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
