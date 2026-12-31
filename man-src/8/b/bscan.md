---
title: "bscan(8)"
name: "bscan"
section: "8"
letter: "b"
url: "/docs/linux/man/8-bscan/"
description: "bscan – Bacula's 'Scan tape'"
---

<p> bscan – Bacula's 'Scan tape'</p> <h2>SYNOPSIS</h2>
<pre><code>bscan [options] bacula-archive</code></pre><h2>DESCRIPTION</h2>
<p>The purpose of bscan is to read (scan) a Bacula Volume and to recreate or update the database contents with the information found on the Volume. This is done in a non-destructive way. This permits restoring database entries that have been lost by pruning, purging, deleting, or a database corruption problem.</p>

<p>Normally, it should not be necessary to run the bscan command because the database is self maintaining, and most corrupted databases can be repaired by the tools provided by the database vendors. In addition, if you have maintained bootstrap files during backups, you should be able to recover all your data from the bootstrap file without needed an up to date catalog.</p>
<p><b>bscan</b> command.</p> <h2>OPTIONS</h2>
<p>A summary of options is included below.</p>
<dl> 
<dt><b>-?</b></dt> 
<dd>Show version and usage of program.</dd> 
<dt><b>-b </b><i>bootstrap</i></dt> 
<dd>Specify a bootstrap file.</dd> 
<dt><b>-c </b><i>config</i></dt> 
<dd>Specify configuration file.</dd> 
<dt><b>-d </b><i>nn</i></dt> 
<dd>Set debug level to <i>nn</i>.</dd> 
<dt><b>-dt</b></dt> 
<dd>Print timestamp in debug output.</dd> 
<dt><b>-m</b></dt> 
<dd>Update media info in database.</dd> 
<dt><b>-D</b></dt> 
<dd>Specify the driver database name (default: <i>NULL</i>)</dd> 
<dt><b>-n </b><i>name</i></dt> 
<dd>Specify the database name (default: <i>bacula</i>)</dd> 
<dt><b>-u </b><i>username</i></dt> 
<dd>Specify database username (default: <i>bacula</i>)</dd> 
<dt><b>-P </b><i>password</i></dt> 
<dd>Specify database password (default: <i>none</i>)</dd> 
<dt><b>-h </b><i>host</i></dt> 
<dd>Specify database host (default: <i>NULL</i>)</dd> 
<dt><b>-t </b><i>port</i></dt> 
<dd>Specify database port (default: 0)</dd> 
<dt><b>-p</b></dt> 
<dd>Proceed in spite of I/O errors.</dd> 
<dt><b>-r</b></dt> 
<dd>List records.</dd> 
<dt><b>-s</b></dt> 
<dd>Synchronize or store in Database.</dd> 
<dt><b>-S</b></dt> 
<dd>Show scan progress periodically.</dd> 
<dt><b>-v</b></dt> 
<dd>Verbose output mode.</dd> 
<dt><b>-V </b><i>volume</i></dt> 
<dd>Specify volume names (separated by '|')</dd> 
<dt><b>-w </b><i>dir</i></dt> 
<dd>Specify working directory (default from conf file)</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-bls/">bls</a></b>(8), <b><a href="/docs/linux/man/8-bextract/">bextract</a></b>(8).</p> <h2>AUTHOR</h2>
<p>This manual page was written by Jose Luis Tallon &lt;jltallon@adv-solutions.net&gt;, for the Debian GNU/Linux system (but may be used by others).</p> <h2>COPYRIGHT</h2>
<p>This man page document is released under the BSD 2-Clause license.</p>
