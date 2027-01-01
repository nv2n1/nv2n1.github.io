---
title: "cyrus-sieveshell(1)"
name: "cyrus-sieveshell"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cyrus-sieveshell/"
description: "sieveshell – remotely manipulate sieve scripts"
---

<p>sieveshell – remotely manipulate sieve scripts</p> <h2>SYNOPSIS</h2>
<p>sieveshell [--user=user] [--authname=authname] [--realm=realm] [--password=password] [--exec=script] [--execfile=file] server[:port]</p><p>sieveshell --help</p><h2>DESCRIPTION</h2>
<p><b>sieveshell</b> allows users to manipulate their scripts on a remote server. It works via MANAGESIEVE, a work in progress.</p>
<p>The following commands are recognized:</p>

<p><b>list</b> list scripts on server.</p><p><b>put</b> &lt;filename&gt; upload script to server.</p>
<p><b>get</b> &lt;name&gt; [&lt;filename&gt;] get script. if no filename display to stdout</p>
<p><b>delete</b> &lt;name&gt; delete script.</p>
<p><b>activate</b> &lt;name&gt; activate script.</p>
<p><b>deactivate</b> deactivate all scripts.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-u</b> <i>user</i>, <b>--user</b>=<i>user</i></dt> 
<dd>The user whose mailboxes you want to work on. If not specified, it uses the same as -a.</dd> 
<dt><b>-a</b> <i>authname</i>, <b>--authname</b>=<i>authname</i></dt> 
<dd>The user to use for authentication. If not specified, it defaults to the current login user.</dd> 
<dt><b>-r</b> <i>realm</i>, <b>--realm</b>=<i>realm</i></dt> 
<dd>The realm to attempt authentication in.</dd> 
<dt><b>-p</b> <i>password</i>, <b>--password</b>=<i>password</i></dt> 
<dd>The password to use when authenticating to server. Note that this parameter can be seen in the process list. <b>Use with caution!</b></dd> 
<dt><b>-e</b> <i>script</i>, <b>--exec</b>=<i>script</i></dt> 
<dd>Instead of working interactively, run commands from <i>script</i>, and exit when done.</dd> 
<dt><b>-f</b> <i>file</i>, <b>--execfile</b>=<i>file</i></dt> 
<dd>Instead of working interactively, run commands from file <i>file</i> and exit when done.</dd>
</dl> <h2>REFERENCES</h2>
<p>[MANAGESIEVE] Martin, T.; &quot;A Protocol for Remotely Managing Sieve Scripts&quot;, RFC 5804; May 2001</p> <h2>AUTHOR</h2>
<p>Tim Martin &lt;tmartin@mirapoint.com&gt;, and the rest of the Cyrus team.</p>
