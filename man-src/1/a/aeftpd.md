---
title: "aeftpd(1)"
name: "aeftpd"
section: "1"
letter: "a"
url: "/docs/linux/man/1-aeftpd/"
description: "aeftpd – FTP Server"
---

<p>aeftpd – FTP Server</p> <h2>VERSION</h2>
<p>version 0.20</p> <h2>SYNOPSIS</h2>
<pre><code> % aeftpd [ --port port ]
          [ --hostname hostname ]
          [ --inet ]
          [ --stderr path ]
          [ --context context ]
          [ --chroot ]
            --pam service |
            --cred user:pass |
            --cred random |
            --auth class [ --auth key=val ]
          [ --verbose ]
 % aeftpd --version
 % aeftpd --help</code></pre><h2>DESCRIPTION</h2>
<p>This program starts an FTP daemon using the perl library AnyEvent::FTP::Server.</p> <h2>OPTIONS</h2> <h3>--port <i>port</i></h3>
<p>The TCP port to listen to.</p> <h3>--hostname <i>hostname</i></h3>
<p>The hostname or IP address to listen on.</p> <h3>--inet</h3>
<p>Run in inet mode. By default &quot;aeftpd&quot; runs as a single process in standalone mode. By using this option you can run &quot;aeftp&quot; from &quot;inetd&quot;, &quot;xinetd&quot; or similar daemon. Here is a line for /etc/inetd.conf which was tested on Debian Wheezy, and may work for you if your operating system supports PAM and you have Authen::Simple::PAM installed.</p>

<pre> ftp stream tcp nowait root /usr/sbin/tcpd aeftpd --inet --stderr /tmp/aeftp.log --pam login
</pre> <h3>--stderr <i>path</i></h3>
<p>Redirect stderr from the daemon to the file specified by the given path</p> <h3>--chroot</h3>
<p>Use &quot;chroot&quot; to restrict the user to only his home directory once he has logged in. This option requires the &quot;chroot&quot; function, which is supported by Perl on most UNIX and UNIX like operating systems.</p> <h3>--cred [ <i>user</i>:<i>pass</i> | random ]</h3>
<p>Allow authentication with the given username and password. If you specify &quot;random&quot; then a randomly generated username and password will be used.</p> <h3>--auth <i>class</i></h3>
<p>Specify a Authen::Simple class to use for authentication. You should NOT include the Authen::Simple prefix when specifying the class (that is use &quot;PAM&quot; instead of &quot;Authen::Simple::PAM&quot;).</p> <h3>--auth <i>key</i>=<i>val</i></h3>
<p>Specify an argument to pass into the chosen Authen::Simple object.</p> <h3>--pam <i>service</i></h3>
<p>Use PAM for authentication. This option is simply a shortcut. This:</p>

<pre> % aeftpd --pam login
</pre>
<p>is the same as</p>

<pre> % aeftpd --auth PAM --auth service=login
</pre> <h3>--verbose</h3>
<p>Print all FTP commands and their responses to stderr.</p> <h3>--context <i>context</i></h3>
<p>Set the default context. The default is FSRW.</p> <h3>--version</h3>
<p>Print out the AnyEvent::FTP version to stdout and exit.</p> <h3>--help</h3>
<p>Display the usage for this command.</p> <h2>AUTHOR</h2>
<p>Author: Graham Ollis &lt;plicease@cpan.org&gt;</p>
<p>Contributors:</p>
<p>Ryo Okamoto</p>
<p>Shlomi Fish</p>
<p>José Joaquín Atria</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017-2022 by Graham Ollis.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
