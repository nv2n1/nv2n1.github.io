---
title: "function::matched_str(3)"
name: "function-matched_str"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-matched_str/"
description: "function::matched_str – Return the last matched string."
---

<p>function::matched_str – Return the last matched string.</p> <h2>SYNOPSIS</h2>
<pre><code>    matched_str:string()</code></pre><h2>ARGUMENTS</h2>
<p>None</p> <h2>DESCRIPTION</h2>
<p>returns the string matched by the last successful use of the =~ regexp matching operator. Returns an error if the last use of =~ led to a failed match.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::regex</i>(3stap)</p>
