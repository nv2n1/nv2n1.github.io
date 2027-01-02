---
title: "bbstored.conf(5)"
name: "bbstored-conf"
section: "5"
letter: "b"
url: "/docs/linux/man/5-bbstored-conf/"
description: "bbstored.conf – Box Backup store daemon configuration file"
---

<p>bbstored.conf – Box Backup store daemon configuration file</p> <h2>SYNOPSIS</h2>
<pre><code>/etc/box/bbstored.conf</code></pre><h2>DESCRIPTION</h2>
<p>The following configuration options are valid:</p>
<p><i>RaidFileConf</i></p>
<p>Specifies the path to the <b>raidfile.conf</b>(5). This is normally <i>/etc/box/raidfile.conf</i>.</p>
<p><i>AccountDatabase</i></p>
<p>Specifies the path to the account database created by <b>bbstoreaccounts</b>(8). This is usually <i>/etc/box/bbstored/accounts.txt</i>.</p>
<p><i>ExtendedLogging</i></p>
<p>Specifies whether extended logging should be enabled to show what commands are being received from clients.</p>
<p><i>TimeBetweenHousekeeping</i></p>
<p>How long between scanning for files which need deleting.</p>
<p><i>Server</i></p>
<p>These options relate to the actual daemon..PP <i>PidFile</i></p><p>The location of the pidfile, where the daemon's process ID is kept.</p>
<p><i>User</i></p>
<p>The user to run as.</p>
<p><i>ListenAddresses</i></p>
<p>The interface addresses to listen on. Hostnames may be used instead of IP addresses. The format is: <b>inet:hostname</b> or <b>inet:10.0.0.1</b>.</p>
<p><i>CertificateFile</i></p>
<p>The path to the server's public certificate.</p>
<p><i>PrivateKeyFile</i></p>
<p>The path to the server's private key. This should only be readable by root and/or the <b>User</b>.</p>
<p><i>TrustedCAsFile</i></p>
<p>The Certificate Authority created by <b>bbstored-certs</b>(8).</p> <h2>EXAMPLES</h2>
<p>The following is an example bbstored.conf:</p>
 <pre>RaidFileConf = /etc/box/raidfile.conf
AccountDatabase = /etc/box/bbstored/accounts.txt
TimeBetweenHousekeeping = 900
Server
{
  PidFile = /var/run/bbstored.pid
  User = _bbstored
  ListenAddresses = inet:server.example.com
  CertificateFile = /etc/box/bbstored/server.example.com-cert.pem
  PrivateKeyFile = /etc/box/bbstored/server.example.com-key.pem
  TrustedCAsFile = /etc/box/bbstored/clientCA.pem
}</pre> <h2>FILES</h2>
<p><i>/etc/box/bbstored.conf</i></p> <h2>SEE ALSO</h2>
<p><b>bbstored</b>(8), <b>bbstored-config</b>(8), <b>raidfile-config</b>(8)</p> <h2>AUTHORS</h2>
<p>Ben Summers</p>
<p>Per Thomsen</p>
<p>James O'Gorman</p>
