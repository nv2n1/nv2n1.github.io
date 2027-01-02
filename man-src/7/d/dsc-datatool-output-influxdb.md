---
title: "dsc-datatool-output-influxdb(7)"
name: "dsc-datatool-output-influxdb"
section: "7"
letter: "d"
url: "/docs/linux/man/7-dsc-datatool-output-influxdb/"
description: "InfluxDB – InfluxDB output."
---

<p>InfluxDB – InfluxDB output.</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>dsc-datatool</code></td> <td><b>--output</b> <i>&quot;;InfluxDB;&lt;options...&gt;&quot;</i></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>This output generates InfluxDB importable output to stdout or to a specified file.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>timestamp</b>=[start|stop]</dt> 
<dd>Choose which timestamp from the dataset to use in the InfluxDB output to specify when the metrics took place. <p>Default to <i>start</i> timestamp.</p> </dd> 
<dt><b>file</b>=&lt;filename&gt;</dt> 
<dd>Specify a file to output to instead of stdout.</dd> 
<dt><b>append</b></dt> 
<dd>If given, the output will be appended to the file specified rather then overwritten.</dd> 
<dt><b>dml</b></dt> 
<dd>Add a <i># DML</i> header to the output.</dd> 
<dt><b>database</b>=name</dt> 
<dd>If <i>dml</i> is used, this can be used to specify which database the output should be imported into.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>dsc-datatool</b>(1), <b>influx</b>(1)</p> <h2>AUTHORS</h2>
<p>Jerry Lundström, DNS-OARC</p>
<p>Maintained by DNS-OARC</p>

<p><i>https://www.dns-oarc.net/tools/dsc</i></p> <h2>BUGS</h2>
<p>For issues and feature requests please use:</p>

<p><i>https://github.com/DNS-OARC/dsc-datatool/issues</i></p>
<p>For question and help please use:</p>

<p><i>https://lists.dns-oarc.net/mailman/listinfo/dsc</i></p>
