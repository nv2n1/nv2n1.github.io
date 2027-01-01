---
title: "condor_top(1)"
name: "condor_top"
section: "1"
letter: "c"
url: "/docs/linux/man/1-condor_top/"
description: "condor_top – HTCondor Manual"
---

<p>condor_top – HTCondor Manual</p>
<p>Display status and runtime statistics of a HTCondor daemon</p>

 <h2>SYNOPSIS</h2>
<p>condor_top [-h ]</p><p>condor_top [-l ] [-H ] [-p centralmanagerhostname[:portname]] [-n name] [-d delay] [-c columnset] [-s sortcolumn] [--attrs=&lt;attr1,attr2,...&gt;] [daemon options ]</p><p>condor_top [-c columnset] [-s sortcolumn] [--attrs=&lt;attr1,attr2,...&gt;] [classad-filename classad-filename ]</p><h2>DESCRIPTION</h2>
<p><i>condor_top</i> displays the status (e.g. memory usage and duty cycle) of a HTCondor daemon and calculates and displays runtime statistics for the daemon's subprocesses.</p>
<p>When no arguments are specified, <i>condor_top</i> displays the status for the primary daemon based on the role of the current machine by scanning the DAEMON_LIST &lt;href=&quot;../admin-manual/configuration/master.html#DAEMON_LIST&quot;&gt; configuration setting. If multiple daemons are listed, <i>condor_top</i> will monitor one of (in decreasing priority): <i>condor_schedd</i>, <i>condor_startd</i>, <i>condor_collector</i>, <i>condor_negotiator</i>, <i>condor_master</i>.</p>
<p>If the <i>condor_collector</i> returns multiple ClassAds for the chosen daemon type, <i>condor_top</i> will display stats from the first ClassAd returned. Results can be constrained by passing the <b>NAME</b> of a specific daemon with <b>-n</b>.</p>
<p>The default <i>delay</i> is STATISTICS_WINDOW_QUANTUM &lt;href=&quot;../admin-manual/configuration/global.html#STATISTICS_WINDOW_QUANTUM&quot;&gt;, which is 4 minutes (240 seconds) in a default HTCondor configuration. Setting the delay smaller can be helpful for finding spikes of activity, but setting the delay too small will lead to poor measurements of the duty cycle and of the runtime statistics.</p>
<p><i>condor_top</i> can run in a top-like &quot;live&quot; mode by passing <b>-l</b>. The live mode is similar to the *nix top command, with stats updating every <i>delay</i> seconds. Redirecting stdout will disable live mode even if <b>-l</b> is set. To exit <i>condor_top</i> while in live mode, issue Ctrl-C.</p>
<p><i>condor_top</i> can be passed two files containing ClassAds from the same HTCondor daemon, in which case the <i>condor_collector</i> will not be queried but rather the statistics will be computed and displayed immediately from the two ClassAds. Only -c, -s, and -attrs options are considered when passing ClassAds via files.</p>
<p>When monitoring a <i>condor_schedd</i>, passing <b>-H</b> (or <b>-history</b>) reads the two most recent daemon ClassAds from the <b>$(SPOOL)/schedd_daemon_history</b> file instead of querying the schedd twice. This mode disables live output, cannot be combined with file input, and ignores the <b>-p</b> option because the data are sourced locally.</p>
<p>The following subprocess stat columns may be displayed (*default). Each column is printed with a three-row header followed by a horizontal rule separating the header from the data. The first header row names the time scope (<b>Recent</b> = between the two ClassAds, <b>Lifetime</b>/<b>Total</b> = since daemon start), the second names the metric, and the third gives the units (<b>s</b> = seconds, <b>#</b> = count, <b>/s</b> = count per second, <b>%</b> = percentage). The displayed header is shown in quotes below; the identifier following it is the name to pass to the <b>-s</b> option to sort by that column.</p> <dl> 
<dt><b>&quot;Name&quot; (<b>Item</b>)</b></dt> 
<dd>*Name of the subprocess</dd> 
<dt><b>&quot;Recent Runtime&quot; (<b>InstRt</b>)</b></dt> 
<dd>*Total runtime between the two ClassAds</dd> 
<dt><b>&quot;Recent Avg&quot; (<b>InstAvg</b>)</b></dt> 
<dd>*Mean runtime per execution between the two ClassAds</dd> 
<dt><b>&quot;Total Runtime&quot; (<b>TotalRt</b>)</b></dt> 
<dd>Total runtime since daemon start</dd> 
<dt><b>&quot;Lifetime Avg&quot; (<b>TotAvg</b>)</b></dt> 
<dd>*Mean runtime per execution since daemon start</dd> 
<dt><b>&quot;Lifetime Max&quot; (<b>TotMax</b>)</b></dt> 
<dd>*Max runtime per execution since daemon start</dd> 
<dt><b>&quot;Lifetime Min&quot; (<b>TotMin</b>)</b></dt> 
<dd>Min runtime per execution since daemon start</dd> 
<dt><b>&quot;Pct of Avg&quot; (<b>RtPctAvg</b>)</b></dt> 
<dd>*Percent of mean runtime per execution. The ratio of InstAvg to TotAvg, expressed as a percentage</dd> 
<dt><b>&quot;Pct of Max&quot; (<b>RtPctMax</b>)</b></dt> 
<dd>Percent of max runtime per execution. The ratio of (InstAvg - TotMin) to (TotMax - TotMin), expressed as a percentage</dd> 
<dt><b>&quot;Std Devs&quot; (<b>RtSigmas</b>)</b></dt> 
<dd>Standard deviations from mean runtime. The ratio of (InstAvg - TotAvg) to the standard deviation in runtime per execution since daemon start</dd> 
<dt><b>&quot;Recent Count&quot; (<b>InstCt</b>)</b></dt> 
<dd>Executions between the two ClassAds</dd> 
<dt><b>&quot;Recent Rate&quot; (<b>InstRate</b>)</b></dt> 
<dd>*Executions per second between the two ClassAds</dd> 
<dt><b>&quot;Total Count&quot; (<b>TotalCt</b>)</b></dt> 
<dd>Total executions (counts) since daemon start</dd> 
<dt><b>&quot;Lifetime Rate&quot; (<b>AvgRate</b>)</b></dt> 
<dd>*Mean count rate. Executions per second since daemon start</dd> 
<dt><b>&quot;Pct of Rate&quot; (<b>CtPctAvg</b>)</b></dt> 
<dd>Percent of mean count rate. The ratio of InstRate to AvgRate, expressed as a percentage.</dd>
</dl>
<h2>OPTIONS</h2> <dl> 
<dt><b>-h</b></dt> 
<dd>Displays the list of options.</dd> 
<dt><b>-l</b></dt> 
<dd>Puts <i>condor_top</i> in to a live, continually updating mode.</dd> 
<dt><b>-H</b>, <b>-history</b>, <b>--history</b></dt> 
<dd>When monitoring a <i>condor_schedd</i>, read the two most recent daemon ClassAds from <b>$(SPOOL)/schedd_daemon_history</b> instead of querying the daemon twice. This mode disables live updates, ignores <b>-p</b>, and cannot be combined with file input.</dd> 
<dt><b>-p</b> <i>centralmanagerhostname[:portname]</i></dt> 
<dd>Query the daemon via the specified central manager. If omitted, the value of the configuration variable COLLECTOR_HOST &lt;href=&quot;../admin-manual/configuration/global.html#COLLECTOR_HOST&quot;&gt; is used.</dd> 
<dt><b>-n</b> <i>name</i></dt> 
<dd>Query the daemon named <i>name</i>. If omitted, the value used will depend on the type of daemon queried (see Daemon Options).</dd> 
<dt><b>-d</b> <i>delay</i></dt> 
<dd>Specifies the <i>delay</i> between ClassAd updates, in integer seconds. If omitted, the value of the configuration variable STATISTICS_WINDOW_QUANTUM &lt;href=&quot;../admin-manual/configuration/global.html#STATISTICS_WINDOW_QUANTUM&quot;&gt; is used.</dd> 
<dt><b>-c</b> <i>columnset</i></dt> 
<dd>Display <i>columnset</i> set of columns. Valid <i>columnset</i> s are: default, runtime, count, all.</dd> 
<dt><b>-s</b> <i>sortcolumn</i></dt> 
<dd>Sort table by <i>sortcolumn</i>. Defaults to InstRt.</dd> 
<dt><b>-attrs=&lt;attr1,attr2,...&gt;</b></dt> 
<dd> <pre>Comma-delimited list of additional ClassAd attributes to monitor.</pre>  <p><b>Daemon Options</b></p> </dd> 
<dt><b>-collector</b></dt> 
<dd>Monitor <i>condor_collector</i> ClassAds. If -n is not set, the constraint &quot;Machine == COLLECTOR_HOST &lt;href=&quot;../admin-manual/configuration/global.html#COLLECTOR_HOST&quot;&gt;&quot; will be used.</dd> 
<dt><b>-negotiator</b></dt> 
<dd>Monitor <i>condor_negotiator</i> ClassAds. If -n is not set, the constraint &quot;Machine == COLLECTOR_HOST &lt;href=&quot;../admin-manual/configuration/global.html#COLLECTOR_HOST&quot;&gt;&quot; will be used.</dd> 
<dt><b>-master</b></dt> 
<dd>Monitor <i>condor_master</i> ClassAds. If -n is not set, the constraint &quot;Machine == COLLECTOR_HOST &lt;href=&quot;../admin-manual/configuration/global.html#COLLECTOR_HOST&quot;&gt;&quot; will be used.</dd> 
<dt><b>-schedd</b></dt> 
<dd>Monitor <i>condor_schedd</i> ClassAds. If -n is not set, the constraint &quot;Machine == <b>FULL_HOSTNAME</b>&quot; will be tried, otherwise the first <i>condor_schedd</i> ClassAd returned from the <i>condor_collector</i> will be used.</dd> 
<dt><b>-startd</b></dt> 
<dd>Monitor <i>condor_startd</i> ClassAds. If -n is not set, the constraint &quot;Machine == <b>FULL_HOSTNAME</b>&quot; will be tried, otherwise the first <i>condor_startd</i> ClassAd returned from the <i>condor_collector</i> will be used.</dd>
</dl>
<h2>Author</h2>
<p>HTCondor Team</p> <h2>Copyright</h2>
<p>1990-2026, Center for High Throughput Computing, Computer Sciences Department, University of Wisconsin-Madison, Madison, WI, US. Licensed under the Apache License, Version 2.0.</p>
