---

title: "clufter-ccs-disable-rg(1)"
name: "clufter-ccs-disable-rg"
section: "1"
letter: "c"
url: "/docs/linux/man/1-clufter-ccs-disable-rg/"
description: "clufter – ccs-disable-rg"
---

<p> clufter &#8211; ccs-disable-rg</p>
<h2>SYNOPSIS</h2>
<p> <code>clufter</code> [<i>&lt;global option&gt; </i>&#8230;] <i>ccs-disable-rg </i>[<i>&lt;cmd option </i>&#8230;<i>&gt;</i>]</p>
<h2>DESCRIPTION</h2>
<p> Make config. prevent RGManager from (accidentally) starting</p>
<h2>OPTIONS</h2>
<dl>
<dt><code>-h</code>, <code>--help</code></dt>
<dd> show help message and exit</dd>
<dt><code>-H</code>, <code>--help-full</code></dt>
<dd> full help message and exit</dd>
<dd> Command options:</dd>
<dt><code>-i</code> INPUT, <code>--input</code>=<i>INPUT</i></dt>
<dd> input CMAN-based cluster configuration file [/etc/cluster/cluster.conf]</dd>
<dt><code>-o</code> OUTPUT, <code>--output</code>=<i>OUTPUT</i></dt>
<dd> output file with RGManager being declaratively disabled [cluster-disabledrg-{ccs-disable-rg.in.hash}.conf]</dd>
<dt><code>-n</code>, <code>--noversionbump</code></dt>
<dd> prevent incrementing in-document configuration version [disabled]</dd>
<dt><code>--noop</code>=<i>NOOP</i></dt>
<dd> (Advanced) debug only: NOOPize filter (2+: repeat) [none out of ccs-disable-rg, ccs-version-bump]</dd>
<dt><code>--dump</code>=<i>DUMP</i></dt>
<dd> (Advanced) debug only: dump (intermediate) output of the filter (2+: repeat) [none out of ccs-disable-rg, ccs-version-bump, ANY]</dd>
<dd> Common options:</dd>
<dd> Either in global (before &lt;cmd&gt;) or command scope (after &lt;cmd&gt;).</dd>
<dt><code>--sys</code>=<i>SYS</i></dt>
<dd> (Advanced) override autodetected system [linux]</dd>
<dt><code>--dist</code>=<i>DIST</i></dt>
<dd> override target distro (for SYS=linux; see <code>--list-dists</code>) [centos,7.2.1511,Core]</dd>
<dt><code>-q</code>, <code>--quiet</code></dt>
<dd> refrain from unnecesary messages (usually on stderr)</dd>
<dt><code>--color</code>=<i>[WHEN]</i></dt>
<dd> colorize messages if available [auto out of auto, never, always]</dd>
<dt><code>-d</code>, <code>--debug</code></dt>
<dd> shortcut for <code>--loglevel</code>=<i>DEBUG</i></dd>
<dt><code>--logfile</code>=<i>FILE</i></dt>
<dd> specify log file (instead of stderr)</dd>
<dt><code>--loglevel</code>=<i>LEVEL</i></dt>
<dd> specify log level [WARNING out of NOTSET, DEBUG, INFO, WARNING, ERROR, CRITICAL]</dd></dl>
<p> Arguments to value-based `command options&#8217; can go without labels when the order wrt. parsing logic respected; skipping those backed by default values otherwise requiring specification then allowed by syntactic sugar: all can be passed as a single, first, ::-delimited argument; magic files: `-&#8216;, `@DIGIT+&#8217;. `{formula}&#8217; in output file spec: input-backed (e.g. hash) substitution recipe. All available commands listed as `clufter <code>--list</code>&#8216;.</p>
<h2>AUTHOR</h2>
<p> Written by Jan Pokorný &lt;jpokorny+pkg-clufter [at] redhat.com&gt; and plugin authors.</p>
<h2>REPORTING BUGS</h2>
<p> Report bugs to &lt;<a rel="nofollow" href="https://bugzilla.redhat.com/enter_bug.cgi?product=Red%20Hat%20Enterprise%20Linux%207">https://bugzilla.redhat.com/enter_bug.cgi?product=Red%20Hat%20Enterprise%20Linux%207</a>&amp;component=clufter&gt;</p>
<h2>COPYRIGHT</h2>
<p> Copyright &#169; 2016 Red Hat, Inc. Licensed under GPLv2+.</p>
<h2>SEE ALSO</h2>
<p> <i>cluster.conf</i>(5), <i>ccs</i>(7), <i><a href="/docs/linux/man/1-clufter/">clufter</a></i>(1), </p>
<p> <i><a href="/docs/linux/man/1-clufter-ccs-artefacts/">clufter-ccs-artefacts</a></i>(1), <i><a href="/docs/linux/man/1-clufter-ccs-obfuscate/">clufter-ccs-obfuscate</a></i>(1), <i><a href="/docs/linux/man/1-clufter-ccs-revitalize/">clufter-ccs-revitalize</a></i>(1), and perhaps more </p>
