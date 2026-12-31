---
title: "bacula-fd(8)"
name: "bacula-fd"
section: "8"
letter: "b"
url: "/docs/linux/man/8-bacula-fd/"
description: "bacula-fd – Bacula's File Daemon"
---

<p><b>bacula-fd</b> - Bacula's File Daemon</p> <h2>SYNOPSIS</h2>
<pre><code>bacula-fd [options]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>bacula</b> command. <br/> Bacula's File Daemon acts as the interface between the Bacula network backup system and the filesystems to be backed up: it is responsible for reading/writing/verifying the files to be backup'd/verified/restored. Network transfer can optionally be compressed.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c </b><i>file</i></dt> 
<dd>Specify the configuration file to use.</dd> 
<dt><b>-d </b><i>nn</i></dt> 
<dd>Set debug level to <i>nn</i>.</dd> 
<dt><b>-dt</b></dt> 
<dd>Print timestamp in debug output.</dd> 
<dt><b>-T</b></dt> 
<dd>Send debug messages to the trace file.</dd> 
<dt><b>-f</b></dt> 
<dd>Run in foreground (for debugging).</dd> 
<dt><b>-g </b><i>group</i></dt> 
<dd>Set the group/gid to run as.</dd> 
<dt><b>-k</b></dt> 
<dd>Keep readall permission when dropping privileges.</dd> 
<dt><b>-m</b></dt> 
<dd>Print kaboom output (for debugging).</dd> 
<dt><b>-P</b></dt> 
<dd>Do not create a PID file.</dd> 
<dt><b>-s</b></dt> 
<dd>No signals (for debugging).</dd> 
<dt><b>-t</b></dt> 
<dd>Test the configuration file and report errors.</dd> 
<dt><b>-u </b><i>user</i></dt> 
<dd>Set the username/uid to run as.</dd> 
<dt><b>-v</b></dt> 
<dd>Set verbose mode.</dd> 
<dt><b>-?</b></dt> 
<dd>Show version and usage of program.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-bacula-dir/">bacula-dir</a></b>(8), <b><a href="/docs/linux/man/8-bacula-sd/">bacula-sd</a></b>(8).</p> <h2>AUTHOR</h2>
<p>This manual page was written by Jose Luis Tallon &lt;jltallon@adv-solutions.net&gt;.</p> <h2>COPYRIGHT</h2>
<p>This man page document is released under the BSD 2-Clause license.</p>
