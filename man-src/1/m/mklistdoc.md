---
title: "mklistdoc(1)"
name: "mklistdoc"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mklistdoc/"
description: "mklistdoc – expands GWEN_LIST macros and create a header file suitable for Doxygen for every encounterd list definition macro"
---

<p>mklistdoc – expands GWEN_LIST macros and create a header file suitable for Doxygen for every encounterd list definition macro</p> <h2>SYNOPSIS</h2>
<pre><code>mklistdoc [options] &lt;input file(s)&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <i>mklistdoc</i> command parses header files and expands GWEN_LIST macros to create a header file suitable for Doxygen for every encounterd list definition macro. The generated output is sent to STDOUT.</p>
<p>This tool is used by the build process of AqBanking to generate a more complete AqBanking API documentation.</p> <h2>OPTIONS</h2>
<p>-v</p>
<p>Increase the verbosity level.</p>
<p>-I</p>
<p>path to GWEN include headers</p> <h2>BUGS</h2>
<p>There are now known bugs at the time of writing this manual page.</p> <h2>COPYING</h2>
<p>Copyright (C) Martin Preuß. Free use of this software is granted under the terms of the GNU Lesser General Public License (LGPL).</p>
<p>The manpage was composed by Micha Lenk and converted by the nifty tool Asciidoctor into a manpage.</p> <h2>AUTHOR</h2>
<p>Micha Lenk</p>
