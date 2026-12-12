---
title: "fence_ilo4_ssh(8)"
name: "fence_ilo4_ssh"
section: "8"
letter: "f"
url: "/docs/linux/man/8-fence_ilo4_ssh/"
description: "fence_ilo4_ssh – Fence agent for HP iLO over SSH fence_ilo3_ssh – Fence agent for HP iLO3 over SSH (symlink) fence_ilo4_ssh – Fence agent for HP iLO4 over SSH (symlink)"
---

<p>fence_ilo4_ssh &#8211; Fence agent for HP iLO over SSH fence_ilo3_ssh &#8211; Fence agent for HP iLO3 over SSH (symlink) fence_ilo4_ssh &#8211; Fence agent for HP iLO4 over SSH (symlink) </p>
<h2>Description</h2>
<p>fence_ilo_ssh is a fence agent that connects to iLO device. It logs into device via ssh and reboot a specified outlet. </p>
<p> fence_ilo4_ssh accepts options on the command line as well as from stdin. Fenced sends parameters through stdin when it execs the agent. fence_ilo4_ssh can be run by itself with command line options. This is useful for testing and for turning outlets on or off from scripts. </p>
<p> Vendor URL: <a rel="nofollow" href="http://www.hp.com">http://www.hp.com</a></p>
<h2>Parameters</h2>
<p><tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></p>
<dl>
<dt><code>-u, --ipport=[port]</code></dt>
<dd>TCP/UDP port to use for connection with device (Default Value: 23) <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>-a, --ip=[ip]</code></dt>
<dd>IP Address or Hostname <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>-n, --plug=[ip]</code></dt>
<dd>IP address or hostname of fencing device (together with &#8211;port-as-ip) <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>-x, --ssh</code></dt>
<dd>SSH connection <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>-c, --command-prompt=[prompt]</code></dt>
<dd>Force Python regex for command prompt (Default Value: [&#8216;MP&gt;&#8217;, &#8216;hpiLO-&gt;&#8217;]) <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>-6, --inet6-only</code></dt>
<dd>Forces agent to use IPv6 addresses only <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>-k, --identity-file=[filename]</code></dt>
<dd>Identity file for ssh <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>-4, --inet4-only</code></dt>
<dd>Forces agent to use IPv4 addresses only <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>-m, --method=[method]</code></dt>
<dd>Method to fence (onoff|cycle) (Default Value: onoff) <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>-S, --password-script=[script]</code></dt>
<dd>Script to retrieve password <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>-p, --password=[password]</code></dt>
<dd>Login password or passphrase <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>--ssh-options=[options]</code></dt>
<dd>SSH options to use <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>-o, --action=[action]</code></dt>
<dd>Fencing Action (Default Value: reboot) <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>-l, --username=[name]</code></dt>
<dd>Login Name This parameter is always required. <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>-v, --verbose</code></dt>
<dd>Verbose mode <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>-D, --debug-file=[debugfile]</code></dt>
<dd>Write debug information to given file <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>-V, --version</code></dt>
<dd>Display version information and exit <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>-h, --help</code></dt>
<dd>Display help and exit <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>--power-wait=[seconds]</code></dt>
<dd>Wait X seconds after issuing ON/OFF (Default Value: 5) <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>--login-timeout=[seconds]</code></dt>
<dd>Wait X seconds for cmd prompt after login (Default Value: 5) <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>--power-timeout=[seconds]</code></dt>
<dd>Test X seconds for status change after ON/OFF (Default Value: 20) <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>--delay=[seconds]</code></dt>
<dd>Wait X seconds before fencing is started (Default Value: 0) <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>--shell-timeout=[seconds]</code></dt>
<dd>Wait X seconds for cmd prompt after issuing command (Default Value: 3) <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>--port-as-ip</code></dt>
<dd>Make &quot;port/plug&quot; to be an alias to IP address <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>--retry-on=[attempts]</code></dt>
<dd>Count of attempts to retry power on (Default Value: 1) </dd>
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
<dt><code>list-status </code></dt>
<dd>List available plugs with aliases/virtual machines and their power state if it can be obtained without additional commands. <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>monitor </code></dt>
<dd>Check the health of fence device <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>metadata </code></dt>
<dd>Display the XML metadata describing this resource. </dd>
</dl>
<h2>Stdin Parameters</h2>
<p><tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></p>
<dl>
<dt><code>ipport</code></dt>
<dd>TCP/UDP port to use for connection with device (Default Value: 23) <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>ipaddr</code></dt>
<dd>IP Address or Hostname <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>port</code></dt>
<dd>IP address or hostname of fencing device (together with &#8211;port-as-ip) <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>secure</code></dt>
<dd>SSH connection <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>cmd_prompt</code></dt>
<dd>Force Python regex for command prompt (Default Value: [&#8216;MP&gt;&#8217;, &#8216;hpiLO-&gt;&#8217;]) <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>inet6_only</code></dt>
<dd>Forces agent to use IPv6 addresses only <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>identity_file</code></dt>
<dd>Identity file for ssh <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>inet4_only</code></dt>
<dd>Forces agent to use IPv4 addresses only <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>method</code></dt>
<dd>Method to fence (onoff|cycle) (Default Value: onoff) <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>passwd_script</code></dt>
<dd>Script to retrieve password <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>passwd</code></dt>
<dd>Login password or passphrase <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>ssh_options</code></dt>
<dd>SSH options to use <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>action</code></dt>
<dd>Fencing Action (Default Value: reboot) <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>login</code></dt>
<dd>Login Name This parameter is always required. <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>verbose</code></dt>
<dd>Verbose mode <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>debug</code></dt>
<dd>Write debug information to given file <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>version</code></dt>
<dd>Display version information and exit <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>help</code></dt>
<dd>Display help and exit <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>power_wait</code></dt>
<dd>Wait X seconds after issuing ON/OFF (Default Value: 5) <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>login_timeout</code></dt>
<dd>Wait X seconds for cmd prompt after login (Default Value: 5) <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>power_timeout</code></dt>
<dd>Test X seconds for status change after ON/OFF (Default Value: 20) <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>delay</code></dt>
<dd>Wait X seconds before fencing is started (Default Value: 0) <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>shell_timeout</code></dt>
<dd>Wait X seconds for cmd prompt after issuing command (Default Value: 3) <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>port_as_ip</code></dt>
<dd>Make &quot;port/plug&quot; to be an alias to IP address <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>retry_on</code></dt>
<dd>Count of attempts to retry power on (Default Value: 1) </dd>
</dl>
