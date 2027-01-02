---
title: "chsh.ldap(1)"
name: "chsh-ldap"
section: "1"
letter: "c"
url: "/docs/linux/man/1-chsh-ldap/"
description: "chsh.ldap – change login shell in LDAP"
---

<p>chsh.ldap – change login shell in LDAP</p> <h2>SYNOPSIS</h2>
<pre><code>chsh.ldap
[options] [LOGIN]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>chsh.ldap</b> command can be used to change user's login shell (command interpreter).</p>
<p>The actual change in LDAP is performed by the <b>nslcd</b> daemon and is subject to the access controls configured in the LDAP server.</p> <h2>OPTIONS</h2>
<p>The options that may be specified to the <b>chsh.ldap</b> command are:</p>
<dl> 
<dt><b>-s</b>, <b>--shell</b> <i>SHELL</i></dt> 
<dd>The name of the user's new login shell. Setting this field to blank causes the system to select the default login shell.</dd> 
<dt><b>-l</b>, <b>--list-shells</b></dt> 
<dd>Print the list of shells found in <i>/etc/shells</i> and exit.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display short help and exit.</dd> 
<dt><b>-V, --version</b></dt> 
<dd>Output version information and exit.</dd>
</dl>
<p>If no option is specified <b>chsh.ldap</b> will prompt the user to enter a value for the shell.</p> <h2>FILES</h2>
<p><i>/etc/shells</i> - list of valid login shells</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-chsh/">chsh</a></b>(1), <b><a href="/docs/linux/man/5-shells/">shells</a></b>(5), <b><a href="/docs/linux/man/8-nslcd/">nslcd</a></b>(8)</p> <h2>AUTHOR</h2>
<p>This manual was written by Arthur de Jong &lt;arthur@arthurdejong.org&gt;.</p>
