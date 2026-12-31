---
title: "corosync(8)"
name: "corosync"
section: "8"
letter: "c"
url: "/docs/linux/man/8-corosync/"
description: "corosync – The Corosync Cluster Engine."
---

<p>corosync – The Corosync Cluster Engine.</p> <h2>SYNOPSIS</h2>
<pre><code>corosync [-c config_file] [-f] [-t] [-v]</code></pre><h2>DESCRIPTION</h2>
<p><b>corosync</b> Corosync provides clustering infrastructure such as membership, messaging and quorum.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b></dt> 
<dd>This specifies the fully qualified path to the corosync configuration file. Also used as a base directory for uidgid files. <p>The default is /etc/corosync/corosync.conf.</p> </dd> 
<dt><b>-l</b></dt> 
<dd>This specifies the fully qualified path to the corosync pid lock file. <p>The default is /var/run/corosync.pid.</p> <p>WARNING: This option is not intended for running multiple Corosync instances. Use it only if you know what you are doing.</p> </dd> 
<dt><b>-f</b></dt> 
<dd>Start application in foreground.</dd> 
<dt><b>-t</b></dt> 
<dd>Test configuration and then exit.</dd> 
<dt><b>-v</b></dt> 
<dd>Display version, git revision, compiled features and available crypto and compression models and exit.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>corosync_overview</b>(7), <b><a href="/docs/linux/man/5-corosync-conf/">corosync.conf</a></b>(5), <b>cpg_overview</b>(3), <b>votequorum_overview</b>(3), <b>sam_overview</b>(3), <b>cmap_overview</b>(3), <b>quorum_overview</b>(3)</p> <h2>AUTHOR</h2>
<p>Angus Salkeld</p>
