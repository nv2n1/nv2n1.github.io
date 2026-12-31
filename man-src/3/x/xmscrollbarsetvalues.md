---
title: "xmscrollbarsetvalues(3)"
name: "xmscrollbarsetvalues"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmscrollbarsetvalues/"
description: "XmScrollBarSetValues – A ScrollBar function that changes ScrollBar's increment values and the slider's size and position \"XmScrollBarSetValues\" \"ScrollBar functions\" \"XmScrollBarSetValues\""
---

<p><b>XmScrollBarSetValues</b> – A ScrollBar function that changes ScrollBar's increment values and the slider's size and position &quot;XmScrollBarSetValues&quot; &quot;ScrollBar functions&quot; &quot;XmScrollBarSetValues&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/ScrollBar.h&gt;
void XmScrollBarSetValues (widget, value, slider_size, increment, page_increment,
notify)
        Widget  widget;
        int     value;
        int     slider_size;
        int     increment;
        int     page_increment;
        Boolean notify;
(void)</code></pre><h2>DESCRIPTION</h2>
<p><b>XmSetScrollBarValues</b> changes the ScrollBar's increment values and the slider's size and position. The scroll region is overlaid with a slider bar that is adjusted in size and position using the main ScrollBar or set slider function attributes.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the ScrollBar widget ID.</dd> 
<dt><i>value</i></dt> 
<dd>Specifies the ScrollBar's slider position. Refer to the <b>XmNvalue</b> resource described on <b><a href="/docs/linux/man/3-xmscrollbar/">XmScrollBar</a></b>(3).</dd> 
<dt><i>slider_size</i></dt> 
<dd>Specifies the size of the slider. Refer to the <b>XmNsliderSize</b> resource described on <b><a href="/docs/linux/man/3-xmscrollbar/">XmScrollBar</a></b>(3). This argument sets that resource. Specify a value of 0 (zero) if you do not want to change the value.</dd> 
<dt><i>increment</i></dt> 
<dd>Specifies the amount of button increment and decrement. Refer to the <b>XmNincrement</b> resource described on <b><a href="/docs/linux/man/3-xmscrollbar/">XmScrollBar</a></b>(3). This argument sets that resource. Specify a value of 0 (zero) if you do not want to change the value.</dd> 
<dt><i>page_increment</i></dt> 
<dd>Specifies the amount of page increment and decrement. Refer to the <b>XmNpageIncrement</b> resource described on <b><a href="/docs/linux/man/3-xmscrollbar/">XmScrollBar</a></b>(3). This argument sets that resource. Specify a value of 0 (zero) if you do not want to change the value.</dd> 
<dt><i>notify</i></dt> 
<dd>Specifies a Boolean value that, when True, indicates a change in the ScrollBar value and also specifies that the ScrollBar widget automatically activates the <b>XmNvalueChangedCallback</b> with the recent change. If it is set to False, it specifies any change that has occurred in the ScrollBar's value, but does not activate <b>XmNvalueChangedCallback</b>.</dd>
</dl>
<p>For a complete definition of ScrollBar and its associated resources, see <b><a href="/docs/linux/man/3-xmscrollbar/">XmScrollBar</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmscrollbar/">XmScrollBar</a></b>(3).</p>
