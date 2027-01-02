---
title: "tixGetInt(3)"
name: "tixgetint"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tixgetint/"
description: "tixGetInt – Get the integer value of a string."
---

<p>See the file man.macros.</p>
 <h2>NAME</h2>
<p>tixGetInt - Get the integer value of a string.</p> <h2>SYNOPSIS</h2>
<pre><code>tixGetInt ?-nocomplain? ?-trunc? string</code></pre><h2>DESCRIPTION</h2>
<p>The command <b>tixGetInt</b> converts any number into an integer number. By default, it will round the number to the nearest integer. When the <b>-trunc</b> option is specified, the number is truncated instead of rounded.</p>
<p>When the string is not a valid TCL numerical value and the <b>-nocomplain</b> option is specified, <b>tixGetInt</b> will return &quot;0&quot;. Otherwise it will generate an error.</p> <h2>KEYWORDS</h2>
<p>Tix(n)</p>
