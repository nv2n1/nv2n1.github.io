---
title: "pcp-htop(5)"
name: "pcp-htop"
section: "5"
letter: "p"
url: "/docs/linux/man/5-pcp-htop/"
description: "pcp-htop – pcp-htop configuration file"
---

<p><b>pcp-htop</b> - pcp-htop configuration file</p> <h2>DESCRIPTION</h2>
<p><b>pcp-htop</b> is a customizable performance metrics reporting tool. It has a dynamic architecture, where a set of configuration files provide additional, optional meters and columns to extend the fixed set of display options provided by regular <b>htop</b>.</p>
<p>These configuration files can be provided from both system-wide locations (first <i>/etc/pcp/htop</i> then <i>/usr/share/pcp/htop</i>) and below the user's home directory (usually <i>~/.config/htop</i>). Within these locations the <i>meters</i> and <i>columns</i> are scanned for dynamic Meter and Column specifications.</p>
<p>Meters are displayed in the top part of the <b>pcp-htop</b> window, and columns are displayed in the lower part. Meters tend to display system-wide metrics, and Columns display metrics about individual processes.</p>
<p>The formats are similar but have slightly different requirements. Both formats follow the common ini-style. Blank lines are ignored. Lines starting with the &quot;#&quot; character are treated as comments.</p> <h2>METERS</h2>
<p>The following is an example configuration for a new Redis meter:</p>

<pre>[redisclient]
caption = Redis clients
type = bar
blocked.metric = redis.blocked_clients
blocked.color = blue
blocked.label = blk
clients.metric = redis.connected_clients
clients.color = green
clients.label = conn
</pre>
<p>A configuration file can contain multiple meter definitions. Each definition begins with a identifying name enclosed by square brackets - <i>redisclient</i> in this example. The name is used internally within <b>pcp-htop</b> and must be unique, must begin with an alphabetic character, and may subsequently only contain alphanumeric characters or the underscore character. No whitespace or other characters are allowed.</p>
<p>There are several parameters that define the way the meter will be displayed to the user.</p>
<dl> 
<dt><b>caption</b></dt> 
<dd>This value is displayed on the Setup screen once the meter has been selected. A truncated version of the <i>caption</i> will also be displayed (followed by a colon) on the primary display while the meter is updating.</dd> 
<dt><b>description</b></dt> 
<dd>This can be used to provide more detail during the meter selection process on the Setup screen, and if present it is displayed in the &quot;Available Meters&quot; column. If not present, the <b>caption</b> will be used for this. If neither is present, the internal (mandatory) <b>name</b> will be used.</dd> 
<dt><b>type</b></dt> 
<dd>This setting allows a preferred default meter type to be specified. The associated value must be one of <i>bar</i>, <i>text</i>, <i>graph</i>, or <i>led</i>. If no value is provided for a dynamic meter, the default value of <i>text</i> will be used.</dd> 
<dt><b>maximum</b></dt> 
<dd>A numeric value can also be set to size the meter, such that values (e.g. for a <i>bar</i> type meter display) will be scaled within range zero to <i>maximum</i>.</dd>
</dl>
<p>The remaining definition syntax describes the individual metric(s) which will be used to animate the meter. One or more metrics must be specified for each meter and there are several properties associated with each. Once again, these metrics must be named (the same rules described above for meters apply here) and the following properties can be configured:</p>
<dl> 
<dt><b>name.metric</b></dt> 
<dd>This is the only mandatory field and associates a PCP metric with the meter. Values sampled for each metric at runtime provide the animation visible in the <b>pcp-htop</b> display. The metric specification can be either a PCP metric name as listed by <b><a href="/docs/linux/man/1-pminfo/">pminfo</a></b>(1) or a &quot;derived&quot; metric expression. The format for derived metric expressions is described on the <b><a href="/docs/linux/man/3-pmregisterderived/">pmRegisterDerived</a></b>(3) manual page.</dd> 
<dt><b>name.color</b></dt> 
<dd>Setting color to be used when rendering metric values. Possible values are <i>red</i>, <i>green</i>, <i>blue</i>, <i>cyan</i>, <i>magenta</i>, <i>yellow</i>, <i>gray</i>, <i>darkgray</i> or <i>white</i>.</dd> 
<dt><b>name.label</b></dt> 
<dd>An optional, short label to display before the metric value. The &quot;:&quot; character will be appended to the <i>label</i> before the metric value part of the display.</dd> 
<dt><b>name.suffix</b></dt> 
<dd>An optional, short suffix to display after the metric value. Commonly used to indicate values as a percentage using a &quot;%&quot; <i>suffix</i> value and to provide the base unit of measurement. Note that since PCP maintains units for metrics, for those metrics that have dimension in &quot;space&quot; (bytes, kilobytes, megabytes, etc), a suffix will be automatically appended.</dd>
</dl> <h2>COLUMNS</h2>
<p>The following is an example configuration for a new column showing open file descriptors for each process:</p>

<pre>[openfds]
heading = FDS
caption = FDCOUNT
description = Open file descriptors
metric = proc.fd.count
width = 3
</pre>
<p>A configuration file can contain multiple column definitions. Each definition begins with a identifying name enclosed by square brackets - <i>openfds</i> in this example, and the same rules apply as described above for meter names.</p>
<p>Each column must specify a metric. Optional parameters can also be set.</p>
<dl> 
<dt><b>metric</b></dt> 
<dd>As with meters, the metric value must be either a PCP metric name as listed by <b><a href="/docs/linux/man/1-pminfo/">pminfo</a></b>(1) or a derived metric. The metric must have an instance domain (set of values) and that instance domain must map to the set of processes with the instance identifier being PIDs (process identifiers). Typically this will be metrics from the <i>proc</i> or <i>hotproc</i> namespace (<b><a href="/docs/linux/man/1-pmdaproc/">pmdaproc</a></b>(1)), but metrics from other domains (<b><a href="/docs/linux/man/1-pmdabpf/">pmdabpf</a></b>(1), etc) that have per-process values are equally applicable.</dd> 
<dt><b>width</b></dt> 
<dd>Column width to use when displaying values for the metric. A negative value can be used to specify left alignment. An upper column limit of 28 characters is enforced. The default column width is 5 characters.</dd> 
<dt><b>heading</b></dt> 
<dd>The short title that will be displayed at the head of the column - usually a short, cryptic, all uppercase string.</dd> 
<dt><b>caption</b></dt> 
<dd>A short identifying word presented to users on the Setup screen under both the Available and Active Columns lists.</dd> 
<dt><b>description</b></dt> 
<dd>Text that assists users to understand the meaning of this column when it is being presented via the Setup screen in the Available Columns list.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>pcp-htop</b>(1), <b><a href="/docs/linux/man/1-pminfo/">pminfo</a></b>(1), <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1), <b><a href="/docs/linux/man/1-pmdaproc/">pmdaproc</a></b>(1), <b><a href="/docs/linux/man/1-pmdabpf/">pmdabpf</a></b>(1) and <b><a href="/docs/linux/man/3-pmregisterderived/">pmRegisterDerived</a></b>(3).</p> <h2>AUTHORS</h2>
<p><b>htop</b> was originally developed by Hisham Muhammad. Nowadays it is maintained by the community at &lt;htop@groups.io&gt;.</p>
<p><b>pcp-htop</b> is maintained as a collaboration between the &lt;htop@groups.io&gt; and &lt;pcp@groups.io&gt; communities, and forms part of the Performance Co-Pilot suite of tools.</p>
