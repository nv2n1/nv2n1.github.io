---
title: "typemaker(1)"
name: "typemaker"
section: "1"
letter: "t"
url: "/docs/linux/man/1-typemaker/"
description: "typemaker – source and header file generator for Gwenhywfar and AqBanking data structures"
---

<p>typemaker – source and header file generator for Gwenhywfar and AqBanking data structures</p> <h2>SYNOPSIS</h2>
<pre><code>typemaker [options] &lt;input file(s)&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This tool generates source and header files for simple data containers from XML files. It creates fromDb and toDb functions for structs and getters and setters for any member.</p>
<p>This makes it easier to maintain data containers with many members (as in AB_TRANSACTION).</p>
<p>A member you add to the XML file will immediately be loaded, saved, destroyed and copied with the rest of the struct upon request (e.g. _fromDb() will load all members from a GWEN_DB).</p>
<p>The current version creates a C file and headers for it.</p>
<p>It also creates appropriate API documentation if provided with the source XML file.</p> <h2>OPTIONS</h2>
<p>-v</p>
<p>Increase the verbosity level.</p>
<p>--logfile LOGFILE</p>
<p>Specify a name for the logfile.</p>
<p>--logtype LOGTYPE</p>
<p>Specify the log type.</p>
<p>--loglevel LOGLEVEL</p>
<p>Specify the log level.</p>
<p>-d DOMAIN</p>
<p>DOMAIN is the name of the API, e.g. for AqBanking you would choose AQBANKING_API, for Gwen GWENHYWFAR_API etc. This is used with the list and heritage macros.</p>
<p>-o OUTFILE</p>
<p>Specify the name of the output file (stdout if omitted).</p>
<p>--compact</p>
<p>Write a more compact file.</p>
<p>-V, --version</p>
<p>Print version of this tool and exit</p> <h2>BUGS</h2>
<p>There are no known bugs at the time of writing this manual page.</p> <h2>COPYING</h2>
<p>Copyright (C) Martin Preuß. Free use of this software is granted under the terms of the GNU Lesser General Public License (LGPL).</p>
<p>The manpage was composed by Micha Lenk and converted by the nifty tool Asciidoctor into a manpage.</p> <h2>AUTHOR</h2>
<p>Micha Lenk</p>
