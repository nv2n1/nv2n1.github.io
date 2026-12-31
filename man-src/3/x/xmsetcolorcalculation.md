---
title: "xmsetcolorcalculation(3)"
name: "xmsetcolorcalculation"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmsetcolorcalculation/"
description: "XmSetColorCalculation – A function to set the procedure used for default color calculation \"XmSetColorCalculation\" \"Color functions\" \"XmSetColorCalculation\""
---

<p><b>XmSetColorCalculation</b> – A function to set the procedure used for default color calculation &quot;XmSetColorCalculation&quot; &quot;Color functions&quot; &quot;XmSetColorCalculation&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
XmColorProc XmSetColorCalculation(
XmColorProc color_proc);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmSetColorCalculation</b> sets the procedure to calculate default colors. This procedure is used to calculate the foreground, top shadow, bottom shadow, and select colors on the basis of a given background color. If called with an argument of NULL, it restores the default procedure used to calculate colors.</p>
<dl> 
<dt><i>color_proc</i></dt> 
<dd>Specifies the procedure to use for color calculation.</dd>
</dl>
<p>Following is a description of the <b>XmColorProc</b> type used by <b>XmSetColorCalculation</b>:</p>

<pre>void (*<i>color_proc</i>) (<i>background_color, foreground_color, select_color, top_shadow_color,</i>
<i>bottom_shadow_color</i>)
        XColor  <i>*background_color</i>;
        XColor  <i>*foreground_color</i>;
        XColor  <i>*select_color</i>;
        XColor  <i>*top_shadow_color</i>;
        XColor  <i>*bottom_shadow_color</i>;
<b></b>(<b>void</b>)</pre>
<p>Specifies the procedure used to calculate default colors. The procedure is passed a pointer to an <b>XColor</b> structure representing the background color. The <i>pixel</i>, <i>red</i>, <i>green</i>, and <i>blue</i> members of this structure are filled in with values that are valid for the current colormap.</p>
<p>The procedure is passed pointers to <b>XColor</b> structures representing the foreground, select, top shadow, and bottom shadow colors to be calculated. The procedure calculates and fills in the <i>red</i>, <i>green</i>, and <i>blue</i> members of these structures. The procedure should not allocate color cells for any of these colors.</p>
<dl> 
<dt><i>background_color</i></dt> 
<dd>Specifies the background color.</dd> 
<dt><i>foreground_color</i></dt> 
<dd>Specifies the foreground color to be calculated.</dd> 
<dt><i>select_color</i></dt> 
<dd>Specifies the select color to be calculated.</dd> 
<dt><i>top_shadow_color</i></dt> 
<dd>Specifies the top shadow color to be calculated.</dd> 
<dt><i>bottom_shadow_color</i></dt> 
<dd>Specifies the bottom shadow color to be calculated.</dd>
</dl> <h2>RETURN</h2>
<p>Returns the color calculation procedure that was used at the time this routine was called.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmchangecolor/">XmChangeColor</a></b>(3), <b><a href="/docs/linux/man/3-xmgetcolors/">XmGetColors</a></b>(3), and <b><a href="/docs/linux/man/3-xmgetcolorcalculation/">XmGetColorCalculation</a></b>(3).</p>
