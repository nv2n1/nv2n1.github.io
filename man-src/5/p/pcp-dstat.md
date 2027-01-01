---
title: "pcp-dstat(5)"
name: "pcp-dstat"
section: "5"
letter: "p"
url: "/docs/linux/man/5-pcp-dstat/"
description: "pcp-dstat – pcp-dstat configuration file"
---

<p><b>pcp-dstat</b> - pcp-dstat configuration file</p> <h2>DESCRIPTION</h2>
<p><b>pcp-dstat</b> is a customizable performance metrics reporting tool. It has a ``plugin'' architecture, where a set of pre-defined plugins offer small sets of columnar metric reports, and <b>pcp-dstat</b> command line options select which of these plugins are used in the generated report.</p>
<p>Each plugin is defined in a section of a configuration file. A typical installation will provide many configuration files, and often multiple sections (plugins) within each file.</p>
<p>Configuration files are read from both a system directory and the users home directory (<i>$PCP_SYSCONF_DIR/dstat</i> and <i>$HOME/.pcp/dstat</i>).</p> <h2>FILE FORMAT</h2>
<p>The configuration files have an ini-style syntax consisting of sections (plugins) and options within sections. A section begins with the name of the plugin in square brackets and continues until the next section begins. An example section with two options follows:</p>
 <pre>[<i>plugin</i>]
