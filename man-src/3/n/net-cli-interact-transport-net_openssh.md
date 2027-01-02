---
title: "Net::CLI::Interact::Transport::Net_OpenSSH(3)"
name: "net-cli-interact-transport-net_openssh"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-cli-interact-transport-net_openssh/"
description: "Net::CLI::Interact::Transport::Net_OpenSSH – Net::OpenSSH based CLI connection"
---

<p>Net::CLI::Interact::Transport::Net_OpenSSH – Net::OpenSSH based CLI connection</p> <h2>DESCRIPTION</h2>
<p>This module provides a wrapped instance of a Net::OpenSSH SSH client object for use by Net::CLI::Interact.</p>
<p>This allows one to combine the capability of Net::CLI::Interact to talk to remote servers for which Net::OpenSSH one-command-per-session approach is not well suited (i.e. network equipment running custom administration shells) and still use the capability of Net::OpenSSH to run several sessions over one single SSH connection, including accessing SCP and SFTP services.</p>
<p>Note that this transport is not supported on Windows as Net::OpenSSH is not supported there either.</p> <h2>INTERFACE</h2> <h3>app_and_runtime_options</h3>
<p>Based on the &quot;connect_options&quot; hash provided to Net::CLI::Interact on construction, selects and formats the command and arguments required to run the SSH session over the Net::OpenSSH connection.</p>
<p>Under the hood, this method just wraps Net::OpenSSH &quot;make_remote_command&quot; method.</p>
<p>Supported attributes:</p>
<dl> 
<dt>master</dt> 
<dd>Reference to the Net::OpenSSH object wrapping the SSH master connection.</dd> 
<dt>opts</dt> 
<dd>Optional hash of extra options to be forwarded to Net::OpenSSH &quot;make_remote_command&quot; method.</dd> 
<dt>shell_cmd</dt> 
<dd>Remote command to start the shell. Can be a single string or an array reference. <p>The default is to pass nothing which on conforming SSH implementations starts the shell configured for the user.</p> <p>Examples:</p>  <pre>  # interact with default user shell:
  $s-&gt;new({
     # ...other parameters to new()...
     connect_options =&gt; { master =&gt; $ssh },
  });
  # interact with csh:
  $s-&gt;new({
     # ...other parameters to new()...
     connect_options =&gt; {
         master =&gt; $ssh,
         shell_cmd =&gt; ['csh', '-i'],
     },
  });
    </pre> </dd> 
<dt>reap</dt> 
<dd>Only used on Unix platforms, this installs a signal handler which attempts to reap the &quot;ssh&quot; child process. Pass a true value to enable this feature only if you notice zombie processes are being left behind after use.</dd>
</dl> <h2>COMPOSITION</h2>
<p>See the following for further interface details:</p>
<dl> 
<dt>•</dt> 
<dd>Net::CLI::Interact::Transport::Base</dd>
</dl> <h2>AUTHORS</h2>
<p>Oliver Gorwits &lt;oliver@cpan.org&gt; Salvador Fandiño &lt;sfandino@yahoo.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Oliver Gorwits. This software is copyright (c) 2014 by Salvador Fandiño.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
