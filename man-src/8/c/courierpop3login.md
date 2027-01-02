---
title: "courierpop3login(8)"
name: "courierpop3login"
section: "8"
letter: "c"
url: "/docs/linux/man/8-courierpop3login/"
description: "courierpop3d – The Courier POP3 server"
---

<p>courierpop3d – The Courier POP3 server</p> <h2>SYNOPSIS</h2>
<pre><code>/usr/sbin/couriertcpd {-nodnslookup} {-stderr=syslog} {110} {/usr/lib/courier/courier/courierpop3login} [modules...] {/usr/lib/courier/courier/courierpop3d} {./Maildir}</code></pre><h2>DESCRIPTION</h2>
<p>This is a simple POP3 server for Maildirs.</p>

<p><br/>
<b>Note</b>
</p><p>The <b>couriertcpd</b>, <b>courierpop3login</b>, and <b>courierpop3d</b> modules may be installed elsewhere than indicated here.</p>
 <p><b>courierpop3login</b> is usually started by <b>couriertcpd</b>. It already expects that a POP3 client is connected to standard input and output, presumably via a network socket. <b>courierpop3login</b> reads the POP3 userid and password, then runs the authentication modules. The remaining arguments are passed along as arguments to modules.</p>
<p>modules is one or more authentication modules (see the <b></b><b>authlib</b>(3)[1] manual page).</p>
<p>Each authentication modules runs the program specified by its first argument, allowing the authentication modules to be chained. The last program in the chain is <b>courierpop3d</b> , which provides the actual POP3 service. In accordance with the authentication protocol, as described in <b></b><b>authlib</b>(3)[1] <b>courierpop3d</b> reads file descriptor 3 to see if the userid/password has been succesfully validated. If not, <b>courierpop3d</b> terminates.</p>
<p>Otherwise, <b>courierpop3d</b> expects to be already running under the appropriate user and group id, with its current directory set to the account's home directory.</p>
<p>The first order of business is to find the account's Maildir. If the environment variable <b>MAILDIR</b> is set, that's where we go. That should be the pathname to the account's Maildir. The environment variable <b>MAILDIR</b> may be set by the authentication module. If <b>MAILDIR</b> is not set, <b>courierpop3d</b> uses its first argument. Usually, the default maildir is $HOME/Maildir, therefore the first argument to <b>courierpop3d</b> is &quot;./Maildir&quot;.</p> <h2>SEE ALSO</h2>
<p><b></b><b>authlib</b>(3)[2], <b></b><b><a href="/docs/linux/man/8-userdb/">userdb</a></b>(8)[3].</p> <h2>AUTHOR</h2>
<p><b>Sam Varshavchik</b></p>
<p>Author</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd><b>authlib</b>(3)</dd>
</dl>
<p>https://www.courier-mta.org/authlib.html</p>
<dl> 
<dt> 2.</dt> 
<dd><b>authlib</b>(3)</dd>
</dl>
<p>https://www.courier-mta.org/authlib/authlib.html</p>
<dl> 
<dt> 3.</dt> 
<dd><b><a href="/docs/linux/man/8-userdb/">userdb</a></b>(8)</dd>
</dl>
<p>https://www.courier-mta.org/authlib/userdb.html</p>
