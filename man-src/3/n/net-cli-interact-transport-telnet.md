---
title: "Net::CLI::Interact::Transport::Telnet(3)"
name: "net-cli-interact-transport-telnet"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-cli-interact-transport-telnet/"
description: "Net::CLI::Interact::Transport::Telnet – TELNET based CLI connection"
---

<p>Net::CLI::Interact::Transport::Telnet – TELNET based CLI connection</p> <h2>DESCRIPTION</h2>
<p>This module provides a wrapped instance of a TELNET client for use by Net::CLI::Interact.</p> <h2>INTERFACE</h2> <h3>app</h3>
<p>On Windows platforms you <b>must</b> download the &quot;plink.exe&quot; program, and pass its location to the library in this parameter. On other platforms, this defaults to &quot;telnet&quot;.</p> <h3>runtime_options</h3>
<p>Based on the &quot;connect_options&quot; hash provided to Net::CLI::Interact on construction, selects and formats parameters to provide to &quot;app&quot; on the command line. Supported attributes:</p>
<dl> 
<dt>host (required)</dt> 
<dd>Host name or IP address of the host to which the TELNET application is to connect.</dd> 
<dt>port</dt> 
<dd>Port number on the host which is listening for the TELNET connection. Defaults to 23.</dd> 
<dt>opts</dt> 
<dd>If you want to pass any other options to the Telnet application, then use this option, which should be an array reference. <p>On Windows platforms, each item on the list will be passed to the &quot;plink.exe&quot; application, separated by a single space character. On Unix platforms, if depends whether you have IO::Pty installed (which in turn depends on a compiler). Typically, the Net::Telnet library is used for TELNET connections, so the list can be any options taken by its &quot;new()&quot; constructor. Otherwise the local &quot;telnet&quot; application is used.</p> </dd> 
<dt>reap</dt> 
<dd>Only used on Unix platforms, this installs a signal handler which attempts to reap the &quot;ssh&quot; child process. Pass a true value to enable this feature only if you notice zombie processes are being left behind after use.</dd>
</dl> <h2>COMPOSITION</h2>
<p>See the following for further interface details:</p>
<dl> 
<dt>•</dt> 
<dd>Net::CLI::Interact::Transport::Base</dd>
</dl>
