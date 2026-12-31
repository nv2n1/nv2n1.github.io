---

title: "firehol(1)"
name: "firehol"
section: "1"
letter: "f"
url: "/docs/linux/man/1-firehol/"
description: "firehol – an easy to use but powerful iptables stateful firewall"
---

<p>firehol – an easy to use but powerful iptables stateful firewall</p> <h2>SYNOPSIS</h2>
<p>firehol</p><p>sudo -E firehol panic [ IP ]</p><p>firehol command [ – conf-arg... ]</p><p>firehol CONFIGFILE [start|debug|try] [– conf-arg... ]</p><h2>DESCRIPTION</h2>
<p>Running firehol invokes <a href="/docs/linux/man/8-iptables/">iptables</a>(8) to manipulate your firewall.</p>
<p>Run without any arguments, firehol will present some help on usage.</p>
<p>When given <i>CONFIGFILE</i>, firehol will use the named file instead of /etc/firehol/firehol.conf as its configuration. If no <i>command</i> is given, firehol assumes try.</p>
<p>It is possible to pass arguments for use by the configuration file separating any conf-arg values from the rest of the arguments with --. The arguments are accessible in the configuration using standard <a href="/docs/linux/man/1-bash/">bash</a>(1) syntax e.g. $1, $2, etc.</p> <h3>PANIC</h3>
<p>To block all communication, invoke firehol with the panic command.</p>
<p>FireHOL removes all rules from the running firewall and then DROPs all traffic on all <a href="/docs/linux/man/8-iptables/">iptables</a>(8) tables (mangle, nat, filter) and pre-defined chains (PREROUTING, INPUT, FORWARD, OUTPUT, POSTROUTING).</p>
<p>DROPing is not done by changing the default policy to DROP, but by adding one rule per table/chain to drop all traffic. This allows systems which do not reset all the chains to ACCEPT when starting to function correctly.</p>
<p>When activating panic mode, FireHOL checks for the existence of the SSH_CLIENT shell environment variable, which is set by <a href="/docs/linux/man/1-ssh/">ssh</a>(1). If it finds this, then panic mode will allow the established SSH connection specified in this variable to operate.</p> <p><b>Note</b></p>
<p>In order for FireHOL to see the environment variable you must ensure that it is preserved. For <a href="/docs/linux/man/8-sudo/">sudo</a>(8) use the -E and for <a href="/docs/linux/man/1-su/">su</a>(1) omit the - (minus sign).</p> <p>If SSH_CLIENT is not set, the <i>IP</i> after the panic argument allows you to give an IP address for which all established connections between the IP address and the host in panic will be allowed to continue.</p> <h2>COMMANDS</h2>
<dl> 
<dt>start; restart</dt> 
<dd>Activates the firewall using /etc/firehol/firehol.conf.</dd>
</dl> <p>Use of the term restart is allowed for compatibility with common init implementations.</p> <dl> 
<dt>try</dt> 
<dd>Activates the firewall, waiting for the user to type the word commit. If this word is not typed within 30 seconds, the previous firewall is restored.</dd> 
<dt>stop</dt> 
<dd>Stops a running <a href="/docs/linux/man/8-iptables/">iptables</a>(8) firewall by clearing all of the tables and chains and setting the default policies to ACCEPT. This will allow all traffic to pass unchecked.</dd> 
<dt>condrestart</dt> 
<dd>Restarts the FireHOL firewall only if it is already active. This is the generally expected behaviour (but opposite to FireHOL prior to 2.0.0-pre4).</dd> 
<dt>status</dt> 
<dd>Shows the running firewall, using /sbin/iptables -nxvL | less.</dd> 
<dt>save</dt> 
<dd>Start the firewall and then save it using <a href="/docs/linux/man/8-iptables-save/">iptables-save</a>(8) to the location given by FIREHOL_AUTOSAVE. See firehol-defaults.conf(5) for more information.</dd>
</dl> <p>The required kernel modules are saved to an executable shell script /var/spool/firehol/last_save_modules.sh, which can be called during boot if a firewall is to be restored.</p> <p><b>Note</b></p>
<p>External changes may cause a firewall restored after a reboot to not work as intended where starting the firewall with FireHOL will work.</p>
<p>This is because as part of starting a firewall, FireHOL checks some changeable values. For instance the current kernel configuration is checked (for client port ranges), and RPC servers are queried (to allow correct functioning of the NFS service).</p> <dl> 
<dt>debug</dt> 
<dd>Parses the configuration file but instead of activating it, FireHOL shows the generated <a href="/docs/linux/man/8-iptables/">iptables</a>(8) statements.</dd> 
<dt>explain</dt> 
<dd>Enters an interactive mode where FireHOL accepts normal configuration commands and presents the generated <a href="/docs/linux/man/8-iptables/">iptables</a>(8) commands for each of them, together with some reasoning for its purpose.</dd>
</dl> <p>Additionally, FireHOL automatically generates a configuration script based on the successful commands given.</p>
<p>Some extra commands are available in explain mode.</p>
<dl> 
<dt>help</dt> 
<dd>Present some help</dd> 
<dt>show</dt> 
<dd>Present the generated configuration</dd> 
<dt>quit</dt> 
<dd>Exit interactive mode and quit</dd>
</dl> <dl> 
<dt>helpme; wizard</dt> 
<dd>Tries to guess the FireHOL configuration needed for the current machine.</dd>
</dl> <p>FireHOL will not stop or alter the running firewall. The configuration file is given in the standard output of firehol, thus firehol helpme &gt; /tmp/firehol.conf will produce the output in /tmp/firehol.conf.</p>
<p>The generated FireHOL configuration <i>must</i> be edited before use on your systems. You are required to take a number of decisions; the comments in the generated file will instruct you in the choices you must make.</p> <h2>FILES</h2>
<p>/etc/firehol/firehol.conf</p> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>firehol.conf(5) - FireHOL configuration</dd> 
<dt>•</dt> 
<dd>firehol-defaults.conf(5) - control variables</dd> 
<dt>•</dt> 
<dd><a href="http://firehol.org/">FireHOL Website</a></dd> 
<dt>•</dt> 
<dd><a href="http://firehol.org/firehol-manual.pdf">FireHOL Online PDF Manual</a></dd> 
<dt>•</dt> 
<dd><a href="http://firehol.org/documentation/">FireHOL Online Documentation</a></dd>
</dl> <h2>AUTHORS</h2>
<p>FireHOL Team; Original man page by Marc Brockschmidt.</p>
