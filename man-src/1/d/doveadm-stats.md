---
title: "doveadm-stats(1)"
name: "doveadm-stats"
section: "1"
letter: "d"
url: "/docs/linux/man/1-doveadm-stats/"
description: "doveadm-stats – Inspect or reset stats"
---

<p><b>doveadm-stats</b> - Inspect or reset stats</p> <h2>SYNOPSIS</h2>
<p>doveadm [GLOBAL OPTIONS] stats add [ --description &lt;string&gt; ] [ --exporter &lt;name&gt; ] [ --exporter-include &lt;fields&gt; ] [ --fields &lt;fields&gt; ] [--group_by &lt;fields&gt; ] name &lt;filter&gt;</p><p>doveadm [GLOBAL OPTIONS] stats dump [ -s &lt;stats socket path&gt; ] [ -r ] [ -f &lt;fields&gt; ]</p><p>doveadm [GLOBAL OPTIONS] stats top [-s &lt;stats socket path&gt;] [-b] [sort &lt;field&gt;]</p><p>doveadm [GLOBAL OPTIONS] stats remove [ &lt;name&gt; ]</p><p>doveadm [GLOBAL OPTIONS] stats reopen</p><h2>DESCRIPTION</h2>
<p>Commands to inspect and edit Dovecot stats/metrics generation.</p> <h2>GLOBAL OPTIONS</h2>
<p>Global <a href="/docs/linux/man/1-doveadm/">doveadm</a>(1) <i>options</i>:</p>
<p><b>-D</b></p> <p>Enables <i>verbosity</i> and debug messages.</p> 

<p><b>-O</b></p> <p>Do not read any config file, just use defaults. The <b>dovecot_storage_version</b> setting defaults to the latest version, but can be overridden with <b>-o</b>.</p> 

<p><b>-k</b></p> <p>Preserve entire environment for doveadm, not just <b>import_environment</b> setting.</p> 

<p><b>-v</b></p> <p>Enables verbosity, including progress counter.</p> 

<p><b>-i</b> <i>instance-name</i></p> <p>If using multiple Dovecot instances, choose the config file based on this instance name.</p>
<p>See <b>instance_name</b> setting for more information.</p> 

<p><b>-c</b> <i>config-file</i></p> <p>Read configuration from the given <i>config-file</i>. By default it first reads config socket, and then falls back to <i>/etc/dovecot/dovecot.conf</i>. You can also point this to config socket of some instance running compatible version.</p> 

<p><b>-o</b> <i>setting</i><b>=</b><i>value</i></p> <p>Overrides the configuration <i>setting</i> from <i>/etc/dovecot/dovecot.conf</i> and from the userdb with the given <i>value</i>. In order to override multiple settings, the <b>-o</b> option may be specified multiple times.</p> 
 <h2>COMMANDS</h2> <h3>stats add</h3>
<p><b>doveadm</b> [<i>GLOBAL OPTIONS</i>] <b>stats add</b> [ <b>--description</b> <i>&lt;string&gt;</i> ] [ <b>--exporter</b> <i>&lt;name&gt;</i> ] [ <b>--exporter-include</b> <i>&lt;fields&gt;</i> ] [ <b>--fields</b> <i>&lt;fields&gt;</i> ] [<b>--group_by</b> <i>&lt;fields&gt;</i> ] <i>name</i> <i>&lt;filter&gt;</i></p>
<p><b>doveadm stats add</b> is used to add metrics to statistics.</p> <h3>OPTIONS</h3>
<p><b>--description</b> <i>&lt;string&gt;</i></p> <p>Human-readable description of the metric. This is included in the HELP text sent to OpenMetrics.</p> 

<p><b>--exporter</b> <i>&lt;name&gt;</i></p> <p>Export events matching the filter with this event exporter. If empty, the events are used only for statistics, and no exporting is done.</p> 

<p><b>--exporter-include</b> <i>&lt;fields&gt;</i></p> <p>Specifies which parts of the event are exported to the serialized event. The fields are space-separated.</p> 

<p><b>--fields</b> <i>&lt;fields&gt;</i></p> <p>A list of fields included in the metric. All events have a default <b>duration</b> field that does not need to be listed explicitly.</p> 

<p><b>--group-by</b> <i>&lt;fields&gt;</i></p> <p>Creates a new group_by for dynamically generating sub-metrics based on the specified field's values.</p> 
 <h3>ARGUMENTS</h3>
<p><i>name</i></p> <p>Metric name.</p> 

<p><i>filter</i></p> <p>Filter options:</p> <dl> 
<dt>•</dt> 
<dd><b>user=&lt;wildcard&gt;</b></dd>
</dl> 
<p>: Match user.</p> <dl> 
<dt>•</dt> 
<dd><b>domain=&lt;wildcard&gt;</b></dd>
</dl> 
<p>: Match DNS domain name.</p> <dl> 
<dt>•</dt> 
<dd><b>session=&lt;str&gt;</b></dd>
</dl> 
<p>: Match session identifier.</p> <dl> 
<dt>•</dt> 
<dd><b>ip=&lt;ip&gt;[/&lt;mask&gt;]</b></dd>
</dl> 
<p>: Match local or remote IP.</p> <dl> 
<dt>•</dt> 
<dd><b>since=&lt;timestamp&gt;</b></dd>
</dl> 
<p>: Match session start time.</p> <dl> 
<dt>•</dt> 
<dd><b>connected</b></dd>
</dl> 
<p>: Show only connected sessions.</p>

 <h3>stats dump</h3>
<p><b>doveadm</b> [<i>GLOBAL OPTIONS</i>] <b>stats dump</b> [ <b>-s</b> <i>&lt;stats socket path&gt;</i> ] [ <b>-r</b> ] [ <b>-f</b> <i>&lt;fields&gt;</i> ]</p>
<p><b>doveadm stats dump</b> is used to output statistics.</p> <h3>OPTIONS</h3>
<p><b>-f</b></p> <p>TODO</p> 

<p><b>-r</b></p> <p>Resets statistics after dumping.</p> 

<p><b>-s</b> <i>socketpath</i></p> <p>Stats socket path.</p> 
 <h3>stats remove</h3>
<p><b>doveadm</b> [<i>GLOBAL OPTIONS</i>] <b>stats remove</b> [ <i>&lt;name&gt;</i> ]</p>
<p><b>doveadm stats remove</b> is used to remove metrics from statistics.</p> <h3>ARGUMENTS</h3>
<p><i>name</i></p> <p>The metric name to remove.</p> 
 <h3>stats reopen</h3>
<p><b>doveadm</b> [<i>GLOBAL OPTIONS</i>] <b>stats reopen</b></p>
<p><b>doveadm stats reopen</b> is used to reopen any file exporter files.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs, including <i>doveconf -n</i> output, to the Dovecot Mailing List <i>⟨dovecot@dovecot.org⟩</i>. Information about reporting bugs is available at: <i>⟨https://dovecot.org/bugreport.html⟩</i></p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-doveadm/">doveadm</a>(1)</p>