<i>option</i> = <i>value</i>
<i>metric.option</i> = <i>value2</i></pre> <p>A line comment starts with a hash sign (``#'') or a semicolon (``;''). Inline comments are not supported.</p>
<p>There are some options which apply to the plugin as a whole, and anything else is considered to be a column definition. Column definitions map directly to individual PCP metrics.</p> <h3>The [plugin] options</h3>
<p>label (string)</p>
<p>The overall title to be used for this plugin. In the special case of metrics with instances being reported as a group (see <b>grouptype</b> below) this string may contain the <i>%I</i> pattern, which will be substituted with the name of the instance - refer to the cpu, disk, net and int(errupts) plugins for examples of this special syntax. Undefined by default, set automatically to the section (plugin) name.</p>
<p>width (integer)</p>
<p>The column width used for metrics in this plugin. The default is 5.</p>
<p>precision (integer)</p>
<p>The maximum <b>precision</b> to be used when reporting columns in floating point for this plugin. Undefined by default, set automatically based on <b>width</b>.</p>
<p>printtype (character)</p>
<p>Indicates the reporting style for metric values in this plugin. Possible settings are d(ecimal), f(loat), p(ercent), s(tring), b(its), t(ime). By default a setting will be used based on the metric type and semantic - refer to <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3) for further details of PCP metric metadata.</p>
<p>colorstep (integer)</p>
<p>Indicates a ``step'' at which the next color will be transitioned to, when reporting metric values. As metric values change on each sample, the <b>colorstep</b> is used to determine the increments beyond which a new color is to be selected. Defaults to 1000.</p>
<p>grouptype (integer)</p>
<p>For plugins with metrics sharing the same instance domain, it is possible to request more complex grouping behaviour. The default behaviour is to not use instance grouping, and to report each instance of the metric in a separate column (the <i>load</i> plugin is an example of this, using the <i>kernel.all.load</i> metric).</p><p>The grouping can be set at three distinct levels - 1, 2, 3 or 4. Level 1 displays instances of metrics only (no totals) - this is the equivalent of using the <b>--cpu</b> plugin on the <b>pcp-dstat</b> command line with specific processors' utilization displayed, e.g. displaying CPU numbers 4, 5 and 12 (<b>-C</b> <i>4,5,12</i>). Level 2 displays the total column - the sum of all instances for the specified metric(s) in this plugin. Level 3 is a combination of both modes, for example using the <b>pcp-dstat</b> <b>--cpu</b> plugin with options <b>-C</b> <i>4,5,12,total</i>. Level 4 is a top-like mode, where a special &quot;top&quot; expression is used to rank all instances - the top-most (largest) value will be displayed.</p> <p>instances (comma-separated-value string)</p>
<p>Defines the instances to be reported for the metric. The default is to report all instances for set-values metrics.</p>
<p>cullinsts (regex pattern)</p>
<p>An optional regular expression that can be used to cull metric instances from the aggregation ('total') in generated reports. For example it is common to exclude loopback devices from the network interface reports, this is achieved using this option. Default is to report on all instances (no culling).</p>
<p>filtertype (string)</p>
<p>Used for plugin metrics that allow command-line instance filtering options. The value of the filtertype entry should be appropriate for the instance select option being used as listed in the table below.</p>
<table> <tr> <td>filtertype</td> <td>instance select option</td> </tr> <tr> </tr> <tr> <td>cpu</td> <td>-C</td> </tr> <tr> <td>disk</td> <td>-D</td> </tr> <tr> <td>dm</td> <td>-L</td> </tr> <tr> <td>md</td> <td>-M</td> </tr> <tr> <td>part</td> <td>-P</td> </tr> <tr> <td>int</td> <td>-I</td> </tr> <tr> <td>net</td> <td>-N</td> </tr> <tr> <td>net-packets</td> <td>-N</td> </tr> <tr> <td>swap</td> <td>-S</td> </tr>
</table> <h3>The [plugin] metrics</h3>
<p>Each plugin must have at least one metric associated with it. Any key that is not one of the above global plugin options is considered to be a metric specification or a metric option. These keys define the metrics and their report formatting.</p>
<p>First and foremost, each column is typically represented by an individual metric (if the metric is set-valued - i.e. it has instances - this will result in multiple columns). This is specified by a new key (column) being set to a metric specification. The column (key) name is an arbitrary word using alphabetic characters. The metric specification is any PCP metric name or derived metric specification, allowing basic arithmetic calculations to be used to form this individual column. The derived metric syntax is described on the <b><a href="/docs/linux/man/3-pmregisterderived/">pmRegisterDerived</a></b>(3) manual page.</p>
<p>Some examples of both forms of metric specification are given below in the ``EXAMPLES'' section. Once a column has been associated with a metric, other options specific to that column can be set using a dot-separated syntax.</p>
<p><b>Metric options</b></p>
<p>metric.label</p>
<p>The subtitle to be used for the reported values of this metric. The default label is the column name from the configuration file.</p><p>When set-valued PCP metrics (i.e. with instances) are being used, it is often convenient to specify either the instance number or instance name in the heading. This is achieved using format specifiers - ``%d'' or ``%i'' for instance numbers (e.g. replaced by ``6'' for the sixth processor), and ``%s'' or ``%I'' for instance names (e.g. replaced by ``eth0'' for the ethernet interface). Available instance names for any metric can be discovered via the <b><a href="/docs/linux/man/1-pminfo/">pminfo</a></b>(1) or <b><a href="/docs/linux/man/1-pmprobe/">pmprobe</a></b>(1) commands.</p> <p>metric.width</p>
<p>The column width to be used when reporting values for this metric.</p>
<p>metric.unit (string)</p>
<p>Defines the unit/scale conversion for the metric. Needs to be dimension-compatible and is used with non-string metrics. For allowed values, see <b><a href="/docs/linux/man/1-pmrep/">pmrep</a></b>(1).</p>
<p>metric.type (string)</p>
<p>If set to <b>raw</b> rate conversion for the metric will be disabled.</p>
<p>metric.precision (integer)</p>
<p>Defines precision for floating point values.</p>
<p>metric.limit (string)</p>
<p>Defines value limit filter for numeric metric values.</p> <h2>EXAMPLES</h2>
<p>The following example defines a virtual filesystem plugin, with two columns, defined using three PCP metrics - <b>vfs.files.count</b>, <b>vfs.inodes.count</b> and <b>vfs.inodes.free</b>. The inodes metrics are combined using the derived metric notation.</p>
 <pre>[vfs]
width = 6
label = filesystem
files = vfs.files.count
inode = vfs.inodes.count - vfs.inodes.free
inode.label = inodes</pre> 
<p>The system default <b>pcp-dstat</b> plugin files contain many more examples.</p> <h2>FILES</h2>
<dl> 
<dt><i>$HOME/.pcp/dstat/</i></dt> 
<dd>private per-user configuration files</dd> 
<dt><i>$PCP_SYSCONF_DIR/dstat/</i></dt> 
<dd>system-wide configuration files</dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <b>/etc/pcp.conf</b> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p>
<p>For environment variables affecting PCP tools, see <b>pmGetOptions</b>(3).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-pcp-dstat/">pcp-dstat</a></b>(1), <b><a href="/docs/linux/man/1-pminfo/">pminfo</a></b>(1), <b><a href="/docs/linux/man/1-pmprobe/">pmprobe</a></b>(1), <b><a href="/docs/linux/man/1-pmrep/">pmrep</a></b>(1), <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b>pmGetOptions</b>(3), <b><a href="/docs/linux/man/3-pmregisterderived/">pmRegisterDerived</a></b>(3) and <b><a href="/docs/linux/man/5-pmrep-conf/">pmrep.conf</a></b>(5).</p>
