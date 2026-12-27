---
title: "Net::Netrc(3)"
name: "net-netrc"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-netrc/"
description: "Net::Netrc – OO interface to users netrc file"
---

<p>Net::Netrc – OO interface to users netrc file</p> <h2>SYNOPSIS</h2>
<pre><code>    use Net::Netrc;
    $mach = Net::Netrc-&gt;lookup('some.machine');
    $login = $mach-&gt;login;
    ($login, $password, $account) = $mach-&gt;lpa;</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Net::Netrc&quot; is a class implementing a simple interface to the .netrc file used as by the ftp program.</p>
<p>&quot;Net::Netrc&quot; also implements security checks just like the ftp program, these checks are, first that the .netrc file must be owned by the user and second the ownership permissions should be such that only the owner has read and write access. If these conditions are not met then a warning is output and the .netrc file is not read.</p> <h3>The <i>.netrc</i> File</h3>
<p>The .netrc file contains login and initialization information used by the auto-login process. It resides in the user's home directory. The following tokens are recognized; they may be separated by spaces, tabs, or new-lines:</p>
<dl> 
<dt>machine name</dt> 
<dd>Identify a remote machine name. The auto-login process searches the .netrc file for a machine token that matches the remote machine specified. Once a match is made, the subsequent .netrc tokens are processed, stopping when the end of file is reached or an- other machine or a default token is encountered.</dd> 
<dt>default</dt> 
<dd>This is the same as machine name except that default matches any name. There can be only one default token, and it must be after all machine tokens. This is normally used as:  <pre>    default login anonymous password user@site
    </pre> <p>thereby giving the user automatic anonymous login to machines not specified in .netrc.</p> </dd> 
<dt>login name</dt> 
<dd>Identify a user on the remote machine. If this token is present, the auto-login process will initiate a login using the specified name.</dd> 
<dt>password string</dt> 
<dd>Supply a password. If this token is present, the auto-login process will supply the specified string if the remote server requires a password as part of the login process.</dd> 
<dt>account string</dt> 
<dd>Supply an additional account password. If this token is present, the auto-login process will supply the specified string if the remote server requires an additional account password.</dd> 
<dt>macdef name</dt> 
<dd>Define a macro. &quot;Net::Netrc&quot; only parses this field to be compatible with <i>ftp</i>.</dd>
</dl> <h3>Class Methods</h3>
<p>The constructor for a &quot;Net::Netrc&quot; object is not called new as it does not really create a new object. But instead is called &quot;lookup&quot; as this is essentially what it does.</p>
<dl> 
<dt>&quot;lookup($machine[, $login])&quot;</dt> 
<dd>Lookup and return a reference to the entry for $machine. If $login is given then the entry returned will have the given login. If $login is not given then the first entry in the .netrc file for $machine will be returned. <p>If a matching entry cannot be found, and a default entry exists, then a reference to the default entry is returned.</p> <p>If there is no matching entry found and there is no default defined, or no .netrc file is found, then &quot;undef&quot; is returned.</p> </dd>
</dl> <h3>Object Methods</h3>
<dl> 
<dt>login()</dt> 
<dd>Return the login id for the netrc entry</dd> 
<dt>password()</dt> 
<dd>Return the password for the netrc entry</dd> 
<dt>account()</dt> 
<dd>Return the account information for the netrc entry</dd> 
<dt>lpa()</dt> 
<dd>Return a list of login, password and account information for the netrc entry</dd>
</dl> <h2>EXPORTS</h2>
<p><i>None</i>.</p> <h2>KNOWN BUGS</h2>
<p>See &lt;https://rt.cpan.org/Dist/Display.html?Status=Active&amp;Queue=libnet&gt;.</p> <h2>SEE ALSO</h2>
<p>Net::Cmd.</p> <h2>AUTHOR</h2>
<p>Graham Barr &lt;gbarr@pobox.com &lt;mailto:gbarr@pobox.com&gt;&gt;.</p>
<p>Steve Hay &lt;shay@cpan.org &lt;mailto:shay@cpan.org&gt;&gt; is now maintaining libnet as of version 1.22_02.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1995-1998 Graham Barr. All rights reserved.</p>
<p>Copyright (C) 2013-2014, 2020 Steve Hay. All rights reserved.</p> <h2>LICENCE</h2>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself, i.e. under the terms of either the GNU General Public License or the Artistic License, as specified in the <i>LICENCE</i> file.</p> <h2>VERSION</h2>
<p>Version 3.15</p> <h2>DATE</h2>
<p>20 March 2023</p> <h2>HISTORY</h2>
<p>See the <i>Changes</i> file.</p>
