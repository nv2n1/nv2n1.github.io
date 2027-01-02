---
title: "Net::CLI::Interact::Transport::Serial(3)"
name: "net-cli-interact-transport-serial"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-cli-interact-transport-serial/"
description: "Net::CLI::Interact::Transport::Serial – Serial-line based CLI connection"
---

<p>Net::CLI::Interact::Transport::Serial – Serial-line based CLI connection</p> <h2>DESCRIPTION</h2>
<p>This module provides a wrapped instance of a Serial-line client for use by Net::CLI::Interact.</p> <h2>INTERFACE</h2> <h3>app</h3>
<p>On Windows platforms you <b>must</b> download the &quot;plink.exe&quot; program, and pass its location to the library in this parameter. On other platforms, this defaults to &quot;cu&quot;, which again you <b>must</b> download and install.</p> <h3>runtime_options</h3>
<p>Based on the &quot;connect_options&quot; hash provided to Net::CLI::Interact on construction, selects and formats parameters to provide to &quot;app&quot; on the command line. Supported attributes:</p>
<p><b>FIXME:</b> on Windows platforms, only the device attribute is supported.</p>
<dl> 
<dt>device (required)</dt> 
<dd>Name of the device providing access to the Serial-line (e.g. &quot;/dev/ttyUSB0&quot; or &quot;COM5&quot;.</dd> 
<dt>parity</dt> 
<dd>You have a choice of &quot;even&quot;, &quot;odd&quot; or &quot;none&quot; for the parity used in serial communication. The default is &quot;none&quot;.</dd> 
<dt>nostop</dt> 
<dd>You can control whether to use &quot;XON/XOFF&quot; handling for the serial communication. The default is to disable this, so to enable it pass any True value.</dd> 
<dt>speed</dt> 
<dd>You can set the speed (or <i>baud rate</i>) of the serial line by passing a value to this named parameter. The default is 9600.</dd> 
<dt>opts</dt> 
<dd>If you want to pass any other options to the application, then use this option, which should be an array reference. Each item in the list will be passed to the application, separated by a single space character.</dd> 
<dt>reap</dt> 
<dd>Only used on Unix platforms, this installs a signal handler which attempts to reap the child process. Pass a true value to enable this feature only if you notice zombie processes are being left behind after use.</dd>
</dl> <h2>COMPOSITION</h2>
<p>See the following for further interface details:</p>
<dl> 
<dt>•</dt> 
<dd>Net::CLI::Interact::Transport::Base</dd>
</dl>
