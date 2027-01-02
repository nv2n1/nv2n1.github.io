---
title: "dsc-datatool-output-prometheus(7)"
name: "dsc-datatool-output-prometheus"
section: "7"
letter: "d"
url: "/docs/linux/man/7-dsc-datatool-output-prometheus/"
description: "Prometheus – Prometheus output."
---

<p>Prometheus – Prometheus output.</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>dsc-datatool</code></td> <td><b>--output</b> <i>&quot;;Prometheus;&lt;options...&gt;&quot;</i></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>This output generates Prometheus importable output to stdout or to a specified file.</p> <h3>Prometheus' node_exporter</h3>
<p>This output can be used together with Prometheus' <i>node_exporter</i>'s Textfile Collector to automate statistics gathering but some specific setup and requirements must be meet.</p>
<p>You must hide the timestamp with option <b>timestamp=hide</b> because timestamps are not supported by the Textfile Collector.</p>
<p>You must make sure only one XML file from a server+node combination is processed at a time. Because otherwise you will get multiple data point for the same metric and this will generate errors from the Textfile Collector, since it does not support timestamps and cannot separate the measurements.</p>
<p>You must make sure that only one file (per server+node combo) is generated for the Textfile Collector to read, and it should be the same between runs. See Textfile Collectors documentation how to setup that atomically.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>timestamp</b>=[hide|start|stop]</dt> 
<dd>Choose which timestamp from the dataset to use in the Prometheus output to specify when the metrics took place. <p>Default to <i>start</i> timestamp.</p> </dd> 
<dt><b>file</b>=&lt;filename&gt;</dt> 
<dd>Specify a file to output to instead of stdout.</dd> 
<dt><b>append</b></dt> 
<dd>If given, the output will be appended to the file specified rather then overwritten.</dd> 
<dt><b>prefix</b>=&lt;string&gt;</dt> 
<dd>Use the given string as prefix on all metric names.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>dsc-datatool</b>(1)</p>
<p><i>https://prometheus.io/docs/guides/node-exporter/</i></p>
<p><i>https://github.com/prometheus/node_exporter#textfile-collector</i></p> <h2>AUTHORS</h2>
<p>Jerry Lundström, DNS-OARC</p>
<p>Maintained by DNS-OARC</p>

<p><i>https://www.dns-oarc.net/tools/dsc</i></p> <h2>BUGS</h2>
<p>For issues and feature requests please use:</p>

<p><i>https://github.com/DNS-OARC/dsc-datatool/issues</i></p>
<p>For question and help please use:</p>

<p><i>https://lists.dns-oarc.net/mailman/listinfo/dsc</i></p>
