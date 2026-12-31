---
title: "fence_compute(8)"
name: "fence_compute"
section: "8"
letter: "f"
url: "/docs/linux/man/8-fence_compute/"
description: "fence_compute – Fence agent for the automatic resurrection of OpenStack compute instances"
---

<p>fence_compute – Fence agent for the automatic resurrection of OpenStack compute instances</p> <h2>DESCRIPTION</h2>
<p>Used to tell Nova that compute nodes are down and to reschedule flagged instances</p>
<p>The fence agent accepts options on the command line as well as from stdin. Fenced sends parameters through stdin when it execs the agent. The agent can be run by itself with command line options. This is useful for testing and for turning outlets on or off from scripts.</p>
<p>Vendor URL:</p> <h2>PARAMETERS</h2>

<dl> 
<dt><b>-o, --action=[action]</b></dt> 
<dd>Fencing action (Default Value: off) 	</dd> 
<dt><b>-k, --auth-url=[url]</b></dt> 
<dd>Keystone Admin Auth URL (Default Value: ) 	</dd> 
<dt><b>-e, --endpoint-type=[endpoint]</b></dt> 
<dd>Nova Endpoint type (Default Value: internalURL) 	 	 	 	</dd> 
<dt><b>-p, --password=[password]</b></dt> 
<dd>Login password or passphrase 	</dd> 
<dt><b>-S, --password-script=[script]</b></dt> 
<dd>Script to run to retrieve password 	</dd> 
<dt><b>-n, --plug=[id]</b></dt> 
<dd>Physical plug number on device, UUID or identification of machine This parameter is always required. 	 	</dd> 
<dt><b>--region-name=[region]</b></dt> 
<dd>Region Name (Default Value: ) 	</dd> 
<dt><b>-t, --tenant-name=[name]</b></dt> 
<dd>Keystone Admin Tenant or v3 Project (Default Value: ) 	</dd> 
<dt><b>-l, --username=[name]</b></dt> 
<dd>Login name 	</dd> 
<dt><b>--insecure</b></dt> 
<dd>Allow Insecure TLS Requests 	 	</dd> 
<dt><b>-P, --project-domain=[name]</b></dt> 
<dd>Keystone v3 Project Domain (Default Value: Default) 	 	</dd> 
<dt><b>-u, --user-domain=[name]</b></dt> 
<dd>Keystone v3 User Domain (Default Value: Default) 	</dd> 
<dt><b>-d, --domain=[string]</b></dt> 
<dd>DNS domain in which hosts live 	</dd> 
<dt><b>--instance-filtering</b></dt> 
<dd>Allow instances to be evacuated (Default Value: True) 	</dd> 
<dt><b>--no-shared-storage</b></dt> 
<dd>Disable functionality for dealing with shared storage (Default Value: False) 	</dd> 
<dt><b>--record-only</b></dt> 
<dd>Only record the target as needing evacuation (Default Value: False) 	 </dd> 
<dt><b>--compute-domain=[string]</b></dt> 
<dd>Replaced by domain 	</dd> 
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
<dt><b>-C, --separator=[char]</b></dt> 
<dd>Separator for CSV created by 'list' operation (Default Value: ,) 	</dd> 
<dt><b>--delay=[seconds]</b></dt> 
<dd>Wait X seconds before fencing is started (Default Value: 0) 	</dd> 
<dt><b>--disable-timeout=[true/false]</b></dt> 
<dd>Disable timeout (true/false) (default: true when run from Pacemaker 2.0+) </dd> 
<dt><b>--login-timeout=[seconds]</b></dt> 
<dd>Wait X seconds for cmd prompt after login (Default Value: 5) 	</dd> 
<dt><b>--power-timeout=[seconds]</b></dt> 
<dd>Test X seconds for status change after ON/OFF (Default Value: 20) 	</dd> 
<dt><b>--power-wait=[seconds]</b></dt> 
<dd>Wait X seconds after issuing ON/OFF (Default Value: 0) 	</dd> 
<dt><b>--shell-timeout=[seconds]</b></dt> 
<dd>Wait X seconds for cmd prompt after issuing command (Default Value: 180) </dd> 
<dt><b>--stonith-status-sleep=[seconds]</b></dt> 
<dd>Sleep X seconds between status calls during a STONITH action (Default Value: 1) 	</dd> 
<dt><b>--retry-on=[attempts]</b></dt> 
<dd>Count of attempts to retry power on (Default Value: 1)  </dd>
</dl> <h2>ACTIONS</h2>

