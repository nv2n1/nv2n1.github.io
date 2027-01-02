---
title: "pyzor(1)"
name: "pyzor"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pyzor/"
description: "pyzor – spam-catcher using a collaborative filtering network"
---

<p>pyzor – spam-catcher using a collaborative filtering network</p> <h2>SYNOPSIS</h2>
<pre><code>pyzor [options]</code></pre><h2>DESCRIPTION</h2>
<p>Read data from stdin and execute the requested command (one of 'check', 'report', 'ping', 'pong', 'digest', 'predigest', 'genkey', 'local_whitelist', 'local_unwhitelist').</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-n</b> NICE, <b>--nice</b>=<i>NICE</i></dt> 
<dd>'nice' level</dd> 
<dt><b>-d</b>, <b>--debug</b></dt> 
<dd>enable debugging output</dd> 
<dt><b>--homedir</b>=<i>HOMEDIR</i></dt> 
<dd>configuration directory</dd> 
<dt><b>-s</b> STYLE, <b>--style</b>=<i>STYLE</i></dt> 
<dd>input style: 'msg' (individual RFC5321 message), 'mbox' (mbox file of messages), 'digests' (Pyzor digests, one per line).</dd> 
<dt><b>--log-file</b>=<i>LOGFILE</i></dt> 
<dd>name of log file</dd> 
<dt><b>--servers-file</b>=<i>SERVERSFILE</i></dt> 
<dd>name of servers file</dd> 
<dt><b>--accounts-file</b>=<i>ACCOUNTSFILE</i></dt> 
<dd>name of accounts file</dd> 
<dt><b>--local-whitelist</b>=<i>LOCALWHITELIST</i></dt> 
<dd>name of the local whitelist file</dd> 
<dt><b>-t</b> TIMEOUT, <b>--timeout</b>=<i>TIMEOUT</i></dt> 
<dd>timeout (in seconds)</dd> 
<dt><b>-r</b> REPORTTHRESHOLD, <b>--report-threshold</b>=<i>REPORTTHRESHOLD</i></dt> 
<dd>threshold for number of reports</dd> 
<dt><b>-w</b> WHITELISTTHRESHOLD, <b>--whitelist-threshold</b>=<i>WHITELISTTHRESHOLD</i></dt> 
<dd>threshold for number of whitelist</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>print version and exit</dd>
</dl>
