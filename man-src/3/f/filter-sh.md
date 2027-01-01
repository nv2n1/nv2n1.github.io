---
title: "Filter::sh(3)"
name: "filter-sh"
section: "3"
letter: "f"
url: "/docs/linux/man/3-filter-sh/"
description: "Filter::sh – sh source filter"
---

<p>Filter::sh – sh source filter</p> <h2>SYNOPSIS</h2>
<pre><code>    use Filter::sh 'command' ;</code></pre><h2>DESCRIPTION</h2>
<p>This filter pipes the current source file through the program which corresponds to the &quot;command&quot; parameter using the Bourne shell.</p>
<p>As with all source filters its scope is limited to the current source file only. Every file you want to be processed by the filter must have a</p>

<pre>    use Filter::sh 'command' ;
</pre>
<p>near the top.</p>
<p>Here is an example script which uses the filter:</p>

<pre>    use Filter::sh 'tr XYZ PQR' ;
    $a = 1 ;
    print &quot;XYZ a = $a\n&quot; ;
</pre>
<p>And here is what it will output:</p>

<pre>    PQR = 1
</pre> <h2>WARNING</h2>
<p>You should be <i>very</i> careful when using this filter. Because of the way the filter is implemented it is possible to end up with deadlock.</p>
<p>Be especially careful when stacking multiple instances of the filter in a single source file.</p> <h2>AUTHOR</h2>
<p>Paul Marquess</p> <h2>DATE</h2>
<p>11th December 1995.</p>
