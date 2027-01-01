---
title: "Tk::Scrolled(3)"
name: "tk-scrolled"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk-scrolled/"
description: "Tk::Scrolled – Create a widget with attached scrollbar(s)"
---

<p>Tk::Scrolled – Create a widget with attached scrollbar(s)</p> <h2>SYNOPSIS</h2>
<pre><code>$whatever = $parent-&gt;Scrolled(Whatever ?,-scrollbars=&gt;where? ?,...?);</code></pre><h2>DESCRIPTION</h2>
<p>To stop a flood of <b>ScrlWhatever</b> widgets Perl/Tk introcuded the special constructor <b>Scrolled</b>. <b>Scrolled</b> creates a widget of the given Class <i>Whatever</i> with attached scrollbar(s).</p> <h2>OPTIONS</h2>
<p>All options beside <b>-scrollbars</b> explained below are passed to the <i>Whatever</i> widget constructor.</p>
<dl> 
<dt>-scrollbars</dt> 
<dd>Expects as argument the position where the scrollbars should be created: <b>w</b>, <b>e</b> or <b>n</b>, <b>s</b> or a combination of them. If the one or both positions are prefixed with <b>o</b> the scrollbar will only show up if there is a 'real' need to scroll.</dd>
</dl> <h2>ADVERTISED SUBWIDGETS</h2>
<p>See &quot;Subwidget&quot; in Tk::mega how to use advertised widgets.</p>
<dl> 
<dt>scrolled</dt> 
<dd>the scrolled widget</dd> 
<dt><i>widget</i></dt> 
<dd>same as <b>scrolled</b> above. <i>widget</i> is the kind of widget passed to scrolled as first argument in all lowercase.</dd> 
<dt>xscrollbar</dt> 
<dd>the <b>Scrollbar</b> widget used for horizontal scrolling (if it exists)</dd> 
<dt>yscrollbar</dt> 
<dd>the <b>Scrollbar</b> widget used for vertical scrolling (if it exists)</dd> 
<dt>corner</dt> 
<dd>a frame in the corner between the vertical and horizontal scrolbar</dd>
</dl> <h2>BUGS</h2>
<p>If a widget does not support <i>-{x,y}scrollcommand</i> options, <b>Scrolled</b> does not complain if the specified widget class does not support them. E.g.,</p>
<p>    <i>$parent</i><i></i>-&gt;<b>Scrolled</b>(<b>'Button'</b>, ...)</p>
<p>One does not get an error message or warning when one tries to configure scrollbars after the widget construction:</p>
<p>    <i>$ascrolled</i><i></i>-&gt;<b>configure</b>(<b>-scrollbars</b> =&gt; <b>'e'</b>);</p> <h2>SEE ALSO</h2>
<p>Tk::Scrollbar</p> <h2>KEYWORDS</h2>
<p>scrolled, scrollbar</p>
