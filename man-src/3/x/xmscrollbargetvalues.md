---
title: "xmscrollbargetvalues(3)"
name: "xmscrollbargetvalues"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmscrollbargetvalues/"
description: "XmScrollBarGetValues – A ScrollBar function that returns the ScrollBar's increment values \"XmScrollBarGetValues\" \"ScrollBar functions\" \"XmScrollBarGetValues\""
---

<p><b>XmScrollBarGetValues</b> – A ScrollBar function that returns the ScrollBar's increment values &quot;XmScrollBarGetValues&quot; &quot;ScrollBar functions&quot; &quot;XmScrollBarGetValues&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/ScrollBar.h&gt;
void XmScrollBarGetValues (widget, value_return, slider_size_return,
increment_return, page_increment_return)
        Widget  widget;
        int     * value_return;
        int     * slider_size_return;
        int     * increment_return;
        int     * page_increment_return;
(void)</code></pre><h2>DESCRIPTION</h2>
<p><b>XmScrollBarGetValues</b> returns the the ScrollBar's increment values. The scroll region is overlaid with a slider bar that is adjusted in size and position using the main ScrollBar or set slider function attributes.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the ScrollBar widget ID.</dd> 
<dt><i>value_return</i></dt> 
<dd>Returns the ScrollBar's slider position between the <b>XmNminimum</b> and <b>XmNmaximum</b> resources. Specify NULL to prevent the return of a particular value.</dd> 
<dt><i>slider_size_return</i></dt> 
<dd>Returns the size of the slider as a value between 0 (zero) and the absolute value of <b>XmNmaximum</b> minus <b>XmNminimum</b>. The size of the slider varies, depending on how much of the slider scroll area it represents.</dd> 
<dt><i>increment_return</i></dt> 
<dd>Returns the amount of increment and decrement.</dd> 
<dt><i>page_increment_return</i></dt> 
<dd>Returns the amount of page increment and decrement.</dd>
</dl>
<p>For a complete definition of ScrollBar and its associated resources, see <b><a href="/docs/linux/man/3-xmscrollbar/">XmScrollBar</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the ScrollBar's increment values.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmscrollbar/">XmScrollBar</a></b>(3).</p>
