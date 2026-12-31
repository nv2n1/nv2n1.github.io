---
title: "fence_mpath(8)"
name: "fence_mpath"
section: "8"
letter: "f"
url: "/docs/linux/man/8-fence_mpath/"
description: "fence_mpath – Fence agent for multipath persistent reservation"
---

<p>fence_mpath – Fence agent for multipath persistent reservation</p> <h2>DESCRIPTION</h2>
<p>fence_mpath is an I/O Fencing agent that uses SCSI-3 persistent reservations to control access multipath devices. Underlying devices must support SCSI-3 persistent reservations (SPC-3 or greater) as well as the &quot;preempt-and-abort&quot; subcommand. The fence_mpath agent works by having a unique key for each node that has to be set in /etc/multipath.conf. Once registered, a single node will become the reservation holder by creating a &quot;write exclusive, registrants only&quot; reservation on the device(s). The result is that only registered nodes may write to the device(s). When a node failure occurs, the fence_mpath agent will remove the key belonging to the failed node from the device(s). The failed node will no longer be able to write to the device(s). A manual reboot is required.</p>
<p>When used as a watchdog device you can define e.g. retry=1, retry-sleep=2 and verbose=yes parameters in /etc/sysconfig/stonith if you have issues with it failing.</p>
<p>The fence agent accepts options on the command line as well as from stdin. Fenced sends parameters through stdin when it execs the agent. The agent can be run by itself with command line options. This is useful for testing and for turning outlets on or off from scripts.</p>
<p>Vendor URL: https://www.sourceware.org/dm/</p> <h2>PARAMETERS</h2>

<dl> 
<dt><b>-o, --action=[action]</b></dt> 
<dd>Fencing action (Default Value: off) 	</dd> 
<dt><b>-d, --devices=[devices]</b></dt> 
<dd>List of devices to use for current operation. Devices can be comma or space separated list of device-mapper multipath devices (eg. /dev/mapper/3600508b400105df70000e00000ac0000 or /dev/mapper/mpath1). Each device must support SCSI-3 persistent reservations. 	</dd> 
<dt><b>-k, --key=[key]</b></dt> 
<dd>Replaced by port/-n/--plug 	</dd> 
<dt><b>-n, --plug=[key]</b></dt> 
<dd>Key to use for the current operation. This key should be unique to a node and have to be written in /etc/multipath.conf. For the &quot;on&quot; action, the key specifies the key use to register the local node. For the &quot;off&quot; action, this key specifies the key to be removed from the device(s). 	 	 	</dd> 
<dt><b>--suppress-errors</b></dt> 
<dd>Error log suppression. 	</dd> 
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
<dt><b>--login-timeout=[seconds]</b></dt> 
<dd>Wait X seconds for cmd prompt after login (Default Value: 5) 	</dd> 
<dt><b>--mpathpersist-path=[path]</b></dt> 
<dd>Path to mpathpersist binary (Default Value: /usr/sbin/mpathpersist) 	</dd> 
<dt><b>--power-timeout=[seconds]</b></dt> 
<dd>Test X seconds for status change after ON/OFF (Default Value: 20) 	</dd> 
<dt><b>--power-wait=[seconds]</b></dt> 
<dd>Wait X seconds after issuing ON/OFF (Default Value: 0) 	</dd> 
<dt><b>--shell-timeout=[seconds]</b></dt> 
<dd>Wait X seconds for cmd prompt after issuing command (Default Value: 3) </dd> 
<dt><b>--stonith-status-sleep=[seconds]</b></dt> 
<dd>Sleep X seconds between status calls during a STONITH action (Default Value: 1) 	</dd> 
<dt><b>--store-path=[path]</b></dt> 
<dd>Path to directory where fence agent can store information (Default Value: /var/run/cluster) 	</dd> 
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
<dt><b>status </b></dt> 
<dd>This returns the status of the plug/virtual machine. 	</dd> 
<dt><b>monitor </b></dt> 
<dd>Check the health of fence device 	</dd> 
<dt><b>metadata </b></dt> 
<dd>Display the XML metadata describing this resource. 	</dd> 
<dt><b>manpage </b></dt> 
<dd>The operational behavior of this is not known. 	</dd> 
<dt><b>validate-all </b></dt> 
<dd>Validate if all required parameters are entered.  </dd>
</dl> <h2>STDIN PARAMETERS</h2>

<dl> 
<dt><b>action</b></dt> 
<dd>Fencing action (Default Value: off) 	</dd> 
<dt><b>devices</b></dt> 
<dd>List of devices to use for current operation. Devices can be comma or space separated list of device-mapper multipath devices (eg. /dev/mapper/3600508b400105df70000e00000ac0000 or /dev/mapper/mpath1). Each device must support SCSI-3 persistent reservations. 	</dd> 
<dt><b>key</b></dt> 
<dd>Replaced by port/-n/--plug 	</dd> 
<dt><b>plug</b></dt> 
<dd>Key to use for the current operation. This key should be unique to a node and have to be written in /etc/multipath.conf. For the &quot;on&quot; action, the key specifies the key use to register the local node. For the &quot;off&quot; action, this key specifies the key to be removed from the device(s). Obsoletes: port 	 	 	</dd> 
<dt><b>suppress_errors</b></dt> 
<dd>Error log suppression. Obsoletes: suppress-errors 	</dd> 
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
<dt><b>login_timeout</b></dt> 
<dd>Wait X seconds for cmd prompt after login (Default Value: 5) 	</dd> 
<dt><b>mpathpersist_path</b></dt> 
<dd>Path to mpathpersist binary (Default Value: /usr/sbin/mpathpersist) 	</dd> 
<dt><b>power_timeout</b></dt> 
<dd>Test X seconds for status change after ON/OFF (Default Value: 20) 	</dd> 
<dt><b>power_wait</b></dt> 
<dd>Wait X seconds after issuing ON/OFF (Default Value: 0) 	</dd> 
<dt><b>shell_timeout</b></dt> 
<dd>Wait X seconds for cmd prompt after issuing command (Default Value: 3) </dd> 
<dt><b>stonith_status_sleep</b></dt> 
<dd>Sleep X seconds between status calls during a STONITH action (Default Value: 1) 	</dd> 
<dt><b>store_path</b></dt> 
<dd>Path to directory where fence agent can store information (Default Value: /var/run/cluster) 	</dd> 
<dt><b>retry_on</b></dt> 
<dd>Count of attempts to retry power on (Default Value: 1) 	 	</dd> 
<dt><b>use_sudo</b></dt> 
<dd>Use sudo (without password) when calling 3rd party software Obsoletes: sudo 	</dd> 
<dt><b>sudo_path</b></dt> 
<dd>Path to sudo binary (Default Value: /usr/bin/sudo)</dd>
</dl>
