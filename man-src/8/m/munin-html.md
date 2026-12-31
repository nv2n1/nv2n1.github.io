---
title: "munin-html(8)"
name: "munin-html"
section: "8"
letter: "m"
url: "/docs/linux/man/8-munin-html/"
description: "munin-html – A program to generate html-pages in an Munin installation"
---

<p>munin-html – A program to generate html-pages in an Munin installation</p> <h2>SYNOPSIS</h2>
<pre><code>munin-html [options]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>--service &lt;service&gt;</b></dt> 
<dd>Limit services to those of &lt;service&gt;. Multiple --service options may be supplied. [unset]</dd> 
<dt><b>--host &lt;host&gt;</b></dt> 
<dd>Limit hosts to those of &lt;host&lt;gt&gt;. Multiple --host options may be supplied. [unset]</dd> 
<dt><b>--config &lt;file&gt;</b></dt> 
<dd>Use &lt;file&gt; as configuration file. [/etc/munin/munin.conf]</dd> 
<dt><b>--help</b></dt> 
<dd>View help message.</dd> 
<dt><b>--[no]debug</b></dt> 
<dd>If set, view debug messages. [--nodebug]</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Munin-html is a part of the package Munin, which is used in combination with Munin's node. Munin is a group of programs to gather data from Munin's nodes, graph them, create html-pages, and optionally warn Nagios about any off-limit values.</p>
<p>Munin-html creates the html pages.</p> <h2>FILES</h2>
<pre>        /etc/munin/munin.conf
        /var/lib/munin/datafile
        /var/log/munin/munin-html
        /var/cache/munin/www/*
        /var/run/munin/*
</pre> <h2>VERSION</h2>
<p>This is munin-html version svn-trunk-r4007</p> <h2>AUTHORS</h2>
<p>Knut Haugen, Audun Ytterdal and Jimmy Olsen.</p> <h2>BUGS</h2>
<p>munin-html does, as of now, not check the syntax of the configuration file.</p>
<p>Please report other bugs in the bug tracker at &lt;http://munin-monitoring.org/&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2002-2009 Knut Haugen, Audun Ytterdal, and Jimmy Olsen / Linpro AS.</p>
<p>This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
<p>This program is released under the GNU General Public License</p> <h2>SEE ALSO</h2>
<p>For information on configuration options, please refer to the man page for <i>munin.conf</i>.</p>
