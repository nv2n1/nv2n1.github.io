---
title: "function::matched(3)"
name: "function-matched"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-matched/"
description: "function::matched – Return a given matched subexpression."
---

<p>function::matched – Return a given matched subexpression.</p> <h2>SYNOPSIS</h2>
<pre><code>    matched:string(n:long)</code></pre><h2>ARGUMENTS</h2>
<p><i>n</i></p>
<p>index to the subexpression to return. 0 corresponds to the entire regular expression.</p> <h2>DESCRIPTION</h2>
<p>returns the content of the n'th subexpression of the last successful use of the =~ regex matching operator. Returns an empty string if the n'th subexpression was not matched (e.g. due to alternation). Throws an error if the last use of =~ was a failed match, or if fewer than n subexpressions are present in the original regexp.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::regex</i>(3stap)</p>
