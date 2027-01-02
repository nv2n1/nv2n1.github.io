---
title: "garbd(8)"
name: "garbd"
section: "8"
letter: "g"
url: "/docs/linux/man/8-garbd/"
description: "garbd – arbitrator daemon for Galera cluster"
---

<p>garbd – arbitrator daemon for Galera cluster</p>
 <h2>SYNOPSIS</h2>
<pre><code>garbd [options] [group address]</code></pre><h2>DESCRIPTION</h2>
<p><b>garbd</b> joins Galera cluster as an additional node for the purpose of establishing quorum in case of network partitioning. It can do so by serving:</p>
<p>a) as an odd node to prevent split-brains;</p>
<p>b) as a reference connection point outside a datacenter.</p><p>Arbitrator node must see all messages that the other nodes of the cluster see, however it does not process them any further and just discards them. As such it does not store any cluster state and can't be used to bootstrap the cluster, so it only can join existing cluster.</p> <h2>OPTIONS</h2> <h3>Configuration:</h3>
<dl> 
<dt><b>-d</b> [ <b>--daemon</b> ]</dt> 
<dd>Become daemon</dd> 
<dt><b>-a</b> [ <b>--address</b> ] arg</dt> 
<dd>Group address in Galera format</dd> 
<dt><b>-g</b> [ <b>--group</b> ] arg</dt> 
<dd>Group name</dd> 
<dt><b>--sst</b> arg</dt> 
<dd>SST request string that contains SST request to trigger state snapshot dump (state backup) on one of the other nodes. For details refer to Galera documentation at https://www.galeracluster.com</dd> 
<dt><b>--donor</b> arg</dt> 
<dd>SST donor name (for state dump)</dd> 
<dt><b>-o</b> [ <b>--options</b> ] arg</dt> 
<dd>GCS/GCOMM option list. It is likely to be the same as on other nodes of the cluster.</dd> 
<dt><b>-l</b> [ <b>--log</b> ] arg</dt> 
<dd>Path to log file</dd> 
<dt><b>-c</b> [ <b>--cfg</b> ] arg</dt> 
<dd>Path to configuration file. Configuration file contains garbd options in the form <b>&lt;option&gt;=&lt;value&gt;</b>, one option per line. Hash symbol starts comments. Example:  </dd>
</dl>
<p># garbd config file
<br/>
daemon=1
<br/>
address=&quot;gcomm://192.168.90.3:4567&quot;
<br/>
group=&quot;my_cluster&quot;
<br/>
options=&quot;gmcast.segment=4;&quot;
<br/>
log=&quot;/tmp/garb.log&quot;</p> <h3>Other options:</h3>
<dl> 
<dt><b>-v</b> [ <b>--version</b> ]</dt> 
<dd>Print version</dd> 
<dt><b>-h</b> [ <b>--help</b> ]</dt> 
<dd>Show help message</dd>
</dl> <h2>FILES</h2>
<p><i>/etc/default/garb</i></p>
<p>The system wide configuration file for system service script on Debian-derived systems.</p><p><i>/etc/sysconfig/garb</i></p><p>The system wide configuration file for system service script on Red Hat -derived systems.</p>
 <h2>BUGS</h2>
<p>See Galera bug tracker at https://github.com/codership/galera</p>
 <h2>AUTHOR</h2>
<p>Codership Oy &lt;info at codership dot com&gt;</p>
