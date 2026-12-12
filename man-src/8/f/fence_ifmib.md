---
title: "fence_ifmib(8)"
name: "fence_ifmib"
section: "8"
letter: "f"
url: "/docs/linux/man/8-fence_ifmib/"
description: "fence_ifmib – Fence agent for IF MIB"
---

<p>fence_ifmib &#8211; Fence agent for IF MIB</p>
<h2>Description</h2>
<p>fence_ifmib is an I/O Fencing agent which can be used with any SNMP IF-MIB capable device. </p>
<p> It was written with managed ethernet switches in mind, in order to fence iSCSI SAN connections. However, there are many devices that support the IF-MIB interface. The agent uses IF-MIB::ifAdminStatus to control the state of an interface. </p>
<p> fence_ifmib accepts options on the command line as well as from stdin. Fenced sends parameters through stdin when it execs the agent. fence_ifmib can be run by itself with command line options. This is useful for testing and for turning outlets on or off from scripts. </p>
<p> Vendor URL: <a rel="nofollow" href="http://www.ietf.org/wg/concluded/ifmib.html">http://www.ietf.org/wg/concluded/ifmib.html</a></p>
<h2>Parameters</h2>
<p><tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></p>
<dl>
<dt><code>-u, --ipport=[port]</code></dt>
<dd>TCP/UDP port to use for connection with device (Default Value: 161) <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>-d, --snmp-version=[version]</code></dt>
<dd>Specifies SNMP version to use (1,2c,3) (Default Value: 2c) <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>-c, --community=[community]</code></dt>
<dd>Set the community string <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>-B, --snmp-priv-prot=[prot]</code></dt>
<dd>Set privacy protocol (DES|AES) <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>-n, --plug=[id]</code></dt>
<dd>Physical plug number, name of virtual machine or UUID This parameter is always required. <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>-6, --inet6-only</code></dt>
<dd>Forces agent to use IPv6 addresses only <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>-a, --ip=[ip]</code></dt>
<dd>IP Address or Hostname This parameter is always required. <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>-P, --snmp-priv-passwd=[pass]</code></dt>
<dd>Set privacy protocol password <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>-R, --snmp-priv-passwd-script</code></dt>
<dd>Script to run to retrieve privacy password <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>-b, --snmp-auth-prot=[prot]</code></dt>
<dd>Set authentication protocol (MD5|SHA) <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>-4, --inet4-only</code></dt>
<dd>Forces agent to use IPv4 addresses only <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>-S, --password-script=[script]</code></dt>
<dd>Script to retrieve password <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>-E, --snmp-sec-level=[level]</code></dt>
<dd>Set security level (noAuthNoPriv|authNoPriv|authPriv) <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>-p, --password=[password]</code></dt>
<dd>Login password or passphrase <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>-o, --action=[action]</code></dt>
<dd>Fencing Action (Default Value: off) <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>-l, --username=[name]</code></dt>
<dd>Login Name <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>-v, --verbose</code></dt>
<dd>Verbose mode <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>-D, --debug-file=[debugfile]</code></dt>
<dd>Write debug information to given file <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>-V, --version</code></dt>
<dd>Display version information and exit <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>-h, --help</code></dt>
<dd>Display help and exit <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>-C, --separator=[char]</code></dt>
<dd>Separator for CSV created by operation list (Default Value: ,) <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>--power-wait=[seconds]</code></dt>
<dd>Wait X seconds after issuing ON/OFF (Default Value: 0) <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>--login-timeout=[seconds]</code></dt>
<dd>Wait X seconds for cmd prompt after login (Default Value: 5) <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>--power-timeout=[seconds]</code></dt>
<dd>Test X seconds for status change after ON/OFF (Default Value: 20) <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>--delay=[seconds]</code></dt>
<dd>Wait X seconds before fencing is started (Default Value: 0) <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>--shell-timeout=[seconds]</code></dt>
<dd>Wait X seconds for cmd prompt after issuing command (Default Value: 3) <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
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
<dd>TCP/UDP port to use for connection with device (Default Value: 161) <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>snmp_version</code></dt>
<dd>Specifies SNMP version to use (1,2c,3) (Default Value: 2c) <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>community</code></dt>
<dd>Set the community string <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>snmp_priv_prot</code></dt>
<dd>Set privacy protocol (DES|AES) <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>port</code></dt>
<dd>Physical plug number, name of virtual machine or UUID This parameter is always required. <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>inet6_only</code></dt>
<dd>Forces agent to use IPv6 addresses only <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>ipaddr</code></dt>
<dd>IP Address or Hostname This parameter is always required. <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>snmp_priv_passwd</code></dt>
<dd>Set privacy protocol password <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>snmp_priv_passwd_script</code></dt>
<dd>Script to run to retrieve privacy password <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>snmp_auth_prot</code></dt>
<dd>Set authentication protocol (MD5|SHA) <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>inet4_only</code></dt>
<dd>Forces agent to use IPv4 addresses only <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>passwd_script</code></dt>
<dd>Script to retrieve password <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>snmp_sec_level</code></dt>
<dd>Set security level (noAuthNoPriv|authNoPriv|authPriv) <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>passwd</code></dt>
<dd>Login password or passphrase <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>action</code></dt>
<dd>Fencing Action (Default Value: off) <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>login</code></dt>
<dd>Login Name <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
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
<dt><code>power_wait</code></dt>
<dd>Wait X seconds after issuing ON/OFF (Default Value: 0) <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>login_timeout</code></dt>
<dd>Wait X seconds for cmd prompt after login (Default Value: 5) <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>power_timeout</code></dt>
<dd>Test X seconds for status change after ON/OFF (Default Value: 20) <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>delay</code></dt>
<dd>Wait X seconds before fencing is started (Default Value: 0) <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>shell_timeout</code></dt>
<dd>Wait X seconds for cmd prompt after issuing command (Default Value: 3) <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<dt><code>retry_on</code></dt>
<dd>Count of attempts to retry power on (Default Value: 1) </dd>
</dl>
