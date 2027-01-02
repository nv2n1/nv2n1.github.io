---
title: "timew-report(1)"
name: "timew-report"
section: "1"
letter: "t"
url: "/docs/linux/man/1-timew-report/"
description: "timew-report – run an extension report"
---

<p>timew-report – run an extension report</p> <h2>SYNOPSIS</h2>
<pre><code>timew [report] &lt;report&gt; [&lt;range&gt;] [&lt;tag&gt;...]
timew [report] &lt;report&gt; &lt;id&gt;...</code></pre><h2>DESCRIPTION</h2>
<p>Runs an extension report, and supports filtering data. The 'report' command itself is optional, which means that these two commands are equivalent:</p>
 <pre>$ timew report foo :week
$ timew        foo :week</pre> <p>This does however assume there is a 'foo' extension installed.</p>
<p>The return code is the return code of the extension. If the extension produces no output and a non-zero rc, then 255 is returned.</p>
<p>Filtering is either possible by range and/or tags, or by ids.</p> <h2>CONFIGURATION</h2>
<p><b>reports.range</b></p>
<p>Sets the default date range for all reports. The value has to correspond to a range hint, see <b>timew-hints</b>(7). Defaults to all</p>
<p><b>reports.</b><i>&lt;name&gt;</i><b>.range</b></p>
<p>Set the date range for report <i>name</i>, used if no <i>range</i> is given on the command line. Here, <i>name</i> is the name of the report executable without its extension (i.e. a report executable 'foo.py' is referred to by 'foo'). The value has to correspond to a range hint, see <b>timew-hints</b>(7). Defaults to the value of <b>reports.range</b>.</p>
