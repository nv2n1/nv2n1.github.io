---
title: "fence_ipmilanplus(8)"
name: "fence_ipmilanplus"
section: "8"
letter: "f"
url: "/docs/linux/man/8-fence_ipmilanplus/"
description: "fence_ipmilan – Fence agent for IPMI"
---

<p>fence_ipmilan – Fence agent for IPMI</p>
<p>fence_ilo3 - Fence agent for HP iLO3 (symlink)</p>

<p>fence_ilo4 - Fence agent for HP iLO4 (symlink)</p>

<p>fence_ilo5 - Fence agent for HP iLO5 (symlink)</p>

<p>fence_ipmilanplus - Fence agent for IPMIv2 lanplus (symlink)</p>

<p>fence_imm - Fence agent for IBM Integrated Management Module (symlink)</p>

<p>fence_idrac - Fence agent for Dell iDRAC (symlink)</p>
 <h2>DESCRIPTION</h2>
<p>fence_ipmilanplus is a Power Fencing agent which can be used with machines controlled by IPMI. This agent calls support software ipmitool (http://ipmitool.sf.net/).</p>
<p>WARNING! This fence agent might report success before the node is powered off. You should use -m/method onoff if your fence device works correctly with that option.</p>
<p>The fence agent accepts options on the command line as well as from stdin. Fenced sends parameters through stdin when it execs the agent. The agent can be run by itself with command line options. This is useful for testing and for turning outlets on or off from scripts.</p>
<p>Vendor URL:</p> <h2>PARAMETERS</h2>

<dl> 
<dt><b>-o, --action=[action]</b></dt> 
<dd>Fencing action (Default Value: reboot) 	</dd> 
<dt><b>-A, --auth=[auth]</b></dt> 
<dd>IPMI Lan Auth type. (md5|password|none) 	</dd> 
<dt><b>-C, --cipher=[cipher]</b></dt> 
<dd>Ciphersuite to use (same as ipmitool -C parameter) 	</dd> 
<dt><b>--hexadecimal-kg=[key]</b></dt> 
<dd>Hexadecimal-encoded Kg key for IPMIv2 authentication 	</dd> 
<dt><b>-a, --ip=[ip]</b></dt> 
<dd>IP address or hostname of fencing device 	 	</dd> 
<dt><b>-u, --ipport=[port]</b></dt> 
<dd>TCP/UDP port to use for connection with device (Default Value: 623) 	</dd> 
<dt><b>-P, --lanplus</b></dt> 
<dd>Use Lanplus to improve security of connection (Default Value: 1) 	 	</dd> 
<dt><b>-m, --method=[method]</b></dt> 
<dd>Method to fence (onoff|cycle) (Default Value: onoff) 	 	 	</dd> 
<dt><b>-p, --password=[password]</b></dt> 
<dd>Login password or passphrase 	</dd> 
<dt><b>-S, --password-script=[script]</b></dt> 
<dd>Script to run to retrieve password 	</dd> 
<dt><b>-n, --plug=[ip]</b></dt> 
<dd>IP address or hostname of fencing device (together with --port-as-ip) 	 </dd> 
<dt><b>-L, --privlvl=[level]</b></dt> 
<dd>Privilege level on IPMI device (callback|user|operator|administrator) (Default Value: administrator) 	</dd> 
<dt><b>--target=[targetaddress]</b></dt> 
<dd>Bridge IPMI requests to the remote target address 	</dd> 
<dt><b>-l, --username=[name]</b></dt> 
<dd>Login name 	</dd> 
<dt><b>-q, --quiet</b></dt> 
<dd>Disable logging to stderr. Does not affect --verbose or --debug-file or logging to syslog. 	</dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>Verbose mode. Multiple -v flags can be stacked on the command line (e.g., -vvv) to increase verbosity. 	</dd> 
<dt><b>--verbose-level</b></dt> 
<dd>Level of debugging detail in output. Defaults to the number of --verbose flags specified on the command line, or to 1 if verbose=1 in a stonith device configuration (i.e., on stdin). 	 	</dd> 
<dt><b>-D, --debug-file=[debugfile]</b></dt> 
<dd>Write debug information to given file 	</dd> 
<dt><b>-V, --version</b></dt> 
<dd>Display version information and exit 	</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Display help and exit 	</dd> 
<dt><b>--plug-separator=[char]</b></dt> 
<dd>Separator for plug parameter when specifying more than 1 plug (Default Value: ,) 	</dd> 
<dt><b>--delay=[seconds]</b></dt> 
<dd>Wait X seconds before fencing is started (Default Value: 0) 	</dd> 
<dt><b>--disable-timeout=[true/false]</b></dt> 
<dd>Disable timeout (true/false) (default: true when run from Pacemaker 2.0+) </dd> 
<dt><b>--ipmitool-path=[path]</b></dt> 
<dd>Path to ipmitool binary (Default Value: /usr/bin/ipmitool) 	</dd> 
<dt><b>--login-timeout=[seconds]</b></dt> 
<dd>Wait X seconds for cmd prompt after login (Default Value: 5) 	</dd> 
<dt><b>--port-as-ip</b></dt> 
<dd>Make &quot;port/plug&quot; to be an alias to IP address 	</dd> 
<dt><b>--power-timeout=[seconds]</b></dt> 
<dd>Test X seconds for status change after ON/OFF (Default Value: 20) 	</dd> 
<dt><b>--power-wait=[seconds]</b></dt> 
<dd>Wait X seconds after issuing ON/OFF (Default Value: 2) 	</dd> 
<dt><b>--shell-timeout=[seconds]</b></dt> 
<dd>Wait X seconds for cmd prompt after issuing command (Default Value: 3) </dd> 
<dt><b>--stonith-status-sleep=[seconds]</b></dt> 
<dd>Sleep X seconds between status calls during a STONITH action (Default Value: 1) 	</dd> 
<dt><b>--ipmitool-timeout=[timeout]</b></dt> 
<dd>Timeout (sec) for IPMI operation (Default Value: 2) 	</dd> 
<dt><b>--retry-on=[attempts]</b></dt> 
<dd>Count of attempts to retry power on (Default Value: 1) 	 	</dd> 
<dt><b>--use-sudo</b></dt> 
<dd>Use sudo (without password) when calling 3rd party software 	</dd> 
<dt><b>--sudo-path=[path]</b></dt> 
<dd>Path to sudo binary (Default Value: /usr/bin/sudo)  </dd>
</dl> <h2>ACTIONS</h2>

<dl> 
<dt><b>on </b></dt> 
<dd>Power on machine. 	</dd> 
<dt><b>off </b></dt> 
<dd>Power off machine. 	</dd> 
<dt><b>reboot </b></dt> 
<dd>Reboot machine. 	</dd> 
<dt><b>status </b></dt> 
<dd>This returns the status of the plug/virtual machine. 	</dd> 
<dt><b>monitor </b></dt> 
<dd>Check the health of fence device 	</dd> 
<dt><b>metadata </b></dt> 
<dd>Display the XML metadata describing this resource. 	</dd> 
<dt><b>manpage </b></dt> 
<dd>The operational behavior of this is not known. 	</dd> 
<dt><b>validate-all </b></dt> 
<dd>Validate if all required parameters are entered. 	</dd> 
<dt><b>diag </b></dt> 
<dd>Pulse a diagnostic interrupt to the processor(s).  </dd>
</dl> <h2>STDIN PARAMETERS</h2>

<dl> 
<dt><b>action</b></dt> 
<dd>Fencing action (Default Value: reboot) 	</dd> 
<dt><b>auth</b></dt> 
<dd>IPMI Lan Auth type. (md5|password|none) 	</dd> 
<dt><b>cipher</b></dt> 
<dd>Ciphersuite to use (same as ipmitool -C parameter) 	</dd> 
<dt><b>hexadecimal_kg</b></dt> 
<dd>Hexadecimal-encoded Kg key for IPMIv2 authentication 	</dd> 
<dt><b>ip</b></dt> 
<dd>IP address or hostname of fencing device Obsoletes: ipaddr 	 	</dd> 
<dt><b>ipport</b></dt> 
<dd>TCP/UDP port to use for connection with device (Default Value: 623) 	</dd> 
<dt><b>lanplus</b></dt> 
<dd>Use Lanplus to improve security of connection (Default Value: 1) 	 	</dd> 
<dt><b>method</b></dt> 
<dd>Method to fence (onoff|cycle) (Default Value: onoff) 	 	 	</dd> 
<dt><b>password</b></dt> 
<dd>Login password or passphrase Obsoletes: passwd 	</dd> 
<dt><b>password_script</b></dt> 
<dd>Script to run to retrieve password Obsoletes: passwd_script 	</dd> 
<dt><b>plug</b></dt> 
<dd>IP address or hostname of fencing device (together with --port-as-ip) Obsoletes: port 	 	</dd> 
<dt><b>privlvl</b></dt> 
<dd>Privilege level on IPMI device (callback|user|operator|administrator) (Default Value: administrator) 	</dd> 
<dt><b>target</b></dt> 
<dd>Bridge IPMI requests to the remote target address 	</dd> 
<dt><b>username</b></dt> 
<dd>Login name Obsoletes: login 	</dd> 
<dt><b>quiet</b></dt> 
<dd>Disable logging to stderr. Does not affect --verbose or --debug-file or logging to syslog. 	</dd> 
<dt><b>verbose</b></dt> 
<dd>Verbose mode. Multiple -v flags can be stacked on the command line (e.g., -vvv) to increase verbosity. 	</dd> 
<dt><b>verbose_level</b></dt> 
<dd>Level of debugging detail in output. Defaults to the number of --verbose flags specified on the command line, or to 1 if verbose=1 in a stonith device configuration (i.e., on stdin). 	 	</dd> 
<dt><b>debug_file</b></dt> 
<dd>Write debug information to given file Obsoletes: debug 	</dd> 
<dt><b>version</b></dt> 
<dd>Display version information and exit 	</dd> 
<dt><b>help</b></dt> 
<dd>Display help and exit 	</dd> 
<dt><b>plug_separator</b></dt> 
<dd>Separator for plug parameter when specifying more than 1 plug (Default Value: ,) 	</dd> 
<dt><b>delay</b></dt> 
<dd>Wait X seconds before fencing is started (Default Value: 0) 	</dd> 
<dt><b>disable_timeout</b></dt> 
<dd>Disable timeout (true/false) (default: true when run from Pacemaker 2.0+) </dd> 
<dt><b>ipmitool_path</b></dt> 
<dd>Path to ipmitool binary (Default Value: /usr/bin/ipmitool) 	</dd> 
<dt><b>login_timeout</b></dt> 
<dd>Wait X seconds for cmd prompt after login (Default Value: 5) 	</dd> 
<dt><b>port_as_ip</b></dt> 
<dd>Make &quot;port/plug&quot; to be an alias to IP address 	</dd> 
<dt><b>power_timeout</b></dt> 
<dd>Test X seconds for status change after ON/OFF (Default Value: 20) 	</dd> 
<dt><b>power_wait</b></dt> 
<dd>Wait X seconds after issuing ON/OFF (Default Value: 2) 	</dd> 
<dt><b>shell_timeout</b></dt> 
<dd>Wait X seconds for cmd prompt after issuing command (Default Value: 3) </dd> 
<dt><b>stonith_status_sleep</b></dt> 
<dd>Sleep X seconds between status calls during a STONITH action (Default Value: 1) 	</dd> 
<dt><b>ipmitool_timeout</b></dt> 
<dd>Timeout (sec) for IPMI operation (Default Value: 2) 	</dd> 
<dt><b>retry_on</b></dt> 
<dd>Count of attempts to retry power on (Default Value: 1) 	 	</dd> 
<dt><b>use_sudo</b></dt> 
<dd>Use sudo (without password) when calling 3rd party software Obsoletes: sudo 	</dd> 
<dt><b>sudo_path</b></dt> 
<dd>Path to sudo binary (Default Value: /usr/bin/sudo)</dd>
</dl>
