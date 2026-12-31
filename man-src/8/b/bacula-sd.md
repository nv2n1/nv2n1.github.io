---
title: "bacula-sd(8)"
name: "bacula-sd"
section: "8"
letter: "b"
url: "/docs/linux/man/8-bacula-sd/"
description: "bacula-sd – Bacula's Storage Daemon"
---

<p><b>bacula-sd</b> - Bacula's Storage Daemon</p> <h2>SYNOPSIS</h2>
<pre><code>bacula-sd [options]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>bacula-sd</b> command. <br/> Bacula's Storage Daemon acts as the interface between the Bacula network backup system and a tape drive/autochanger or filesystem where the backups will be stored.</p> <h2>OPTIONS</h2>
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
<dt><b>-P</b></dt> 
<dd>Do not create a PID file.</dd> 
<dt><b>-p</b></dt> 
<dd>Proceed in spite of I/O errors</dd> 
<dt><b>-m</b></dt> 
<dd>Print kaboom output (for debugging)</dd> 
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
<p><b><a href="/docs/linux/man/8-bacula-dir/">bacula-dir</a></b>(8), <b><a href="/docs/linux/man/8-bacula-fd/">bacula-fd</a></b>(8).</p> <h2>AUTHOR</h2>
<p>This manual page was written by Jose Luis Tallon &lt;jltallon@adv-solutions.net&gt;.</p> <h2>COPYRIGHT</h2>
<p>This man page document is released under the BSD 2-Clause license.</p>
