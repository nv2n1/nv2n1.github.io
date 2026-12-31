---
title: "amstatus(8)"
name: "amstatus"
section: "8"
letter: "a"
url: "/docs/linux/man/8-amstatus/"
description: "amstatus – display the state of an Amanda run"
---

<p>amstatus – display the state of an Amanda run</p> <h2>SYNOPSIS</h2>
<pre><code>amstatus [--file amdumpfile] [--[no]detail] [--[no]summary] [--[no]taped] [--[no]stats] [--[no]locale-independent-date-format] [--config] config</code></pre><h2>DESCRIPTION</h2>
<p><b>Amstatus</b> gives the current state of the Amanda run specified by the <i>config</i> configuration. If there is no active Amanda running, it summarizes the result of the last run. It may also be used to summarize the results of a previous run.</p>
<p>See the <b><a href="/docs/linux/man/8-amanda/">amanda</a></b>(8) man page for more details about Amanda.</p> <h2>OPTIONS</h2>
<p>All options may be abbreviated to the shortest non-ambiguous sub-string. If no options are given, everything is displayed.</p>
<p><b>[--config] config</b></p>
<p>Specify the Amanda configuration you want to display the state for.</p>
<p><b>--file amdumpfile</b></p>
<p>Specify an alternate file instead of the <i>amdump</i> or <i>amflush</i> file.</p>
<p><b>--detail</b></p>
<p>Display a detail of each dles.</p>
<p><b>--summary</b></p>
<p>Display a summary of the state of the run.</p>
<p><b>--taped</b></p>
<p>Display each tape used in the summary of the state of the run.</p>
<p><b>--stats|statistics</b></p>
<p>Display statistics about active-time of taper and dumpers.</p>
<p><b>--locale-independent-date-format</b></p>
<p>Output the date in a locale independent format. The format is the same executing: date +'%Y-%m-%d %H:%M:%S %Z'</p> <h2>EXAMPLE</h2>
<p>Run the following command in a shell when a backup is running:</p>

<pre>    watch amstatus CONF --summary --notaped</pre> <h2>EXIT CODE</h2>
<p>The exit code of <b>amstatus</b> is the ORed value of:</p>
<pre> 0  = success
 1  = error
 4  = a dle failed
 8  = Don't know the status of a dle (RESULT_MISSING in the report)
 16 = tape error or no more tape</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-amanda/">amanda</a></b>(8), <b><a href="/docs/linux/man/8-amcheck/">amcheck</a></b>(8), <b><a href="/docs/linux/man/8-amdump/">amdump</a></b>(8), <b><a href="/docs/linux/man/8-amrestore/">amrestore</a></b>(8), <b><a href="/docs/linux/man/8-amadmin/">amadmin</a></b>(8)</p>
<p>The Amanda Wiki: : http://wiki.zmanda.com/</p> <h2>AUTHOR</h2>
<p><b>Stefan G. Weichinger</b> &lt;sgw@amanda.org&gt;</p>
