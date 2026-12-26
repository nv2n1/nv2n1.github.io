---
title: "xtreleasepropertyatom(3)"
name: "xtreleasepropertyatom"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xtreleasepropertyatom/"
description: "XtReservePropertyAtom, XtReleasePropertyAtom – maintain a cache of property atoms"
---

<p>XtReservePropertyAtom, XtReleasePropertyAtom – maintain a cache of property atoms</p> <h2>SYNTAX</h2>
<p>#include &lt;X11/Intrinsic.h&gt;</p>
<p>Atom XtReservePropertyAtom(Widget <i>w</i>);</p>
<p>void XtReleasePropertyAtom(Widget <i>w</i>, Atom <i>atom</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>w</i></dt> 
<dd>Specifies the widget used to reserve the atom.</dd> 
<dt><i>atom</i></dt> 
<dd>Specifies the atom whose reservation is to be released.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>XtReservePropertyAtom</b> returns an atom that may be used for properties in conjunction with conversion requests from widget <i>w</i>. The atom returned will be unique for the display of the widget specified.</p> <h2>SEE ALSO</h2>
<p><i>X Toolkit Intrinsics - C Language Interface</i> <br/> <i>Xlib - C Language X Interface</i></p>
