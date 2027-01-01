---

title: "munin-run(1)"
name: "munin-run"
section: "1"
letter: "m"
url: "/docs/linux/man/1-munin-run/"
description: "munin-run – A program to run Munin plugins from the command line"
---

<p>munin-run – A program to run Munin plugins from the command line</p> <h2>SYNOPSIS</h2>
<pre><code>munin-run [options] &lt;plugin&gt; [ config | autoconf | snmpconf | suggest ]</code></pre><h2>DESCRIPTION</h2>
<p>munin-run is a script to run Munin plugins from the command-line. It's useful when debugging plugins, as they are run in the same conditions as they are under munin-node.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--config &lt;configfile&gt;</b></dt> 
<dd>Use &lt;file&gt; as configuration file. [/etc/munin/munin-node.conf]</dd> 
<dt><b>--servicedir &lt;dir&gt;</b></dt> 
<dd>Use &lt;dir&gt; as plugin dir. [/etc/munin/plugins/]</dd> 
<dt><b>--sconfdir &lt;dir&gt;</b></dt> 
<dd>Use &lt;dir&gt; as plugin configuration dir. [/etc/munin/plugin-conf.d/]</dd> 
<dt><b>--sconffile &lt;file&gt;</b></dt> 
<dd>Use &lt;file&gt; as plugin configuration. Overrides sconfdir. [undefined]</dd> 
<dt><b>--paranoia </b></dt> 
<dd>Only run plugins owned by root and check permissions. [disabled]</dd> 
<dt><b>--ignore-systemd-properties </b></dt> 
<dd>Do not try to detect and enforce the locally configured hardening flags of the &quot;munin-node&quot; service unit. This detection is skipped, if systemd is not enabled. The hardening flags may cause subtile surprises. For example &quot;ProtectHome=yes&quot; prevents the &quot;df&quot; plugin from determining the state of the &quot;home&quot; partition. [disabled]</dd> 
<dt><b>--help </b></dt> 
<dd>View this help message.</dd> 
<dt><b>--debug </b></dt> 
<dd>Print debug messages. Debug messages are sent to STDOUT and are prefixed with &quot;#&quot; (this makes it easier for other parts of munin to use munin-run and still have --debug on). Only errors go to STDERR.</dd> 
<dt><b>--pidebug </b></dt> 
<dd>Plugin debug. Sets the environment variable MUNIN_DEBUG to 1 so that plugins may enable debugging. [disabled]</dd> 
<dt><b>--version </b></dt> 
<dd>Show version information.</dd>
</dl> <h2>NOTES FOR SYSTEMD USERS</h2>
<p>The &quot;munin-node&quot; service is usually started by systemd via a &quot;munin-node.service&quot; definition. Some distributions enable hardening settings in this service file in order to restrict the allowed set of activities for the &quot;munin-node&quot; process. This may cause surprising differences between the result of &quot;munin-run&quot; and the real &quot;munin-node&quot; service.</p>
<p>A popular example of such a surprising restriction is &quot;ProtectHome=yes&quot; combined with the &quot;df&quot; plugin. The restriction silently prevents the plugin from determining the status of mountpoints below /home.</p>
<p>&quot;munin-run&quot; tries to mimic this behavior of &quot;munin-node&quot; automatically. Thus the execution of &quot;munin-run df&quot; should provide the same output as &quot;echo fetch df | nc localhost munin&quot;.</p>
<p>If you want to debug potential issues of systemd restrictions, then you may want to use the parameters &quot;--ignore-systemd-properties&quot; and &quot;--debug&quot;. Permanent overrides of systemd properties can be configured locally via &quot;systemctl edit munin-node&quot;. See &quot;man systemd.exec&quot; for the documentation of systemd's properties.</p> <h2>FILES</h2>
<pre>    /etc/munin/munin-node.conf
    /etc/munin/plugins/*
    /etc/munin/plugin-conf.d/*
    /var/run/munin/munin-node.pid
    /var/log/munin/munin-node.log
</pre> <h2>VERSION</h2>
<p>This is munin-run (munin-node) v2.0.76</p> <h2>AUTHORS</h2>
<p>Audun Ytterdal, Jimmy Olsen, Tore Anderson, Nicolai Langfeldt, Lars Kruse.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2002-2009 Audun Ytterdal, Jimmy Olsen, Tore Anderson, Nicolai Langfeldt / Linpro AS. Copyright (C) 2020 Lars Kruse</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; version 2 dated June, 1991.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA.</p>
