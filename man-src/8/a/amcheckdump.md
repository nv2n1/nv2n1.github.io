---
title: "amcheckdump(8)"
name: "amcheckdump"
section: "8"
letter: "a"
url: "/docs/linux/man/8-amcheckdump/"
description: "amcheckdump – check the results of an Amanda dump"
---

<p>amcheckdump – check the results of an Amanda dump</p> <h2>SYNOPSIS</h2>
<pre><code>amcheckdump [--timestamp|-t timestamp] [--verbose] [-o configoption...] config</code></pre><h2>DESCRIPTION</h2>
<p><b>Amcheckdump</b> verifies Amanda dump images by reading them from storage volume(s) and verifying that the images can be parsed by the appropriate application (if available). For example, a GNUTAR image is passed to GNU Tar for parsing, and any errors (e.g., corrupt or missing data) are noted.</p>
<p>The application runs on the most recent dump or, if <i>--timestamp</i> is specified, on the most recent dump with that timestamp. Note that the verification is local to the Amanda server; if the dump application is not available, or is configured differently on the server than on the client, then the verification will most likely fail.</p>
<p>If a changer is available, it is used to load the required tapes. Otherwise, the application interactively requests the tapes.</p>
<p>See the &quot;<b>CONFIGURATION OVERRIDE</b>&quot; section in <b><a href="/docs/linux/man/8-amanda/">amanda</a></b>(8) for information on the -o option.</p> <h2>EXAMPLE</h2>
<pre># check the most recent dump
amcheckdump MYCONFIG
# check a specific dump from back in '78
amcheckdump MYCONFIG --timestamp 19780615</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-amanda/">amanda</a></b>(8), <b><a href="/docs/linux/man/8-amcheck/">amcheck</a></b>(8)</p>
<p>The Amanda Wiki: : http://wiki.zmanda.com/</p> <h2>AUTHOR</h2>
<p><b>Ian Turner</b> &lt;ian@zmanda.com&gt;</p>
<p>Zmanda, Inc. (http://www.zmanda.com)</p>
