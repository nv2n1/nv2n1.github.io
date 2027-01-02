---
title: "xmlmerge(1)"
name: "xmlmerge"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xmlmerge/"
description: "xmlmerge – Command line tool for merging XML snippets from multiple files"
---

<p>xmlmerge – Command line tool for merging XML snippets from multiple files</p> <h2>SYNOPSIS</h2>
<pre><code>xmlmerge [options] &lt;input file(s)&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <i>xmlmerge</i> command collects XML snippets scattered to multiple files and merges them into one big XML tree.</p>
<p>This tool is used by the build process of AqBanking to merge HBCI segment definitions from several files into one big XML file.</p> <h2>OPTIONS</h2>
<p>--compact</p>
<p>Try to keep the merged XML data compact.</p>
<p>--header</p>
<p>Add a XML header to the merged XML data.</p>
<p>--help, -h</p>
<p>Output a short usage hint.</p>
<p>--logfile <i>LOGFILE</i></p>
<p>Write log messages to the file <i>LOGFILE</i>. You need to select the logging type &quot;logfile&quot; for this option having any impact. See also option &quot;--logtype&quot; for more information.</p>
<p>--loglevel <i>LOGLEVEL</i></p>
<p>Select the desired log level. Valid values are <i>emergency</i>, <i>alert</i>, <i>critical</i>, <i>error</i>, <i>warning</i>, <i>notice</i>, <i>info</i>, <i>debug</i> and <i>verbous</i>.</p>
<p>--logtype <i>LOGTYPE</i></p>
<p>Select the desired logging type. Valid values are <i>console</i>, <i>file</i> and <i>syslog</i>.</p>
<p>-o <i>OUTFILE</i></p>
<p>Write the resulting XML tree to the file <i>OUTFILE</i>. If this option is omitted the result is written to the standard output.</p>
<p>-v</p>
<p>enable verbose output.</p>
<p>--version</p>
<p>-V: Output the version of the xmlmerge tool.</p> <h2>BUGS</h2>
<p>There are now known bugs at the time of writing this manual page.</p> <h2>COPYING</h2>
<p>Copyright (C) Martin Preuß. Free use of this software is granted under the terms of the GNU Lesser General Public License (LGPL).</p>
<p>The manpage was composed by Micha Lenk and converted by the nifty tool Asciidoctor into a manpage.</p> <h2>AUTHOR</h2>
<p>Micha Lenk</p>
