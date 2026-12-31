---

title: "pmempool-check(1)"
name: "pmempool-check"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmempool-check/"
description: "pmempool-check – check and repair persistent memory pool"
---

<p><b>pmempool-check</b> - check and repair persistent memory pool</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>$ pmempool check [&lt;options&gt;] &lt;file&gt;
    </pre> </dd>
</dl><h2>NOTE</h2> <p>NOTICE: The <b>libpmemblk</b> and <b>libpmemlog</b> libraries are deprecated since PMDK 1.13.0 release.</p> <h2>DESCRIPTION</h2>
<p>The <b>pmempool</b> invoked with <i>check</i> command checks consistency of a given pool file. If the pool file is consistent <b>pmempool</b> exits with 0 value. If the pool file is not consistent non-zero error code is returned.</p>
<p>In case of any errors, the proper message is printed. The verbosity level may be increased using <b>-v</b> option. The output messages may be also suppressed using <b>-q</b> option.</p>
<p>It is possible to try to fix encountered problems using <b>-r</b> option. In order to be sure this will not corrupt your data you can either create backup of the pool file using <b>-b</b> option or just print what would be fixed without modifying original pool using <b>-N</b> option.</p> <p>NOTE: Currently, checking the consistency of a <i>pmemobj</i> pool is <b>not</b> supported.</p> <h3>Available options:</h3>
<p>-r, --repair</p>
<p>Try to repair a pool file if possible.</p>
<p>-y, --yes</p>
<p>Answer yes on all questions.</p>
<p>-d, --dry-run</p>
<p>Don’t execute, just show what would be done. Not supported on Device DAX.</p>
<p>-N, --no-exec</p>
<p>Deprecated alias for dry-run.</p>
<p>-b, --backup &lt;file&gt;</p>
<p>Create backup of a pool file before executing. Terminate if it is <i>not</i> possible to create a backup file. This option requires <b>-r</b> option.</p>
<p>-a, --advanced</p>
<p>Perform advanced repairs. This option enables more aggressive steps in attempts to repair a pool. This option requires -r, --repair.</p>
<p>-q, --quiet</p>
<p>Be quiet and don’t print any messages.</p>
<p>-v, --verbose</p>
<p>Be more verbose.</p>
<p>-h, --help</p>
<p>Display help message and exit.</p> <h2>EXAMPLE</h2>
<dl> 
 
<dd> <pre>$ pmempool check pool.bin
    </pre> </dd>
</dl>
<p>Check consistency of “pool.bin” pool file</p>
<dl> 
 
<dd> <pre>$ pmempool check --repair --backup pool.bin.backup pool.bin
    </pre> </dd>
</dl>
<p>Check consistency of “pool.bin” pool file, create backup and repair if necessary.</p>
<dl> 
 
<dd> <pre>$ pmempool check -rvN pool.bin
    </pre> </dd>
</dl>
<p>Check consistency of “pool.bin” pool file, print what would be repaired with increased verbosity level.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pmempool/">pmempool</a></b>(1), <b>libpmemblk</b>(7), <b>libpmemlog</b>(7), <b>libpmemobj</b>(7), <b>libpmempool</b>(7) and <b>&lt;https://pmem.io&gt;</b></p>
