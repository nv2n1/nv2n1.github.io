---

title: "pmempool-check(1)"
name: "pmempool-check"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmempool-check/"
description: "pmempool-check – Check and repair Persistent Memory Pool"
---

<p> pmempool-check &#8211; Check and repair Persistent Memory Pool</p>
<h2>SYNOPSIS</h2>
<p> <code>pmempool check</code> [&lt;options&gt;] &lt;file&gt;</p>
<h2>DESCRIPTION</h2>
<p> The <code>pmempool</code> invoked with <code>check</code> command checks consistency of a given pool file. If the pool file is consistent <code>pmempool</code> exits with 0 value. If the pool file is not consistent non-zero error code is returned. </p>
<p> In case of any errors, the proper message is printed. The verbosity level may be increased using <code>-v</code> option. The output messages may be also suppressed using <code>-q</code> option. </p>
<p> It is possible to try to fix encountered problems using <code>-r</code> option. In order to be sure this will not corrupt your data you can either create backup of the pool file using <code>-b</code> option or just print what would be fixed without modifying original pool using <code>-N</code> option. </p>
<h3>Available options:</h3>
<p> <code>-r, --repair</code></p>
<dl>
<dd> Try to repair a pool file if possible.</dd></dl>
<p> <code>-y, --yes</code></p>
<dl>
<dd> Answer yes on all questions.</dd></dl>
<p> <code>-N, --no-exec</code></p>
<dl>
<dd> Don&#8217;t execute, just show what would be done.</dd></dl>
<p> <code>-b, --backup &lt;file&gt;</code></p>
<dl>
<dd> Create backup of a pool file before executing. Terminate if it is <i>not</i> possible to create a backup file. This option requires <code>-r</code> option.</dd></dl>
<p> <code>-q, --quiet</code></p>
<dl>
<dd> Be quiet and don&#8217;t print any messages.</dd></dl>
<p> <code>-v, --verbose</code></p>
<dl>
<dd> Be more verbose.</dd></dl>
<p> <code>-h, --help</code></p>
<dl>
<dd> Display help message and exit.</dd></dl>
<h2>EXAMPLES</h2>
<dl>
<dt>pmempool check pool.bin</dt>
<dd> # Check consistency of pool.bin pool file</dd>
<dt>pmempool check &#8211;repair &#8211;backup pool.bin.backup pool.bin</dt>
<dd> # Check consistency of pool.bin pool file, create backup and repair if necessary.</dd>
<dt>pmempool check -rvN pool.bin</dt>
<dd> # Check consistency of pool.bin pool file, print what would be repaired with increased verbosity level.</dd></dl>
<h2>SEE ALSO</h2>
<p> <code>libpmemblk(3) libpmemlog(3) <a href="/docs/linux/man/1-pmempool/">pmempool</a>(1)</code></p>
<h2>PMEMPOOL</h2>
<p> Part of the <code><a href="/docs/linux/man/1-pmempool/">pmempool</a>(1)</code> suite. </p>
