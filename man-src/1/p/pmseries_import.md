---
title: "pmseries_import(1)"
name: "pmseries_import"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmseries_import/"
description: "pmseries_import – import PCP archive files for historical time series querying"
---

<p><b>pmseries_import</b> - import PCP archive files for historical time series querying</p> <h2>SYNOPSIS</h2>
<pre><code>$PCP_BINADM_DIR/pmseries_import [-h] [--archives path] [--json file] [--import-timeout time] [--noop] [--poll-interval delta] [-p port] [-Z TZ]</code></pre><h2>DESCRIPTION</h2>
<p><b>pmseries_import</b> monitors a given <i>path</i> for PCP archives, and automatically loads the contents into a key server (such as Valkey or Redis). This is then suitable for fast time series querying using the <b>pmseries</b>(1) language, as provided by the command line tool and PCP REST API services of <b><a href="/docs/linux/man/1-pmproxy/">pmproxy</a></b>(1).</p>
<p><b>pmseries_import</b> uses a simple polling technique, checking the archives directory for new archive files every 10 seconds.</p>
<p>This utility is most commonly used within a container providing an automated Grafana dashboard setup for arbitrary PCP archives. This approach provides an environment containing a <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1) server to enable this archive monitoring utility, pre-configured <b>grafana-server</b>(1), <b>valkey-server</b>(1), and <b><a href="/docs/linux/man/1-pmproxy/">pmproxy</a></b>(1) REST API services.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--archives</b>=<i>path</i></dt> 
<dd>Specifies an alternate <i>path</i> to poll for new PCP archives. Default value is <i>/archives</i>.</dd> 
<dt><b>--jsonfile</b>=<i>file</i></dt> 
<dd>Specifies an alternate JSON format <i>file</i> to update whenever the time window boundaries are seen to have changed. This file must contain JSON content, including a JSON map named &quot;time&quot; with &quot;start&quot; and &quot;end&quot; fields where string timestamps will be written. The default value is <i>/usr/local/var/lib/grafana/dashboards/pcp-archive-analysis.json</i>.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display command usage message and exit.</dd> 
<dt><b>--import-timeout</b>=<i>timeout</i></dt> 
<dd>Specify a number of seconds to allow for any individual archive import to complete, via the <b>pmseries</b> load command for that archive. The default <i>timeout</i> value is <i>600</i> seconds (5 minutes).</dd> 
<dt><b>--noop</b></dt> 
<dd>Skips all write operations (for debugging or testing purposes), reporting only diagnostic messages instead.</dd> 
<dt><b>--poll-interval</b>=<i>delta</i></dt> 
<dd>The frequency with which the archive directory will be scanned. Default <i>delta</i> is once every 10 seconds.</dd> 
<dt><b>-p</b> <i>port</i>, <b>--port</b>=<i>port</i></dt> 
<dd>An optional <i>port</i> on which <b>pmseries</b> should connect to the key server. The default port is 6379.</dd> 
<dt><b>-Z</b> <i>TZ</i>, <b>--timezone</b>=<i>TZ</i></dt> 
<dd>An optional <i>TZ</i> value indicating the timezone to which <b>pmseries</b> should convert all archive timestamps when sending values to the key server.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>grafana-server</b>(1), <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>valkey-server</b>(1), <b><a href="/docs/linux/man/1-pmproxy/">pmproxy</a></b>(1) and <b>pmseries</b>(1).</p>