<dl> 
<dt><b>on </b></dt> 
<dd>Power on machine. 	</dd> 
<dt><b>off </b></dt> 
<dd>Power off machine. 	</dd> 
<dt><b>status </b></dt> 
<dd>This returns the status of the plug/virtual machine. 	</dd> 
<dt><b>list </b></dt> 
<dd>List available plugs with aliases/virtual machines if there is support for more then one device. Returns N/A otherwise. 	</dd> 
<dt><b>list-status </b></dt> 
<dd>List available plugs with aliases/virtual machines and their power state if it can be obtained without additional commands. 	</dd> 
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
<dt><b>auth_url</b></dt> 
<dd>Keystone Admin Auth URL (Default Value: ) 	</dd> 
<dt><b>endpoint_type</b></dt> 
<dd>Nova Endpoint type (Default Value: internalURL) 	 	 	 	</dd> 
<dt><b>password</b></dt> 
<dd>Login password or passphrase Obsoletes: passwd 	</dd> 
<dt><b>password_script</b></dt> 
<dd>Script to run to retrieve password Obsoletes: passwd_script 	</dd> 
<dt><b>plug</b></dt> 
<dd>Physical plug number on device, UUID or identification of machine This parameter is always required. Obsoletes: port 	 	</dd> 
<dt><b>region_name</b></dt> 
<dd>Region Name (Default Value: ) 	</dd> 
<dt><b>tenant_name</b></dt> 
<dd>Keystone Admin Tenant or v3 Project (Default Value: ) 	</dd> 
<dt><b>username</b></dt> 
<dd>Login name Obsoletes: login 	</dd> 
<dt><b>insecure</b></dt> 
<dd>Allow Insecure TLS Requests 	 	</dd> 
<dt><b>project_domain</b></dt> 
<dd>Keystone v3 Project Domain (Default Value: Default) Obsoletes: project-domain 	 	</dd> 
<dt><b>user_domain</b></dt> 
<dd>Keystone v3 User Domain (Default Value: Default) Obsoletes: user-domain </dd> 
<dt><b>domain</b></dt> 
<dd>DNS domain in which hosts live 	</dd> 
<dt><b>instance_filtering</b></dt> 
<dd>Allow instances to be evacuated (Default Value: True) 	</dd> 
<dt><b>no_shared_storage</b></dt> 
<dd>Disable functionality for dealing with shared storage (Default Value: False) 	</dd> 
<dt><b>record_only</b></dt> 
<dd>Only record the target as needing evacuation (Default Value: False) 	 </dd> 
<dt><b>compute_domain</b></dt> 
<dd>Replaced by domain Obsoletes: compute-domain 	</dd> 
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
<dt><b>separator</b></dt> 
<dd>Separator for CSV created by 'list' operation (Default Value: ,) 	</dd> 
<dt><b>delay</b></dt> 
<dd>Wait X seconds before fencing is started (Default Value: 0) 	</dd> 
<dt><b>disable_timeout</b></dt> 
<dd>Disable timeout (true/false) (default: true when run from Pacemaker 2.0+) </dd> 
<dt><b>login_timeout</b></dt> 
<dd>Wait X seconds for cmd prompt after login (Default Value: 5) 	</dd> 
<dt><b>power_timeout</b></dt> 
<dd>Test X seconds for status change after ON/OFF (Default Value: 20) 	</dd> 
<dt><b>power_wait</b></dt> 
<dd>Wait X seconds after issuing ON/OFF (Default Value: 0) 	</dd> 
<dt><b>shell_timeout</b></dt> 
<dd>Wait X seconds for cmd prompt after issuing command (Default Value: 180) </dd> 
<dt><b>stonith_status_sleep</b></dt> 
<dd>Sleep X seconds between status calls during a STONITH action (Default Value: 1) 	</dd> 
<dt><b>retry_on</b></dt> 
<dd>Count of attempts to retry power on (Default Value: 1)</dd>
</dl>
