---
title: "function::ngroups(3)"
name: "function-ngroups"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-ngroups/"
description: "function::ngroups – Number of subexpressions in the last match."
---

<p>function::ngroups – Number of subexpressions in the last match.</p> <h2>SYNOPSIS</h2>
<pre><code>    ngroups:long()</code></pre><h2>ARGUMENTS</h2>
<p>None</p> <h2>DESCRIPTION</h2>
<p>returns the number of subexpressions from the last successful use of the =~ regex matching operator.</p>
<p>Note that this number includes subexpressions which are present in the regex but did not match any string; for example, given the regex “a|(b)”, the subexpressions will count the group for (b) regardless of whether it matched a string or not. Throws an error if the last use of =~ was a failed match.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::regex</i>(3stap)</p>
