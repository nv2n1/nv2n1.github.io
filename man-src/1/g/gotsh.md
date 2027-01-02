---
title: "gotsh(1)"
name: "gotsh"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gotsh/"
description: "gotsh – Game of Trees Shell"
---

<p><code>gotsh</code> – Game of Trees Shell</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>gotsh <code>-c</code> ‘<code>git-receive-pack</code> <var>repository-path</var>’</code></td> <td></td> </tr>
</table><table> <tr> <td><code>gotsh <code>-c</code> ‘<code>git-upload-pack</code> <var>repository-path</var>’</code></td> <td></td> </tr>
</table><table> <tr> <td><code>gotsh <code>-c</code> ‘<code>weblogin</code> [<var>hostname</var>]’</code></td> <td></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>gotsh</code> is the network-facing interface to gotd(8). It implements the server-side part of the Git network protocol used by <a href="/docs/linux/man/1-git/">git</a>(1) and got(1).</p>
<p><code>gotsh</code> is not an interactive shell. <code>gotsh</code> is intended to be configured as the login shell of Git repository user accounts on servers running gotd(8). If users require a different login shell, <code>gotsh</code> can be installed in the command search path under the names <code>git-receive-pack</code> and <code>git-upload-pack</code>, or gitwrapper(1) can be used to select the appropriate command to run automatically.</p>
<p>The users can then interact with gotd(8) over the network. When users invoke commands such as <code>got send</code> and <code>got fetch</code> on client machines, got(1) will connect to the server with <a href="/docs/linux/man/1-ssh/">ssh</a>(1). <code>gotsh</code> will facilitate communication between gotd(8) running on the server machine and the got(1) or <a href="/docs/linux/man/1-git/">git</a>(1) program running on the client machine.</p>
<p>Users running <code>gotsh</code> should not have access to Git repositories by means other than accessing the unix socket of gotd(8) via <code>gotsh</code>.</p>
<p>The <code>weblogin</code> command provides user authentication for gotwebd(8). <code>gotsh</code> will connect to gotwebd(8) and obtain a login URL which allows browsing private repositories the user has been granted read access to in gotwebd.conf(5). If multiple servers are declared in gotwebd.conf(5) the <var>hostname</var> parameter is required and indicates the desired virtual host to use in the URL. If no <var>hostname</var> is specified and only one server is declared in gotwebd.conf(5) then the name of this server will be used in the URL.</p>
<p>It is recommended to restrict <a href="/docs/linux/man/1-ssh/">ssh</a>(1) features available to users of <code>gotsh</code>. See the EXAMPLES section for details.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><code>GOTD_UNIX_SOCKET</code></dt> 
<dd>Set the path to the unix socket which gotd(8) is listening on. If not specified, the default path /var/run/gotd.sock will be used.</dd>
</dl> <h2>EXAMPLES</h2>
<p><a href="/docs/linux/man/5-sshd_config/">sshd_config</a>(5) directives such as the following are recommended to protect the server machine and any systems reachable from it, especially if anonymous users are allowed to connect:</p> <pre>Match User developer
    DisableForwarding yes
    PermitTTY no</pre> <p>It can be convenient to add all relevant users to a common group, such as “developers”, and then use this group as the Match criteria:</p> <pre>Match Group developers
    DisableForwarding yes
    PermitTTY no</pre> <p>Anonymous users can be given public read-only access by using a gotd.conf(5) access rule such as the following:</p> <pre>repository &quot;public&quot; {
	path &quot;/var/git/public.git&quot;
	permit ro anonymous
}</pre> <p>The anonymous user account should have a publicly known password, or can be set up with an empty password in which case the user's <a href="/docs/linux/man/8-vipw/">vipw</a>(8) entry would look similar to this example:</p> <pre>anonymous::1002:1002::0:0:Anonymous:/home/anonymous:/usr/local/bin/gotsh</pre> <p>Use of an empty password must be explicitly allowed in <a href="/docs/linux/man/5-sshd_config/">sshd_config</a>(5):</p> <pre>Match User anonymous
    PasswordAuthentication yes
    PermitEmptyPasswords yes
    DisableForwarding yes
    PermitTTY no</pre> <p>And to tell security(8) to ignore the empty password, set PASSWDSKIP to the following in /etc/daily.local:</p> <pre>PASSWDSKIP=&quot;anonymous:/usr/local/bin/gotsh&quot;</pre> <p>Obtain a gotwebd(8) login URL for got.example.com:</p> <pre>$ ssh got.example.com weblogin</pre> <p>If the web server at got.example.com serves virtual hosts then two hostnames must be provided. One for <a href="/docs/linux/man/1-ssh/">ssh</a>(1) to connect to, and another to identify the virtual host served by gotwebd(8):</p> <pre>$ ssh got.example.com weblogin got.example.com</pre> <p>In practice both hostnames will often be the same, but this is not guaranteed. There is no reliable way determine the desired virtual host automatically. An <a href="/docs/linux/man/5-ssh_config/">ssh_config</a>(5) entry like the following can save some typing:</p> <pre>Host weblogin
	Hostname got.example.com
	RemoteCommand weblogin %h</pre> <p>The following command is now equivalent to the above:</p> <pre>$ ssh weblogin</pre> <h2>SEE ALSO</h2>
<p>gitwrapper(1), got(1), <a href="/docs/linux/man/1-ssh/">ssh</a>(1), gotd.conf(5), gotwebd.conf(5), <a href="/docs/linux/man/5-sshd_config/">sshd_config</a>(5), gotd(8), gotwebd(8), security(8)</p> <h2>AUTHORS</h2>
<p>Stefan Sperling &lt;<a href="mailto:stsp@openbsd.org">stsp@openbsd.org</a>&gt;</p>
