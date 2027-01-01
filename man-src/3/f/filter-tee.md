---
title: "Filter::tee(3)"
name: "filter-tee"
section: "3"
letter: "f"
url: "/docs/linux/man/3-filter-tee/"
description: "Filter::tee – tee source filter"
---

<p>Filter::tee – tee source filter</p> <h2>SYNOPSIS</h2>
<pre><code>    use Filter::tee 'filename' ;
    use Filter::tee '&gt;filename' ;
    use Filter::tee '&gt;&gt;filename' ;</code></pre><h2>DESCRIPTION</h2>
<p>This filter copies all text from the line after the &quot;use&quot; in the current source file to the file specified by the parameter &quot;filename&quot;.</p>
<p>By default and when the filename is prefixed with a '&gt;' the output file will be emptied first if it already exists.</p>
<p>If the output filename is prefixed with '&gt;&gt;' it will be opened for appending.</p>
<p>This filter is useful as a debugging aid when developing other source filters.</p> <h2>AUTHOR</h2>
<p>Paul Marquess</p> <h2>DATE</h2>
<p>20th June 1995.</p>
