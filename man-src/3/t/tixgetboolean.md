---
title: "tixGetBoolean(3)"
name: "tixgetboolean"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tixgetboolean/"
description: "tixGetBoolean – Get the boolean value of a string."
---

<p>See the file man.macros.</p>
 <h2>NAME</h2>
<p>tixGetBoolean - Get the boolean value of a string.</p> <h2>SYNOPSIS</h2>
<pre><code>tixGetBoolean ?-nocomplain? string</code></pre><h2>DESCRIPTION</h2>
<p>The command <b>tixGetBoolean</b> returns &quot;0&quot; if the string is a valid TCL string for the boolean value FALSE. It returns &quot;1&quot; if the string is a valid TCL string for the boolean value TRUE.</p>
<p>When the string is not a valid TCL boolean value and the <b>-nocomplain</b> option is specified, <b>tixGetBoolean</b> will return &quot;0&quot;. Otherwise it will generate an error.</p> <h2>KEYWORDS</h2>
<p>Tix(n)</p>
