---
title: "bup-prune-older(1)"
name: "bup-prune-older"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bup-prune-older/"
description: "bup-prune-older – remove older saves"
---

<p>bup-prune-older – remove older saves</p> <h2>SYNOPSIS</h2>
<pre><code>bup prune-older [options...] &lt;branch...&gt;</code></pre><h2>DESCRIPTION</h2>
<p>bup prune-older removes (permanently deletes) all saves except those preserved by the various keep arguments detailed below. At least one keep argument must be specified. This command is equivalent to a suitable bup rm invocation followed by bup gc.</p>
<p>WARNING: This is one of the few bup commands that modifies your archive in intentionally destructive ways. Though if an attempt to join or restore the data you still care about after a prune-older succeeds, that’s a fairly encouraging sign that the commands worked correctly. (The dev/compare-trees command in the source tree can be used to help test before/after results.)</p> <h2>KEEP PERIODS</h2>
<p>A --keep PERIOD (as required below) must be an integer followed by a scale, or “forever”. For example, 12y specifies a PERIOD of twelve years. Here are the valid scales:</p>
<ul> <li>s indicates seconds</li> <li>min indicates minutes (60s)</li> <li>h indicates hours (60m)</li> <li>d indicates days (24h)</li> <li>w indicates weeks (7d)</li> <li>m indicates months (31d)</li> <li>y indicates years (366d)</li> <li>forever is infinitely far in the past</li>
</ul>
<p>As indicated, the PERIODS are computed with respect to the current time, or the --wrt value if specified, and do not respect any calendar, so --keep-dailies-for 5d means a period starting exactly 5 * 24 * 60 * 60 seconds before the starting point.</p> <h2>OPTIONS</h2>
<dl> 
<dt>--keep-all-for PERIOD</dt> 
<dd>when no smaller time scale --keep option applies, retain all saves within the given period.</dd> 
<dt>--keep-dailies-for PERIOD</dt> 
<dd>when no smaller time scale --keep option applies, retain the newest save for any day within the given period.</dd> 
<dt>--keep-monthlies-for PERIOD</dt> 
<dd>when no smaller time scale --keep option applies, retain the newest save for any month within the given period.</dd> 
<dt>--keep-yearlies-for PERIOD</dt> 
<dd>when no smaller time scale --keep option applies, retain the newest save for any year within the given period.</dd> 
<dt>--wrt UTC_SECONDS</dt> 
<dd>when computing a keep period, place the most recent end of the range at UTC_SECONDS, and any saves newer than this will be kept.</dd> 
<dt>--pretend</dt> 
<dd>don’t do anything, just list the actions that would be taken to standard output, one action per line like this:</dd>
<dd> <pre>- SAVE
+ SAVE
...
    </pre> </dd></dl> <dl> 
<dt>--gc</dt> 
<dd>garbage collect the repository after removing the relevant saves. This is the default behavior, but it can be avoided with --no-gc.</dd> 
<dt>--gc-threshold N</dt> 
<dd>only rewrite a packfile if it’s over N percent garbage; otherwise leave it alone. The default threshold is 10%.</dd> 
<dt>-<i>#</i>, --compress <i>#</i></dt> 
<dd>set the compression level when rewriting archive data to # (a value from 0-9, where 9 is the highest and 0 is no compression). The default is 1 (fast, loose compression).</dd> 
<dt>-v, --verbose</dt> 
<dd>increase verbosity (can be specified more than once).</dd>
</dl> <h2>NOTES</h2>
<p>When --verbose is specified, the save periods will be summarized to standard error with lines like this:</p>
<dl> 
 
<dd> <pre>keeping monthlies since 1969-07-20-201800
keeping all yearlies
...
    </pre> </dd>
</dl>
<p>It’s possible that the current implementation might not be able to format the date if, for example, it is far enough back in time. In that case, you will see something like this:</p>
<dl> 
 
<dd> <pre>keeping yearlies since -30109891477 seconds before 1969-12-31-180000
...
    </pre> </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
 
<dd> <pre># Keep all saves for the past month, and any newer monthlies for
# the past year.  Delete everything else.
$ bup prune-older --keep-all-for 1m --keep-monthlies-for 1y
# Keep all saves for the past 6 months and delete everything else,
# but only on the semester branch.
$ bup prune-older --keep-all-for 6m semester
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p>bup-rm(1), bup-gc(1), and bup-fsck(1)</p> <h2>BUP</h2>
<p>Part of the bup(1) suite.</p> <h2>AUTHORS</h2>
<p>Rob Browning <a href="mailto:rlb@defaultvalue.org">rlb@defaultvalue.org</a>.</p>
