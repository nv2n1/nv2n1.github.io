---
title: "xtappaddactions(3)"
name: "xtappaddactions"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xtappaddactions/"
description: "XtAppAddActions – register an action table"
---

<p>XtAppAddActions – register an action table</p> <h2>SYNTAX</h2>
<p>#include &lt;X11/Intrinsic.h&gt;</p>
<p>void XtAppAddActions(XtAppContext <i>app_context</i>, XtActionList <i>actions</i>, Cardinal <i>num_actions</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>app_context</i></dt> 
<dd>Specifies the application context.</dd> 
<dt><i>actions</i></dt> 
<dd>Specifies the action table to register.</dd> 
<dt><i>num_args</i></dt> 
<dd>Specifies the number of entries in this action table.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XtAppAddActions</b> function adds the specified action table and registers it with the translation manager.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-xtparsetranslationtable/">XtParseTranslationTable</a>(3) <br/> <i>X Toolkit Intrinsics - C Language Interface</i> <br/> <i>Xlib - C Language X Interface</i></p>
