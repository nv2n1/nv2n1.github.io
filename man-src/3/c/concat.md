---
title: "concat(3)"
name: "concat"
section: "3"
letter: "c"
url: "/docs/linux/man/3-concat/"
description: "concat – Join lists together"
---

<p>concat – Join lists together</p> <h2>SYNOPSIS</h2>
<p>concat ?arg arg ...?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This command joins each of its arguments together with spaces after trimming leading and trailing white-space from each of them. If all of the arguments are lists, this has the same effect as concatenating them into a single list. Arguments that are empty (after trimming) are ignored entirely. It permits any number of arguments; if no <i>arg</i>s are supplied, the result is an empty string.</p> <h2>EXAMPLES</h2>
<p>Although <b>concat</b> will concatenate lists, flattening them in the process (so giving the following interactive session):</p>
 <pre><i>%</i> <b>concat</b> a b {c d e} {f {g h}}
<i>a b c d e f {g h}</i></pre> <p>it will also concatenate things that are not lists, as can be seen from this session:</p>
 <pre><i>%</i> <b>concat</b> &quot; a b {c   &quot; d &quot;  e} f&quot;
<i>a b {c d e} f</i></pre> <p>Note also that the concatenation does not remove spaces from the middle of values, as can be seen here:</p>
 <pre><i>%</i> <b>concat</b> &quot;a   b   c&quot; { d e f }
<i>a   b   c d e f</i></pre> <p>(i.e., there are three spaces between each of the <b>a</b>, the <b>b</b> and the <b>c</b>).</p> <h2>SEE ALSO</h2>
<p>append(3tcl), eval(3tcl), join(3tcl)</p> <h2>KEYWORDS</h2>
<p>concatenate, join, list</p>
