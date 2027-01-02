---
title: "Net::CLI::Interact::Transport::SSH(3)"
name: "net-cli-interact-transport-ssh"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-cli-interact-transport-ssh/"
description: "Net::CLI::Interact::Transport::SSH – SSH based CLI connection"
---

<p>Net::CLI::Interact::Transport::SSH – SSH based CLI connection</p> <h2>DESCRIPTION</h2>
<p>This module provides a wrapped instance of an SSH client for use by Net::CLI::Interact.</p> <h2>INTERFACE</h2> <h3>app</h3>
<p>On Windows platforms you <b>must</b> download the &quot;plink.exe&quot; program, and pass its location to the library in this parameter. On other platforms, this defaults to &quot;ssh&quot; (openssh).</p> <h3>runtime_options</h3>
<p>Based on the &quot;connect_options&quot; hash provided to Net::CLI::Interact on construction, selects and formats parameters to provide to &quot;app&quot; on the command line. Supported attributes:</p>
<dl> 
<dt>host (required)</dt> 
<dd>Host name or IP address of the host to which the SSH application is to connect. Alternatively you can pass a value of the form &quot;user@host&quot;, but it's probably better to use the separate &quot;username&quot; parameter instead.</dd> 
<dt>username</dt> 
<dd>Optionally pass in the username for the SSH connection, otherwise the SSH client defaults to the current user's username. When using this option, you should obviously <i>only</i> pass the host name to &quot;host&quot;.</dd> 
<dt>ignore_host_checks</dt> 
<dd>Under normal interactive use &quot;openssh&quot; tracks the identity of connected hosts and verifies these identities upon each connection. In automation this behaviour can be irritating because it is interactive. <p>This option, enabled by default, causes &quot;openssh&quot; to skip or ignore this host identity verification. This means the default setting is less secure, but also less likely to trip you up. It is equivalent to the following:</p>  <pre> StrictHostKeyChecking=no
 UserKnownHostsFile=/dev/null
 CheckHostIP=no
    </pre> <p>Pass a false value to this option to disable the above and return &quot;openssh&quot; to its default configured settings.</p> </dd> 
<dt>opts</dt> 
<dd>If you want to pass any other options to openssh on its command line, then use this option, which should be an array reference. Each item in the list will be passed to &quot;openssh&quot;, separated by a single space character. For example:  <pre> $s-&gt;new({
     # ...other parameters to new()...
     connect_options =&gt; {
         opts =&gt; [
             '-p', '222',            # connect to non-standard port on remote host
             '-o', 'CheckHostIP=no', # don't check host IP in known_hosts file
         ],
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
</dl>
