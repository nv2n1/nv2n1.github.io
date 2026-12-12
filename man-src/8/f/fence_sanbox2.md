---
title: "fence_sanbox2(8)"
name: "fence_sanbox2"
section: "8"
letter: "f"
url: "/docs/linux/man/8-fence_sanbox2/"
description: "fence_sanbox2 – Fence agent for QLogic SANBox2 FC switches"
---

<p>fence_sanbox2 &#8211; Fence agent for QLogic SANBox2 FC switches</p>
<h2>Description</h2>
<p>fence_sanbox2 is an I/O Fencing agent which can be used with QLogic SANBox2 FC switches. It logs into a SANBox2 switch via telnet and disables a specified port. Disabling the port which a machine is connected to effectively fences that machine. Lengthy telnet connections to the switch should be avoided while a GFS cluster is running because the connection will block any necessary fencing actions. fence_sanbox2 accepts options on the command line as well as from stdin. Fenced sends parameters through stdin when it execs the agent. fence_sanbox2 can be run by itself with command line options. This is useful for testing and for turning outlets on or off from scripts. </p>
<p> Vendor URL: <a rel="nofollow" href="http://www.qlogic.com">http://www.qlogic.com</a></p>
<h2>Parameters</h2>
<p><tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></p>
<dl>
<dt><code>-o, --action=&lt;action&gt;</code></dt>
<dd>Fencing Action (Default Value: disable) <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>-a, --ip=&lt;ip&gt;</code></dt>
<dd>IP Address or Hostname This parameter is always required. <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>-l, --username=&lt;name&gt;</code></dt>
<dd>Login Name This parameter is always required. <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>-p, --password=&lt;password&gt;</code></dt>
<dd>Login password or passphrase <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>-S, --password-script=&lt;script&gt;</code></dt>
<dd>Script to retrieve password <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>-c, --command-prompt=&lt;prompt&gt;</code></dt>
<dd>Force command prompt (Default Value: [&#8216; #&gt; &#8216;]) <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>-n, --plug=&lt;id&gt;</code></dt>
<dd>Physical plug number or name of virtual machine This parameter is always required. <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>-u, --ipport=&lt;port&gt;</code></dt>
<dd>TCP port to use for connection with device <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>-v, --verbose</code></dt>
<dd>Verbose mode <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>-D, --debug-file=&lt;debugfile&gt;</code></dt>
<dd>Write debug information to given file <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>-V, --version</code></dt>
<dd>Display version information and exit <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>-h, --help</code></dt>
<dd>Display help and exit <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>-C, --separator=&lt;char&gt;</code></dt>
<dd>Separator for CSV created by operation list (Default Value: ,) <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>--power-timeout</code></dt>
<dd>Test X seconds for status change after ON/OFF (Default Value: 20) <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>--shell-timeout</code></dt>
<dd>Wait X seconds for cmd prompt after issuing command (Default Value: 3) <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>--login-timeout</code></dt>
<dd>Wait X seconds for cmd prompt after login (Default Value: 5) <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>--power-wait</code></dt>
<dd>Wait X seconds after issuing ON/OFF (Default Value: 0) <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>--retry-on</code></dt>
<dd>Count of attempts to retry power on (Default Value: 1) <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>--delay</code></dt>
<dd>Wait X seconds before fencing is started (Default Value: 0) </dd>
</dl>
<h2>Actions</h2>
<p><tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></p>
<dl>
<dt><code>on </code></dt>
<dd>Power on machine. <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>off </code></dt>
<dd>Power off machine. <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>reboot </code></dt>
<dd>Reboot machine. <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>status </code></dt>
<dd>This returns the status of the plug/virtual machine. <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>list </code></dt>
<dd>List available plugs with aliases/virtual machines if there is support for more then one device. Returns N/A otherwise. <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>monitor </code></dt>
<dd>Check if fencing device is running. List available plugs/virtual machines or get status of machine (if it does not support more). <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>metadata </code></dt>
<dd>&nbsp;The operational behavior of this is not known. </dd>
</dl>
<h2>Stdin Parameters</h2>
<p><tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></p>
<dl>
<dt><code>io_fencing</code></dt>
<dd>Fencing Action (Default Value: disable) <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>ipaddr</code></dt>
<dd>IP Address or Hostname This parameter is always required. <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>login</code></dt>
<dd>Login Name This parameter is always required. <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>passwd</code></dt>
<dd>Login password or passphrase <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>passwd_script</code></dt>
<dd>Script to retrieve password <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>cmd_prompt</code></dt>
<dd>Force command prompt (Default Value: [&#8216; #&gt; &#8216;]) <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>port</code></dt>
<dd>Physical plug number or name of virtual machine This parameter is always required. <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>ipport</code></dt>
<dd>TCP port to use for connection with device <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>verbose</code></dt>
<dd>Verbose mode <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>debug</code></dt>
<dd>Write debug information to given file <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>version</code></dt>
<dd>Display version information and exit <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>help</code></dt>
<dd>Display help and exit <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>separator</code></dt>
<dd>Separator for CSV created by operation list (Default Value: ,) <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>power_timeout</code></dt>
<dd>Test X seconds for status change after ON/OFF (Default Value: 20) <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>shell_timeout</code></dt>
<dd>Wait X seconds for cmd prompt after issuing command (Default Value: 3) <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>login_timeout</code></dt>
<dd>Wait X seconds for cmd prompt after login (Default Value: 5) <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>power_wait</code></dt>
<dd>Wait X seconds after issuing ON/OFF (Default Value: 0) <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>retry_on</code></dt>
<dd>Count of attempts to retry power on (Default Value: 1) <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>delay</code></dt>
<dd>Wait X seconds before fencing is started (Default Value: 0) </dd>
</dl>
