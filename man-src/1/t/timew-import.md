---
title: "timew-import(1)"
name: "timew-import"
section: "1"
letter: "t"
url: "/docs/linux/man/1-timew-import/"
description: "timew-import – import time-tracking data from files"
---

<p>timew-import – import time-tracking data from files</p> <h2>SYNOPSIS</h2>
<pre><code>timew import [&lt;file&gt;...]</code></pre><h2>DESCRIPTION</h2>
<p>Import tracked time from file. If no files are specified, the command will read from standard input.</p>
<p>The data to import has to be in JSON format, as exported by <b>timew-export</b>(1), i.e. a single array with interval objects.</p>
<p>When importing, the intervals are checked for overlaps with existing intervals. If an overlap is found, the import will abort at the first overlap and no more intervals are imported, unless the :adjust hint is specified.</p>
<p>In general, it is recommended to create a backup of your data before importing.</p> <h2>HINTS</h2>
<p><b>:adjust</b></p>
<p>When given, the imported interval will overwrite any existing intervals that it overlaps with.</p> <h2>EXAMPLES</h2>
<p><b>Import intervals from a file</b></p> <p>Import intervals from a single file:</p>
 <pre>timew import intervals.json</pre> <p>Any file path that does not start with a / is interpreted as relative to the current working directory.</p> <p><b>Import intervals from multiple files</b></p> <p>One can also use shell wildcards and absolute paths:</p>
 <pre>timew import /path/to/intervals/*.json</pre> <p><b>Import intervals from standard input</b></p> <p>Import intervals from stdin:</p>
 <pre>timew export | ssh &lt;server&gt; 'timew import'</pre> <p>This is especially useful for synchronizing intervals between different machines.</p>
