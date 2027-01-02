---
title: "clex(1)"
name: "clex"
section: "1"
letter: "c"
url: "/docs/linux/man/1-clex/"
description: "clex – file manager"
---

<p>clex – file manager</p> <h2>SYNOPSIS</h2>
<pre><code>clex [option]</code></pre><h2>DESCRIPTION</h2>
<p>CLEX is an interactive full-screen file manager. Refer to the on-line help for more information about usage.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--log</b><i> logfile</i></dt> 
<dd>Append log information to the <i>logfile</i>.</dd> 
<dt><b>--version</b></dt> 
<dd>Display program version and some basic information and exit.</dd> 
<dt><b>--help</b></dt> 
<dd>Display help and exit.</dd>
</dl> <h2>ENVIRONMENT</h2>
<p>CLEX makes use of the following environment variables:</p>
<dl> 
<dt><i>SHELL</i></dt> 
<dd>Determines the program to execute the commands. If not set, the shell from the user database is used instead.</dd> 
<dt><i>HOME</i></dt> 
<dd>User's home directory. If not set, the directory from the user database is used instead.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>~/.config/clex/config</i></dt> 
<dd>configuration file</dd> 
<dt><i>~/.config/clex/bookmarks</i></dt> 
<dd>bookmarks file</dd> 
<dt><i>~/.config/clex/options</i></dt> 
<dd>options file</dd>
</dl> <h2>SEE ALSO</h2>
<p><i>cfg-clex</i>(1)</p> <h2>AUTHOR</h2>
<p>Copyright (C) 2001-2017 Vlado Potisk &lt;vlado_potisk@clex.sk&gt;</p> <h2>NOTES</h2>
<p>CLEX web page: <b>http://www.clex.sk</b></p>
