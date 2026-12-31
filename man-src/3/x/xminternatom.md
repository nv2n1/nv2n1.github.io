---
title: "xminternatom(3)"
name: "xminternatom"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xminternatom/"
description: "XmInternAtom – A macro that returns an atom for a given name \"XmInternAtom\" \"atoms\""
---

<p><b>XmInternAtom</b> – A macro that returns an atom for a given name &quot;XmInternAtom&quot; &quot;atoms&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/AtomMgr.h&gt;
Atom XmInternAtom(
Display * display,
String name,
Boolean only_if_exists);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmInternAtom</b> returns an atom for a given name. The returned atom remains defined even after the client's connection closes. The returned atom becomes undefined when the last connection to the X server closes.</p>
<dl> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server</dd> 
<dt><i>name</i></dt> 
<dd>Specifies the name associated with the atom you want returned. The value of <i>name</i> is case dependent.</dd> 
<dt><i>only_if_exists</i></dt> 
<dd>Specifies a Boolean value. If False, the atom is created even if it does not exist. (If it does not exist, the returned atom will be <b>None</b>.) If True, the atom is created only if it exists.</dd>
</dl> <h2>RETURN</h2>
<p>Returns an atom.</p>
