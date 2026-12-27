---
title: "zpool_influxdb(8)"
name: "zpool_influxdb"
section: "8"
letter: "z"
url: "/docs/linux/man/8-zpool_influxdb/"
description: "zpool_influxdb – collect ZFS pool statistics in InfluxDB line protocol format"
---

<p><code>zpool_influxdb</code> – collect ZFS pool statistics in InfluxDB line protocol format</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>zpool_influxdb</code></td> <td>[<code>-e</code>|<code>--execd</code>] [<code>-n</code>|<code>--no-histogram</code>] [<code>-s</code>|<code>--sum-histogram-buckets</code>] [<code>-t</code>|<code>--tags</code> <var>key</var>=<var>value</var>[,<var>key</var>=<var>value</var>]…] [<var>pool</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>zpool_influxdb</code> produces InfluxDB-line-protocol-compatible metrics from zpools. Like the <code>zpool</code> command, <code>zpool_influxdb</code> reads the current pool status and statistics. Unlike the <code>zpool</code> command which is intended for humans, <code>zpool_influxdb</code> formats the output in the InfluxDB line protocol. The expected use is as a plugin to a metrics collector or aggregator, such as Telegraf.</p>
<p>By default, <code>zpool_influxdb</code> prints pool metrics and status in the InfluxDB line protocol format. All pools are printed, similar to the <code>zpool</code> <code>status</code> command. Providing a pool name restricts the output to the named pool.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-e</code>, <code>--execd</code></dt> 
<dd>Run in daemon mode compatible with Telegraf's <code>execd</code> plugin. In this mode, the pools are sampled every time a newline appears on the standard input.</dd> 
<dt><code>-n</code>, <code>--no-histogram</code></dt> 
<dd>Do not print latency and I/O size histograms. This can reduce the total amount of data, but one should consider the value brought by the insights that latency and I/O size distributions provide. The resulting values are suitable for graphing with Grafana's heatmap plugin.</dd> 
<dt><code>-s</code>, <code>--sum-histogram-buckets</code></dt> 
<dd>Accumulates bucket values. By default, the values are not accumulated and the raw data appears as shown by <code>zpool</code> <code>iostat</code>. This works well for Grafana's heatmap plugin. Summing the buckets produces output similar to Prometheus histograms.</dd> 
<dt><code>-t</code>, <code>--tags</code> <var>key</var>=<var>value</var>[,<var>key</var>=<var>value</var>]…</dt> 
<dd>Adds specified tags to the tag set. No sanity checking is performed. See the InfluxDB Line Protocol format documentation for details on escaping special characters used in tags.</dd> 
<dt><code>-h</code>, <code>--help</code></dt> 
<dd>Print a usage summary.</dd>
</dl> <h2>SEE ALSO</h2>
<p>zpool-iostat(8), zpool-status(8), <a href="https://github.com/influxdata/influxdb">InfluxDB</a>, <a href="https://github.com/influxdata/telegraf">Telegraf</a>, <a href="https://grafana.com">Grafana</a>, <a href="https://prometheus.io">Prometheus</a></p>
