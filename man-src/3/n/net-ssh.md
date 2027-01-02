---
title: "Net::SSH(3)"
name: "net-ssh"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-ssh/"
description: "Net::SSH – Perl extension for secure shell"
---

<p>Net::SSH – Perl extension for secure shell</p> <h2>SYNOPSIS</h2>
<pre><code>  use Net::SSH qw(ssh ssh_cmd issh sshopen2 sshopen3);
  ssh('user@hostname', $command);
  issh('user@hostname', $command);
  ssh_cmd('user@hostname', $command);
  ssh_cmd( {
    user =&gt; 'user',
    host =&gt; 'host.name',
    command =&gt; 'command',
    args =&gt; [ '-arg1', '-arg2' ],
    stdin_string =&gt; "string\n",
  } );
  sshopen2('user@hostname', $reader, $writer, $command);
  sshopen3('user@hostname', $writer, $reader, $error, $command);</code></pre><h2>DESCRIPTION</h2>
<p>Simple wrappers around ssh commands.</p>
<p>For an all-perl implementation that does not require the system <b>ssh</b> command, see Net::SSH::Perl instead.</p> <h2>SUBROUTINES</h2>
<dl> 
<dt>ssh [USER@]HOST, COMMAND [, ARGS ... ]</dt> 
<dd>Calls ssh in batch mode.</dd> 
<dt>issh [USER@]HOST, COMMAND [, ARGS ... ]</dt> 
<dd>Prints the ssh command to be executed, waits for the user to confirm, and (optionally) executes the command.</dd> 
<dt>ssh_cmd [USER@]HOST, COMMAND [, ARGS ... ]</dt> 
 
<dt>ssh_cmd OPTIONS_HASHREF</dt> 
<dd>Calls ssh in batch mode. Throws a fatal error if data occurs on the command's STDERR. Returns any data from the command's STDOUT. <p>If using the hashref-style of passing arguments, possible keys are:</p>  <pre>  user (optional)
  host (required)
  command (required)
  args (optional, arrayref)
  stdin_string (optional) - written to the command's STDIN
    </pre> </dd> 
<dt>sshopen2 [USER@]HOST, READER, WRITER, COMMAND [, ARGS ... ]</dt> 
<dd>Connects the supplied filehandles to the ssh process (in batch mode).</dd> 
<dt>sshopen3 HOST, WRITER, READER, ERROR, COMMAND [, ARGS ... ]</dt> 
<dd>Connects the supplied filehandles to the ssh process (in batch mode).</dd>
</dl> <h2>EXAMPLE</h2>
<pre>  use Net::SSH qw(sshopen2);
  use strict;
  my $user = &quot;username&quot;;
  my $host = &quot;hostname&quot;;
  my $cmd = &quot;command&quot;;
  sshopen2(&quot;$user\@$host&quot;, *READER, *WRITER, &quot;$cmd&quot;) || die &quot;ssh: $!&quot;;
  while (&lt;READER&gt;) {
      chomp();
      print &quot;$_\n&quot;;
  }
  close(READER);
  close(WRITER);
</pre> <h2>FREQUENTLY ASKED QUESTIONS</h2>
<p>Q: How do you supply a password to connect with ssh within a perl script using the Net::SSH module?</p>
<p>A: You don't (at least not with this module). Use RSA or DSA keys. See the <br/> quick help in the next section and the <b><a href="/docs/linux/man/1-ssh-keygen/">ssh-keygen</a></b>(1) manpage.</p>
<p>A #2: See Net::SSH::Expect instead.</p>
<p>Q: My script is &quot;leaking&quot; ssh processes.</p>
<p>A: See &quot;How do I avoid zombies on a Unix system&quot; in perlfaq8, IPC::Open2, IPC::Open3 and &quot;waitpid&quot; in perlfunc.</p> <h2>GENERATING AND USING SSH KEYS</h2>
<dl> 
<dt>1 Generate keys</dt> 
<dd>Type:  <pre>   ssh-keygen -t rsa
    </pre> <p>And do not enter a passphrase unless you wanted to be prompted for one during file copying.</p> <p>Here is what you will see:</p>  <pre>   $ ssh-keygen -t rsa
   Generating public/private rsa key pair.
   Enter file in which to save the key (/home/User/.ssh/id_rsa):
   Enter passphrase (empty for no passphrase):
   Enter same passphrase again:
   Your identification has been saved in /home/User/.ssh/id_rsa.
   Your public key has been saved in /home/User/.ssh/id_rsa.pub.
   The key fingerprint is:
   5a:cd:2b:0a:cd:d9:15:85:26:79:40:0c:55:2a:f4:23 User@JEFF-CPU
    </pre> </dd> 
<dt>2 Copy public to machines you want to upload to</dt> 
<dd>&quot;id_rsa.pub&quot; is your public key. Copy it to &quot;~/.ssh&quot; on target machine. <p>Put a copy of the public key file on each machine you want to log into. Name the copy &quot;authorized_keys&quot; (some implementations name this file &quot;authorized_keys2&quot;)</p> <p>Then type:</p>  <pre>     chmod 600 authorized_keys
    </pre> <p>Then make sure your home dir on the remote machine is not group or world writeable.</p> </dd>
</dl> <h2>AUTHORS</h2>
<p>Ivan Kohler &lt;ivan-netssh_pod@420.am&gt;</p>
<p>Assistance wanted - this module could really use a maintainer with enough time to at least review and apply more patches. Or the module should just be deprecated in favor of Net::SSH::Expect or made into an ::Any style compatibility wrapper that uses whatver implementation is available (Net::SSH2, Net::SSH::Perl or shelling out like the module does now). Please email Ivan if you are interested in helping.</p>
<p>John Harrison &lt;japh@in-ta.net&gt; contributed an example for the documentation.</p>
<p>Martin Langhoff &lt;martin@cwa.co.nz&gt; contributed the ssh_cmd command, and Jeff Finucane &lt;jeff@cmh.net&gt; updated it and took care of the 0.04 release.</p>
<p>Anthony Awtrey &lt;tony@awtrey.com&gt; contributed a fix for those still using OpenSSH v1.</p>
<p>Thanks to terrence brannon &lt;tbone@directsynergy.com&gt; for the documentation in the GENERATING AND USING SSH KEYS section.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 Ivan Kohler. Copyright (c) 2007-2008 Freeside Internet Services, Inc. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>BUGS</h2>
<p>Not OO.</p>
<p>Look at IPC::Session (also fsh, well now the native SSH &quot;master mode&quot; stuff)</p> <h2>SEE ALSO</h2>
<p>For a perl implementation that does not require the system <b>ssh</b> command, see Net::SSH::Perl instead.</p>
<p>For a wrapper version that allows you to use passwords, see Net::SSH::Expect instead.</p>
<p>For another non-forking version that uses the libssh2 library, see Net::SSH2.</p>
<p>For a way to execute remote Perl code over an ssh connection see IPC::PerlSSH.</p>
<p><b><a href="/docs/linux/man/1-ssh-keygen/">ssh-keygen</a></b>(1), <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1), IO::File, IPC::Open2, IPC::Open3</p>
