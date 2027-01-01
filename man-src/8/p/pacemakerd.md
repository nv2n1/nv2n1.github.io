---
title: "pacemakerd(8)"
name: "pacemakerd"
section: "8"
letter: "p"
url: "/docs/linux/man/8-pacemakerd/"
description: "Pacemaker – Part of the Pacemaker cluster resource manager"
---

<p>Pacemaker – Part of the Pacemaker cluster resource manager</p> <h2>SYNOPSIS</h2>
<pre><code>pacemakerd [options]</code></pre><h2>DESCRIPTION</h2>
<p>pacemakerd - primary Pacemaker daemon that launches and monitors all subsidiary Pacemaker daemons</p> <h2>OPTIONS</h2> <h3>Help Options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show help options</dd> 
<dt><b>--help-all</b></dt> 
<dd>Show all help options</dd> 
<dt><b>--help-output</b></dt> 
<dd>Show output help</dd>
</dl> <h3>Output Options:</h3>
<dl> 
<dt><b>--output-as</b>=<i>FORMAT</i></dt> 
<dd>Specify output format as one of: text (default), xml</dd> 
<dt><b>--output-to</b>=<i>DEST</i></dt> 
<dd>Specify file name for output (or &quot;-&quot; for stdout)</dd>
</dl> <h3>Application Options:</h3>
<dl> 
<dt>-$, <b>--version</b></dt> 
<dd>Display software version and exit</dd> 
<dt><b>-V</b>, <b>--verbose</b></dt> 
<dd>Increase debug output (may be specified multiple times)</dd> 
<dt><b>-F</b>, <b>--features</b></dt> 
<dd>Display full version and list of features Pacemaker was built with</dd> 
<dt><b>-f</b>, <b>--foreground</b></dt> 
<dd>(Ignored) Pacemaker always runs in the foreground</dd> 
<dt><b>-p</b>, <b>--pid-file</b>=<i>FILE</i></dt> 
<dd>(Ignored) Daemon pid file location</dd> 
<dt><b>-S</b>, <b>--shutdown</b></dt> 
<dd>Instruct Pacemaker to shutdown on this machine</dd> 
<dt><b>-s</b>, <b>--standby</b></dt> 
<dd>Start node in standby state</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Andrew Beekhof and the Pacemaker project contributors</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to https://bugs.clusterlabs.org/enter_bug.cgi?product=Pacemaker</p>
