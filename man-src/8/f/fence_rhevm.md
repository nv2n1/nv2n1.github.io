---
title: "fence_rhevm(8)"
name: "fence_rhevm"
section: "8"
letter: "f"
url: "/docs/linux/man/8-fence_rhevm/"
description: "fence_rhevm – Fence agent for RHEV-M REST API"
---

<p>fence_rhevm – Fence agent for RHEV-M REST API</p> <h2>DESCRIPTION</h2>
<p>fence_rhevm is a Power Fencing agent which can be used with RHEV-M REST API to fence virtual machines.</p>
<p>The fence agent accepts options on the command line as well as from stdin. Fenced sends parameters through stdin when it execs the agent. The agent can be run by itself with command line options. This is useful for testing and for turning outlets on or off from scripts.</p>
<p>Vendor URL: http://www.redhat.com</p> <h2>PARAMETERS</h2>

<dl> 
<dt><b>-o, --action=[action]</b></dt> 
<dd>Fencing action (Default Value: reboot) 	</dd> 
<dt><b>-a, --ip=[ip]</b></dt> 
<dd>IP address or hostname of fencing device This parameter is always required. 	 	</dd> 
<dt><b>-u, --ipport=[port]</b></dt> 
<dd>TCP/UDP port to use for connection with device (Default Value: 80) 	 </dd> 
<dt><b>-t, --notls</b></dt> 
<dd>Disable TLS negotiation and force SSL3.0. This should only be used for devices that do not support TLS1.0 and up. 	 	 	</dd> 
<dt><b>-p, --password=[password]</b></dt> 
<dd>Login password or passphrase 	</dd> 
<dt><b>-S, --password-script=[script]</b></dt> 
<dd>Script to run to retrieve password 	</dd> 
<dt><b>-n, --plug=[name]</b></dt> 
<dd>VM name in RHV This parameter is always required. 	 	</dd> 
<dt><b>-z, --ssl</b></dt> 
<dd>Use SSL connection with verifying certificate 	</dd> 
<dt><b>--ssl-insecure</b></dt> 
<dd>Use SSL connection without verifying certificate 	</dd> 
<dt><b>--ssl-secure</b></dt> 
<dd>Use SSL connection with verifying certificate 	</dd> 
<dt><b>--use-cookies</b></dt> 
<dd>Reuse cookies for authentication 	</dd> 
<dt><b>-l, --username=[name]</b></dt> 
<dd>Login name This parameter is always required. 	</dd> 
<dt><b>--api-version</b></dt> 
<dd>Version of RHEV API (default: auto) (Default Value: auto) 	</dd> 
<dt><b>--cookie-file</b></dt> 
<dd>Path to cookie file for authentication 	</dd> 
<dt><b>--api-path=[path]</b></dt> 
<dd>The path part of the API URL (Default Value: /ovirt-engine/api) 	</dd> 
<dt><b>--disable-http-filter</b></dt> 
<dd>Set HTTP Filter header to false 	</dd> 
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
<dd>Wait X seconds after issuing ON/OFF (Default Value: 1) 	</dd> 
<dt><b>--shell-timeout=[seconds]</b></dt> 
<dd>Wait X seconds for cmd prompt after issuing command (Default Value: 5) </dd> 
<dt><b>--stonith-status-sleep=[seconds]</b></dt> 
<dd>Sleep X seconds between status calls during a STONITH action (Default Value: 1) 	</dd> 
<dt><b>--retry-on=[attempts]</b></dt> 
<dd>Count of attempts to retry power on (Default Value: 1) 	</dd> 
<dt><b>--gnutlscli-path=[path]</b></dt> 
<dd>Path to gnutls-cli binary (Default Value: /usr/bin/gnutls-cli)  </dd>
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
<dd>Fencing action (Default Value: reboot) 	</dd> 
<dt><b>ip</b></dt> 
<dd>IP address or hostname of fencing device This parameter is always required. Obsoletes: ipaddr 	 	</dd> 
<dt><b>ipport</b></dt> 
<dd>TCP/UDP port to use for connection with device (Default Value: 80) 	 </dd> 
<dt><b>notls</b></dt> 
<dd>Disable TLS negotiation and force SSL3.0. This should only be used for devices that do not support TLS1.0 and up. 	 	 	</dd> 
<dt><b>password</b></dt> 
<dd>Login password or passphrase Obsoletes: passwd 	</dd> 
<dt><b>password_script</b></dt> 
<dd>Script to run to retrieve password Obsoletes: passwd_script 	</dd> 
<dt><b>plug</b></dt> 
<dd>VM name in RHV This parameter is always required. Obsoletes: port 	 	</dd> 
<dt><b>ssl</b></dt> 
<dd>Use SSL connection with verifying certificate 	</dd> 
<dt><b>ssl_insecure</b></dt> 
<dd>Use SSL connection without verifying certificate 	</dd> 
<dt><b>ssl_secure</b></dt> 
<dd>Use SSL connection with verifying certificate 	</dd> 
<dt><b>use_cookies</b></dt> 
<dd>Reuse cookies for authentication 	</dd> 
<dt><b>username</b></dt> 
<dd>Login name This parameter is always required. Obsoletes: login 	</dd> 
<dt><b>api_version</b></dt> 
<dd>Version of RHEV API (default: auto) (Default Value: auto) 	</dd> 
<dt><b>cookie_file</b></dt> 
<dd>Path to cookie file for authentication 	</dd> 
<dt><b>api_path</b></dt> 
<dd>The path part of the API URL (Default Value: /ovirt-engine/api) 	</dd> 
<dt><b>disable_http_filter</b></dt> 
<dd>Set HTTP Filter header to false 	</dd> 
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
<dd>Wait X seconds after issuing ON/OFF (Default Value: 1) 	</dd> 
<dt><b>shell_timeout</b></dt> 
<dd>Wait X seconds for cmd prompt after issuing command (Default Value: 5) </dd> 
<dt><b>stonith_status_sleep</b></dt> 
<dd>Sleep X seconds between status calls during a STONITH action (Default Value: 1) 	</dd> 
<dt><b>retry_on</b></dt> 
<dd>Count of attempts to retry power on (Default Value: 1) 	</dd> 
<dt><b>gnutlscli_path</b></dt> 
<dd>Path to gnutls-cli binary (Default Value: /usr/bin/gnutls-cli)</dd>
</dl>
