---
title: "munin-update(8)"
name: "munin-update"
section: "8"
letter: "m"
url: "/docs/linux/man/8-munin-update/"
description: "munin-update – A program to gather data from machines running munin-node"
---

<p>munin-update – A program to gather data from machines running munin-node</p> <h2>SYNOPSIS</h2>
<p>munin-update [options]</p><pre><code> Options:
     --config_file=&lt;file&gt;    Use &lt;file&gt; as configuration file. 
     --[no]debug             Enable [or disable] debug messages. [--nodebug]
     --[no]fork              Query hosts in parallel (--fork), or
                             sequentially (--nofork). [--fork]
     --host &lt;host&gt;           Limit graphed hosts to &lt;host&gt;. Multiple --host 
                             options may be supplied.
     --service &lt;service&gt;     Limit graphed services to &lt;service&gt;. Multiple
                             --service options may be supplied.
     --timeout=&lt;seconds&gt;     TCP timeout when talking to clients. [$timeout]
     --help                  View this message.
     --version               View version information.</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>--config_file=&lt;file&gt;</b></dt> 
<dd>Use &lt;file&gt; as the configuration file. [/etc/munin/munin.conf]</dd> 
<dt><b>--[no]debug</b></dt> 
<dd>If set, log debug messages. [--nodebug]</dd> 
<dt><b>--[no]fork</b></dt> 
<dd>If set, will fork off one process for each host. [--fork]</dd> 
<dt><b>--host &lt;host&gt;</b></dt> 
<dd>Limit fetched data to those from &lt;host&lt;gt&gt;. Multiple --host options may be supplied. [unset]</dd> 
<dt><b>--service &lt;service&gt;</b></dt> 
<dd>Limit fetched data to those of &lt;service&gt;. Multiple --service options may be supplied. [unset]</dd> 
<dt><b>--timeout &lt;seconds&gt;</b></dt> 
<dd>Set the network timeout to &lt;seconds&gt;. [180]</dd> 
<dt><b>--help</b></dt> 
<dd>Print the help message then exit.</dd> 
<dt><b>--version</b></dt> 
<dd>Print version information then exit.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Munin-update is a part of the package Munin, which is used in combination with Munin's node. Munin is a group of programs to gather data from Munin's nodes, graph them, create html-pages, and optionally warn Nagios about any off-limit values.</p>
<p>Munin-update does the gathering. It is usually only used from within munin-cron.</p>
<p>It contacts each host's munin-node in turn, gathers data from it, and stores them in .rrd-files. If necessary, it will create the rrd-files and the directories to store them in.</p> <h2>FILES</h2>
<pre>        /etc/munin/munin.conf
        /var/lib/munin/*
        /var/log/munin/munin-update
        /var/run/munin/*
</pre> <h2>BUGS</h2>
<p>For a list of bugs concerning munin-update, see FI.</p>
<p>Please report bugs in the bug tracker at &lt;http://munin-monitoring.org/&gt;.</p> <h2>AUTHORS</h2>
<p>The Munin Team. FIX</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2009 Jimmy Olsen, Audun Ytterdal, Tore Andersson, Kjell-Magne Øierud, Linpro AS, Redpill Linpro AS</p>
<p>This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
<p>This program is released under the GNU General Public License.</p>
