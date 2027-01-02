---
title: "netrc-ssl(5)"
name: "netrc-ssl"
section: "5"
letter: "n"
url: "/docs/linux/man/5-netrc-ssl/"
description: "netrc – user configuration for ftp"
---

<p><code>netrc</code> – user configuration for ftp</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>~/.netrc</code></td> <td></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>This file contains configuration and autologin information for the File Transfer Protocol client <a href="/docs/linux/man/1-ftp/">ftp</a>(1).</p>
<p>The .netrc file contains login and initialization information used by the auto-login process. It resides in the user's home directory. The following tokens are recognized; they may be separated by spaces, tabs, or new-lines:</p>
<dl> 
<dt><code>machine</code> <var>name</var></dt> 
<dd>Identify a remote machine <var>name</var>. The auto-login process searches the .netrc file for a <code>machine</code> token that matches the remote machine specified on the <code>ftp</code> command line or as an <code>open</code> command argument. Once a match is made, the subsequent .netrc tokens are processed, stopping when the end of file is reached or another <code>machine</code> or a <code>default</code> token is encountered.</dd> 
<dt><code>default</code></dt> 
<dd>This is the same as <code>machine</code> <var>name</var> except that <code>default</code> matches any name. There can be only one <code>default</code> token, and it must be after all <code>machine</code> tokens. This is normally used as:  <p><code>default login anonymous password user@site</code></p> <p>thereby giving the user <var>automatic</var> anonymous ftp login to machines not specified in .netrc. This can be overridden by using the <code>-n</code> flag to disable auto-login.</p> </dd> 
<dt><code>login</code> <var>name</var></dt> 
<dd>Identify a user on the remote machine. If this token is present, the auto-login process will initiate a login using the specified <var>name</var>.</dd> 
<dt><code>password</code> <var>string</var></dt> 
<dd>Supply a password. If this token is present, the auto-login process will supply the specified string if the remote server requires a password as part of the login process. Note that if this token is present in the .netrc file for any user other than <var>anonymous</var>, <code>ftp</code> will abort the auto-login process if the .netrc is readable by anyone besides the user.</dd> 
<dt><code>account</code> <var>string</var></dt> 
<dd>Supply an additional account password. If this token is present, the auto-login process will supply the specified string if the remote server requires an additional account password, or the auto-login process will initiate an <code>ACCT</code> command if it does not.</dd> 
<dt><code>macdef</code> <var>name</var></dt> 
<dd>Define a macro. This token functions like the <code>ftp</code> <code>macdef</code> command functions. A macro is defined with the specified name; its contents begin with the next .netrc line and continue until a null line (consecutive new-line characters) is encountered. If a macro named <code>init</code> is defined, it is automatically executed as the last step in the auto-login process.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-ftp/">ftp</a>(1), ftpd(8)</p>
