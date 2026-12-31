---
title: "munin-limits(8)"
name: "munin-limits"
section: "8"
letter: "m"
url: "/docs/linux/man/8-munin-limits/"
description: "munin-limits – A program to check for any off-limit values"
---

<p>munin-limits – A program to check for any off-limit values</p> <h2>SYNOPSIS</h2>
<pre><code>munin-limits [options]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>--service &lt;service&gt;</b></dt> 
<dd>Limit services to those of &lt;service&gt;. Multiple --service options may be supplied. [unset]</dd> 
<dt><b>--host &lt;host&gt;</b></dt> 
<dd>Limit hosts to those of &lt;host&lt;gt&gt;. Multiple --host options may be supplied. [unset]</dd> 
<dt><b>--contact &lt;contact&gt;</b></dt> 
<dd>Limit contacts to those of &lt;contact&lt;gt&gt;. Multiple --contact options may be supplied. [unset]</dd> 
<dt><b>--config &lt;file&gt;</b></dt> 
<dd>Use &lt;file&gt; as configuration file. [/etc/munin/munin.conf]</dd> 
<dt><b>--always-send &lt;severity list&gt;</b></dt> 
<dd>Force sending of messages even if you normally wouldn't. <p>The &lt;severity list&gt; can be a whitespace or comma separated list of the values &quot;ok&quot;, &quot;warning&quot;, &quot;critical&quot; or &quot;unknown&quot;.</p> <p>This option may be specified several times, to add more values.</p> <p>Use of &quot;--always-send&quot; overrides the &quot;always_send&quot; value in munin.conf for configured contacts. See also --force.</p> </dd> 
<dt><b>--force</b></dt> 
<dd>Alias for &quot;--always-send ok,warning,critical,unknown&quot;</dd> 
<dt><b>--[no]force-run-as-root</b></dt> 
<dd>Force running as root (stupid and unnecessary). [--noforce-root]</dd> 
<dt><b>--help</b></dt> 
<dd>View help message.</dd> 
<dt><b>--[no]debug</b></dt> 
<dd>If set, view debug messages. [--nodebug]</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Munin-limits is a part of the package Munin, which is used in combination with Munin's node. Munin is a group of programs to gather data from Munin's nodes, graph them, create html-pages, and optionally warn Nagios about any off-limit values.</p>
<p>Munin-limits checks if any values are above or below the set limits, and saves these notes to a file. This file is later used by programs like munin-nagios (to warn nagios) and munin-html (to incorporate them in the web display).</p>
<p>If a service has fields with &quot;warning&quot; or &quot;critical&quot;-options (e.g. &quot;load.warning 10&quot;), and the munin-server configuration file contains the necessary configuration options, munin-limits will check its value.</p> <h2>FILES</h2>
<pre>        /etc/munin/munin.conf
        /var/lib/munin/*
        /var/run/munin/*
</pre> <h2>VERSION</h2>
<p>This is munin-limits version 2.0.76</p> <h2>AUTHORS</h2>
<p>Knut Haugen, Audun Ytterdal and Jimmy Olsen.</p> <h2>BUGS</h2>
<p>munin-limits does, as of now, not check the syntax of the configuration file.</p>
<p>Please report other bugs in the bug tracker at &lt;http://munin-monitoring.org/&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2002-2006 Knut Haugen, Audun Ytterdal, and Jimmy Olsen / Linpro AS.</p>
<p>This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
<p>This program is released under the GNU General Public License</p> <h2>SEE ALSO</h2>
<p>For information on configuration options, please refer to the man page for <i>munin.conf</i>.</p>
