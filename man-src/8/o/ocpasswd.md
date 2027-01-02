---
title: "ocpasswd(8)"
name: "ocpasswd"
section: "8"
letter: "o"
url: "/docs/linux/man/8-ocpasswd/"
description: "ocpasswd – OpenConnect server password utility"
---

<p><b>ocpasswd</b> - OpenConnect server password utility</p> <h2>SYNOPSIS</h2>
<pre><code>ocpasswd [ -flag [value] | --option-name[[=| ]value] ]... username</code></pre><h2>DESCRIPTION</h2>
<p>This program is openconnect password (ocpasswd) utility. It allows the generation and handling of a 'plain' password file used by ocserv.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c, --passwd</b>=<i>FILE</i></dt> 
<dd>Specify the password file to use. Only useful when not using the default location. The default is <i>/etc/ocserv/ocpasswd</i>.</dd> 
<dt><b>-g, --group</b></dt> 
<dd>Specify the user's group name. Note that groups of one character such as '*' and 'x', are ignored.</dd> 
<dt><b>-d, --delete</b></dt> 
<dd>Deletes the specified user from the password file.</dd> 
<dt><b>-l, --lock</b></dt> 
<dd>Prevents the specified user from logging in by locking its password.</dd> 
<dt><b>-u, --unlock</b></dt> 
<dd>Re-enables login for the specified user by unlocking its password.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Display usage information and exit.</dd> 
<dt><b>-v, --version</b></dt> 
<dd>Output version of program and exit.</dd>
</dl> <h2>EXIT STATUS</h2>
<dl> 
<dt><b>0</b></dt> 
<dd>Successful program execution.</dd> 
<dt><b>1</b></dt> 
<dd>The operation failed or the command syntax was not valid.</dd>
</dl> <h2>FILES</h2>
<p>The password format of ocpasswd is as follows.</p>
<dl> 
 
<dd> <pre>username:groupname:encoded-password</pre> </dd> 
 

</dl>
<p>The <a href="/docs/linux/man/3-crypt/">crypt</a>(3) encoding is used for the encoded-password.</p> <h2>EXAMPLES</h2> <h3>Adding a user</h3>
<pre>$ ocpasswd -c ocpasswd my_username</pre> <h3>Locking a user</h3>
<pre>$ ocpasswd -c ocpasswd -l my_username</pre> <h3>Unlocking a user</h3>
<pre>$ ocpasswd -c ocpasswd -u my_username</pre> <h2>AUTHORS</h2>
<p>Written by Nikos Mavrogiannopoulos. Many people have contributed to it.</p> <h2>REPORTING BUGS</h2>
<p>Issue tracker: https://gitlab.com/openconnect/ocserv/-/issues</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2013-2024 Nikos Mavrogiannopoulos and others, all rights reserved. This program is released under the terms of the GNU General Public License, version 2.</p> <h2>SEE ALSO</h2>
<p>ocserv(8), occtl(8)</p>
