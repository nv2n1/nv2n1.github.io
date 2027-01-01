---
title: "find-filter(1)"
name: "find-filter"
section: "1"
letter: "f"
url: "/docs/linux/man/1-find-filter/"
description: "find-filter – fine-grained file selection based on time attributes"
---

<p><b>find-filter</b> - fine-grained file selection based on time attributes</p> <h2>SYNOPSIS</h2>
<pre><code>$PCP_BINADM_DIR/find-filter [-v?] predicate</code></pre><h2>DESCRIPTION</h2>
<p><b>find-filter</b> is a filter for a list of file names read on standard input, and if the files match the <i>predicate</i> their names are written on standard output.</p>
<p>The supported <i>predicate</i> forms are based on the file's creation time or modification time, and take the form <b>ctime</b> or <b>mtime</b> followed by a time specification. A time specification takes the form of a <b>+</b> or <b>-</b> followed by days (a non-negative integer), optionally followed by a colon (<b>:</b>) and hours (an integer in the range 0 to 23), optionally followed by another colon (<b>:</b>) and minutes (an integer in the range 0 to 59).</p>
<p>The semantics of the time specification are that a file matches the predicate if the chosen time attribute for the file is <i>less than</i> (<b>+</b>) the current time minus the time specification, else <i>more than or equal to</i> (<b>-</b>) the current time minus the time specification. Alternatively, <b>+</b> means <i>before</i> the current time minus the time specification, and <b>-</b> means <i>at</i> or <i>after</i> the current time minus the time specification.</p>
<p><b>find-filter</b> is intended to be used to provide finer-grain and platform independent selection compared to the <b>-mtime</b> or <b>-ctime</b> options of <b><a href="/docs/linux/man/1-find/">find</a></b>(1). <b>find-filter</b> is expected to be used as a post-filter for the output from <b><a href="/docs/linux/man/1-find/">find</a></b>(1), and this is how it is used in the <b>pmlogger_daily</b>(1) scripts to select files to be compressed or culled.</p> <h2>EXAMPLES</h2>
<p>The following <i>predicate</i> examples illustrate some typical uses.</p>
<dl> 
<dt><b>mtime +3</b></dt> 
<dd>Matches files modified more than 3 days ago.</dd> 
<dt><b>ctime -0:2</b></dt> 
<dd>Matches files created in the last 2 hours.</dd> 
<dt><b>ctime +0:0:15</b></dt> 
<dd>Matches files created more than 15 minutes ago.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>There are none, unless the <b>-v</b> option is used, in which case some diagnostics are written to standard error.</p>
<p>Exit status is always zero, unless there are errors found when parsing the command line arguments.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-find/">find</a></b>(1) and <b>pmlogger_daily</b>(1).</p>
