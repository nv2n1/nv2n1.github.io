---
title: "mansearch(3)"
name: "mansearch"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mansearch/"
description: "mansearch – search manual page databases"
---

<p><code>mansearch</code> – search manual page databases</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;manconf.h&gt;
#include &lt;mansearch.h&gt;
int
mansearch(const struct mansearch *search, const struct manpaths *paths, int argc, char *argv[], struct manpage **res, size_t *sz);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>mansearch</code>() function returns information about manuals matching a search query from a <a href="/docs/linux/man/5-mandoc-db/">mandoc.db</a>(5) database.</p>
<p>The query arguments are as follows:</p>
<dl> 
<dt><var>const struct mansearch *search</var></dt> 
<dd>Search options, defined in <code>&lt;mansearch.h&gt;</code>.</dd> 
<dt><var>const struct manpaths *paths</var></dt> 
<dd>Directories to be searched, defined in <code>&lt;manconf.h&gt;</code>.</dd> 
<dt><var>int argc</var>, <var>char *argv[]</var></dt> 
<dd>Search criteria, usually taken from the command line.</dd>
</dl>
<p>The output arguments are as follows:</p>
<dl> 
<dt><var>struct manpage **res</var></dt> 
<dd>Returns a pointer to an array of result structures defined in <code>&lt;mansearch.h&gt;</code>. The user is expected to call <a href="/docs/linux/man/3-free/">free</a>(3) on the <var>file</var>, <var>names</var>, and <var>output</var> fields of all structures, as well as the <var>res</var> array itself.</dd> 
<dt><var>size_t *sz</var></dt> 
<dd>Returns the number of result structures contained in <var>res</var>.</dd>
</dl> <h2>IMPLEMENTATION NOTES</h2>
<p>For each manual page tree, the search is done in two steps. In the first step, a list of pages matching the search criteria is built. In the second step, the requested information about these pages is retrieved from the database and assembled into the <var>res</var> array.</p>
<p>All function mentioned here are defined in the file mansearch.c.</p> <h3>Finding matches</h3>
<p>Command line parsing is done by the function <code>exprcomp</code>() building a singly linked list of <var>expr</var> structures, using the helper functions <code>expr_and</code>() and <code>exprterm</code>().</p> <h3>Assembling the results</h3>
<p>The names, sections, and architectures of the manuals found are assembled into the <var>names</var> field of the result structure by the function <code>buildnames</code>().</p> <h2>FILES</h2>
<dl> 
<dt>mandoc.db</dt> 
<dd>The manual page database.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-apropos/">apropos</a>(1), <a href="/docs/linux/man/5-mandoc-db/">mandoc.db</a>(5), <a href="/docs/linux/man/8-makewhatis/">makewhatis</a>(8)</p> <h2>HISTORY</h2>
<p>The <code>mansearch</code>() subsystem first appeared in OpenBSD 5.6.</p> <h2>AUTHORS</h2>
<p>A module to search manual page databases was first written by Kristaps Dzonsons &lt;<a href="mailto:kristaps@bsd.lv">kristaps@bsd.lv</a>&gt; in 2011, at first using the Berkeley DB; he rewrote it for SQLite3 in 2012, and Ingo Schwarze &lt;<a href="mailto:schwarze@openbsd.org">schwarze@openbsd.org</a>&gt; removed the dependency on SQLite3 in 2016.</p>
