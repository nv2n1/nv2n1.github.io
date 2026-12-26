---
title: "xremovefromsaveset(3)"
name: "xremovefromsaveset"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xremovefromsaveset/"
description: "XChangeSaveSet, XAddToSaveSet, XRemoveFromSaveSet – change a client's save set"
---

<p>XChangeSaveSet, XAddToSaveSet, XRemoveFromSaveSet – change a client's save set</p> <h2>SYNTAX</h2>
<p>int XChangeSaveSet(Display *<i>display</i>, Window <i>w</i>, int <i>change_mode</i>);</p>
<p>int XAddToSaveSet(Display *<i>display</i>, Window <i>w</i>);</p>
<p>int XRemoveFromSaveSet(Display *<i>display</i>, Window <i>w</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>change_mode</i></dt> 
<dd>Specifies the mode. You can pass <b>SetModeInsert</b> or <b>SetModeDelete</b>.</dd> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>w</i></dt> 
<dd>Specifies the window that you want to add or delete from the client's save-set.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Depending on the specified mode, <b>XChangeSaveSet</b> either inserts or deletes the specified window from the client's save-set. The specified window must have been created by some other client, or a <b>BadMatch</b> error results.</p>
<p><b>XChangeSaveSet</b> can generate <b>BadMatch</b>, <b>BadValue</b>, and <b>BadWindow</b> errors.</p>
<p>The <b>XAddToSaveSet</b> function adds the specified window to the client's save-set. The specified window must have been created by some other client, or a <b>BadMatch</b> error results.</p>
<p><b>XAddToSaveSet</b> can generate <b>BadMatch</b> and <b>BadWindow</b> errors.</p>
<p>The <b>XRemoveFromSaveSet</b> function removes the specified window from the client's save-set. The specified window must have been created by some other client, or a <b>BadMatch</b> error results.</p>
<p><b>XRemoveFromSaveSet</b> can generate <b>BadMatch</b> and <b>BadWindow</b> errors.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>BadMatch</b></dt> 
<dd>Some argument or pair of arguments has the correct type and range but fails to match in some other way required by the request.</dd> 
<dt><b>BadValue</b></dt> 
<dd>Some numeric value falls outside the range of values accepted by the request. Unless a specific range is specified for an argument, the full range defined by the argument's type is accepted. Any argument defined as a set of alternatives can generate this error.</dd> 
<dt><b>BadWindow</b></dt> 
<dd>A value for a Window argument does not name a defined Window.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xreparentwindow/">XReparentWindow</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>
