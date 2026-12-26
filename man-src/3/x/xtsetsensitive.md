---
title: "xtsetsensitive(3)"
name: "xtsetsensitive"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xtsetsensitive/"
description: "XtSetSensitive, XtIsSensitive – set and check a widget's sensitivity state"
---

<p>XtSetSensitive, XtIsSensitive – set and check a widget's sensitivity state</p> <h2>SYNTAX</h2>
<p>#include &lt;X11/Intrinsic.h&gt;</p>
<p>void XtSetSensitive(Widget <i>w</i>, Boolean <i>sensitive</i>);</p>
<p>Boolean XtIsSensitive(Widget <i>w</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>sensitive</i></dt> 
<dd>Specifies a Boolean value that indicates whether the widget should receive keyboard and pointer events.</dd> 
<dt><i>w</i></dt> 
<dd>Specifies the widget.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XtSetSensitive</b> function first calls <b>XtSetValues</b> on the current widget with an argument list specifying that the sensitive field should change to the new value. It then recursively propagates the new value down the managed children tree by calling <b>XtSetValues</b> on each child to set the ancestor_sensitive to the new value if the new values for sensitive and the child's ancestor_sensitive are not the same.</p>
<p><b>XtSetSensitive</b> calls <b>XtSetValues</b> to change sensitive and ancestor_sensitive. Therefore, when one of these changes, the widget's set_values procedure should take whatever display actions are needed (for example, greying out or stippling the widget).</p>
<p><b>XtSetSensitive</b> maintains the invariant that if parent has either sensitive or ancestor_sensitive <b>False</b>, then all children have ancestor_sensitive <b>False</b>.</p>
<p>The <b>XtIsSensitive</b> function returns <b>True</b> or <b>False</b> to indicate whether or not user input events are being dispatched. If both core.sensitive and core.ancestor_sensitive are <b>True</b>, <b>XtIsSensitive</b> returns <b>True</b>; otherwise, it returns <b>False</b>.</p> <h2>SEE ALSO</h2>
<p><i>X Toolkit Intrinsics - C Language Interface</i> <br/> <i>Xlib - C Language X Interface</i></p>
