---
title: "xmgettabgroup(3)"
name: "xmgettabgroup"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmgettabgroup/"
description: "XmGetTabGroup – Returns the widget ID of a tab group \"XmGetTabGroup\" \"traversal functions\" \"XmGetTabGroup\""
---

<p><b>XmGetTabGroup</b> – Returns the widget ID of a tab group &quot;XmGetTabGroup&quot; &quot;traversal functions&quot; &quot;XmGetTabGroup&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
Widget XmGetTabGroup(
Widget widget);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmGetTabGroup</b> returns the widget ID of the tab group that contains the specified widget.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies a widget ID within a tab group</dd>
</dl> <h2>RETURN</h2>
<p>Returns the widget ID of a tab group or shell, determined as follows:</p>
<dl> 
<dt> •</dt> 
<dd>If <i>widget</i> is a tab group or shell, returns <i>widget</i></dd> 
<dt> •</dt> 
<dd>If neither <i>widget</i> nor any ancestor up to the nearest shell is a tab group, returns the nearest ancestor of <i>widget</i> that is a shell</dd> 
<dt> •</dt> 
<dd>Otherwise, returns the nearest ancestor of <i>widget</i> that is a tab group</dd>
</dl> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmaddtabgroup/">XmAddTabGroup</a></b>(3), <b><a href="/docs/linux/man/3-xmmanager/">XmManager</a></b>(3), and <b><a href="/docs/linux/man/3-xmprimitive/">XmPrimitive</a></b>(3).</p>
