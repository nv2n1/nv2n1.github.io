---
title: "sitesummary-nodes(8)"
name: "sitesummary-nodes"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sitesummary-nodes/"
description: "sitesummary-nodes – generate list of nodes from /etc/munin/munin.conf"
---

<p>sitesummary-nodes – generate list of nodes from /etc/munin/munin.conf</p>
 <h2>SYNOPSIS</h2>
<pre><code>sitesummary-nodes [-hmnw]</code></pre><h2>DESCRIPTION</h2>
<p>Generate list of nodes to load from /etc/munin/munin.conf to check all the machines reporting to Sitesummary.</p>
 <h2>OPTIONS</h2>
<p>These are the options that can appear on the command line.</p>
<dl> 
<dt><b>-h</b></dt> 
<dd>show usage information</dd> 
<dt><b>-m</b></dt> 
<dd>generate Munin configuration for all Nagios clients</dd> 
<dt><b>-n</b></dt> 
<dd>generate Nagios configuration for all Nagios clients</dd> 
<dt><b>-w</b></dt> 
<dd>list all client DNS hostnames (or IP-addresses) and MAC addresses  </dd>
</dl> <h2>AUTHORS</h2>
<p>Debian Edu Team, https://blends.debian.org/edu</p>
