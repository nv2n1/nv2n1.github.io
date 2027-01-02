---
title: "Net::OpenSSH::Compat::SSH(3)"
name: "net-openssh-compat-ssh"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-openssh-compat-ssh/"
description: "Net::OpenSSH::Compat::SSH – Net::OpenSSH adapter for Net::SSH API compatibility"
---

<p>Net::OpenSSH::Compat::SSH – Net::OpenSSH adapter for Net::SSH API compatibility</p> <h2>SYNOPSIS</h2>
<pre><code>  use Net::OpenSSH::ConnectionCache; # for speed bost
  use Net::OpenSSH::Compat qw(Net::SSH);
  use Net::SSH qw(ssh ssh_cmd sshopen3);
  my $out = ssh_cmd('username@host', $command);
  sshopen2('user@hostname', $reader, $writer, $command);
  sshopen3('user@hostname', $writer, $reader, $error, $command);</code></pre><h2>DESCRIPTION</h2>
<p>This module implements Net::SSH API on top of Net::OpenSSH.</p>
<p>After the module is loaded as follows:</p>

<pre>  use Net::OpenSSH::Compat 'Net::SSH';
</pre>
<p>or from the command line:</p>

<pre>  $ perl -MNet::OpenSSH::Compat=Net::SSH script.pl
</pre>
<p>it will supplant Net::SSH module as if it was installed on the machine and use Net::OpenSSH under the hood to handle SSH operations.</p>
<p>Most programs using Net::SSH should continue to work without any change.</p>
<p>It can be used together with Net::OpenSSH::ConnectionCache usually for a big speed boost.</p>
