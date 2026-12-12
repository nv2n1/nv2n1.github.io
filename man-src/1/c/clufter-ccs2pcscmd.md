---

title: "clufter-ccs2pcscmd(1)"
name: "clufter-ccs2pcscmd"
section: "1"
letter: "c"
url: "/docs/linux/man/1-clufter-ccs2pcscmd/"
description: "clufter – ccs2pcscmd"
---

<p> clufter &#8211; ccs2pcscmd</p>
<h2>SYNOPSIS</h2>
<p> <code>clufter</code> [<i>&lt;global option&gt; </i>&#8230;] <i>ccs2pcscmd </i>[<i>&lt;cmd option </i>&#8230;<i>&gt;</i>]<br/>
 <code>clufter</code> [<i>&lt;global option&gt; </i>&#8230;] <i>ccs2pcscmd-needle </i>[<i>&lt;cmd option </i>&#8230;<i>&gt;</i>]</p>
<h2>DESCRIPTION</h2>
<p> (CMAN,rgmanager) cluster cfg. -&gt; equivalent in pcs commands</p>
<h2>OPTIONS</h2>
<dl>
<dt><code>-h</code>, <code>--help</code></dt>
<dd> show help message and exit</dd>
<dt><code>-H</code>, <code>--help-full</code></dt>
<dd> full help message and exit</dd>
<dd> Command options:</dd>
<dt><code>-i</code> INPUT, <code>--input</code>=<i>INPUT</i></dt>
<dd> input (CMAN,rgmanager) cluster configuration file [/etc/cluster/cluster.conf]</dd>
<dt><code>-o</code> OUTPUT, <code>--output</code>=<i>OUTPUT</i></dt>
<dd> pcs commands to reinstate the cluster per the inputs [-]</dd>
<dt><code>-f</code>, <code>--force</code></dt>
<dd> may the force be with emitted pcs commands [disabled]</dd>
<dt><code>-n</code>, <code>--noauth</code></dt>
<dd> skip authentication step (OK if already set up) [disabled]</dd>
<dt><code>-s</code>, <code>--silent</code></dt>
<dd> do not track the progress along the steps execution (echoes) [disabled]</dd>
<dt><code>-t</code> TMP_CIB, <code>--tmp-cib</code>=<i>TMP_CIB</i></dt>
<dd> file to accumulate the changes (empty ~ direct push, avoid!) [tmp-cib.xml]</dd>
<dt><code>-r</code>, <code>--dry-run</code></dt>
<dd> omit intrusive commands (TMP_CIB reset if empty) [disabled]</dd>
<dt><code>-e</code>, <code>--enable</code></dt>
<dd> enable cluster infrastructure services (autostart on reboot) [disabled]</dd>
<dt><code>-w</code> START_WAIT, <code>--start-wait</code>=<i>START_WAIT</i></dt>
<dd> fixed seconds to give cluster to come up initially [60]</dd>
<dt><code>-g</code>, <code>--noguidance</code></dt>
<dd> omit extraneous guiding [disabled]</dd>
<dt><code>-x</code> TEXT_WIDTH, <code>--text-width</code>=<i>TEXT_WIDTH</i></dt>
<dd> for commands rewrapping (0/-1/neg. ~ auto/disable/hi-limit) [0]</dd>
<dt><code>--nocheck</code></dt>
<dd> do not validate any step (even if self-checks present) [disabled]</dd>
<dt><code>--batch</code></dt>
<dd> do not interact (validation failure recovery, etc.) [disabled]</dd>
<dt><code>--editor</code>=<i>EDITOR</i></dt>
<dd> customize editor to run (unused in batch mode) [/usr/bin/nano]</dd>
<dt><code>--raw</code></dt>
<dd> do not care about pretty-printed output [disabled]</dd>
<dt><code>--noop</code>=<i>NOOP</i></dt>
<dd> (Advanced) debug only: NOOPize filter (2+: repeat) [none out of cmd-annotate, cmd-wrap, ccs2ccsflat, ccs-propagate-cman, ccs2needlexml, needlexml2pcscmd, needleqdevicexml2pcscmd, ccs-revitalize, ccsflat2cibprelude, cibprelude2cibcompact, cibcompact2cib, cib2cibfinal, cib-revitalize, cib-meld-templates, cib2pcscmd]</dd>
<dt><code>--dump</code>=<i>DUMP</i></dt>
<dd> (Advanced) debug only: dump (intermediate) output of the filter (2+: repeat) [none out of cmd-annotate, cmd-wrap, ccs2ccsflat, ccs-propagate-cman, ccs2needlexml, needlexml2pcscmd, needleqdevicexml2pcscmd, ccs-revitalize, ccsflat2cibprelude, cibprelude2cibcompact, cibcompact2cib, cib2cibfinal, cib-revitalize, cib-meld-templates, cib2pcscmd, ANY]</dd>
<dt><code>--profile</code></dt>
<dd> (Advanced) enable XSLT profiling (auxiliary files produced) [disabled]</dd>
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
<p> <i><a href="/docs/linux/man/8-pcs/">pcs</a></i>(8), <i>/usr/share/doc/clufter-0.59.5/rgmanager-pacemaker</i>, <i>cluster.conf</i>(5), <i>ccs</i>(7), <i><a href="/docs/linux/man/1-clufter/">clufter</a></i>(1), </p>
<p> <i><a href="/docs/linux/man/1-clufter-ccs2pcscmd-flatiron/">clufter-ccs2pcscmd-flatiron</a></i>(1), <i><a href="/docs/linux/man/1-clufter-ccs2pcscmd-needle/">clufter-ccs2pcscmd-needle</a></i>(1), and perhaps more </p>
