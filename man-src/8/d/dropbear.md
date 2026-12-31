---
title: "dropbear(8)"
name: "dropbear"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dropbear/"
description: "dropbear – lightweight SSH server"
---

<p><code>dropbear</code> – lightweight SSH server</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>dropbear</code></td> <td>[<var>flag arguments</var>] [<code>-b</code> <var>banner</var>] [<code>-r</code> <var>hostkeyfile</var>] [<code>-p</code> <var>[address:]port</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>dropbear</code> is a small SSH server</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-b</code> <var>banner</var></dt> 
<dd>bannerfile. Display the contents of the file <var>banner</var> before user login (default: none).</dd> 
<dt><code>-r</code> <var>hostkey</var></dt> 
<dd>Use the contents of the file <var>hostkey</var> for the SSH hostkey. This file is generated with <a href="/docs/linux/man/1-dropbearkey/">dropbearkey</a>(1) or automatically with the <code>-R</code> option. See “Host Key Files” below.</dd> 
<dt><code>-R</code></dt> 
<dd>Generate hostkeys automatically. See “Host Key Files” below.</dd> 
<dt><code>-F</code></dt> 
<dd>Don't fork into background.</dd> 
<dt><code>-E</code></dt> 
<dd>Log to standard error rather than syslog.</dd> 
<dt><code>-e</code></dt> 
<dd>Pass on the server environment to all child processes. This is required, for example, if Dropbear is launched on the fly from a SLURM workload manager. The environment is not passed by default. Note that this could expose secrets in environment variables from the calling process - use with caution.</dd> 
<dt><code>-m</code></dt> 
<dd>Don't display the message of the day on login.</dd> 
<dt><code>-w</code></dt> 
<dd>Disallow root logins.</dd> 
<dt><code>-s</code></dt> 
<dd>Disable password logins.</dd> 
<dt><code>-g</code></dt> 
<dd>Disable password logins for root.</dd> 
<dt><code>-t</code></dt> 
<dd>Enable two-factor authentication. Both password login and public key authentication are required. Should not be used with the <code>-s</code> option.</dd> 
<dt><code>-j</code></dt> 
<dd>Disable local port forwarding. This includes unix stream forwards.</dd> 
<dt><code>-k</code></dt> 
<dd>Disable remote port forwarding.</dd> 
<dt><code>-p</code> <var>[address:]port</var></dt> 
<dd>Listen on specified <var>address</var> and TCP <var>port</var>. If just a port is given listen on all addresses. Up to 10 can be specified (default 22 if none specified).</dd> 
<dt><code>-l</code> <var>interface</var></dt> 
<dd>Listen on the specified <var>interface</var></dd> 
<dt><code>-i</code></dt> 
<dd>Service program mode. Use this option to run <code>dropbear</code> under TCP/IP servers like inetd, tcpsvd, or tcpserver. In program mode the <code>-F</code> option is implied, and <code>-p</code> options are ignored.</dd> 
<dt><code>-P</code> <var>pidfile</var></dt> 
<dd>Specify a pidfile to create when running as a daemon. If not specified, the default is /var/run/dropbear.pid</dd> 
<dt><code>-a</code></dt> 
<dd>Allow remote hosts to connect to forwarded ports.</dd> 
<dt><code>-W</code> <var>windowsize</var></dt> 
<dd>Specify the per-channel receive window buffer size. Increasing this may improve network performance at the expense of memory use. Use -h to see the default buffer size.</dd> 
<dt><code>-K</code> <var>timeout_seconds</var></dt> 
<dd>Ensure that traffic is transmitted at a certain interval in seconds. This is useful for working around firewalls or routers that drop connections after a certain period of inactivity. The trade-off is that a session may be closed if there is a temporary lapse of network connectivity. A setting of 0 disables keepalives. If no response is received for 3 consecutive keepalives the connection will be closed.</dd> 
<dt><code>-I</code> <var>idle_timeout</var></dt> 
<dd>Disconnect the session if no traffic is transmitted or received for <var>idle_timeout</var> seconds.</dd> 
<dt><code>-M</code></dt> 
<dd>Set maximum session duration in seconds. All sessions will close after this time. If a compile-time setting was set (default is none), then setting <code>-M</code> <var>0</var> will disable the session duration timeout.</dd> 
<dt><code>-z</code></dt> 
<dd>By default Dropbear will send network traffic with the <code>AF21</code> setting for QoS, letting network devices give it higher priority. Some devices may have problems with that, <code>-z</code> can be used to disable it.</dd> 
<dt><code>-T</code> <var>max_authentication_attempts</var></dt> 
<dd>Set the number of authentication attempts allowed per connection. If unspecified the default is 10 (<code>MAX_AUTH_TRIES</code>)</dd> 
<dt><code>-c</code> <var>forced_command</var></dt> 
<dd>Disregard the command/shell provided by the user and always run <var>forced_command</var>. This also overrides any authorized_keys <code>command=</code> option. The original command is saved in the <code>SSH_ORIGINAL_COMMAND</code> environment variable (see below). <p>The forced command is started using the user's normal shell, the same as occurs for normal commands.</p> <p>Unix stream forwarding is disabled when a forced command is set, since that may allow a bypass of the forced command. Other SSH features such as TCP forwarding are still allowed by default - it may be desirable to disable those using <code>-j</code> or <code>-k</code> options when using forced command.</p> </dd> 
<dt><code>-D</code> <var>authorized_keys_dir</var></dt> 
<dd>Specify the directory to use for authorized_keys files. The default is ~/.ssh, paths with a leading ~/ will be home directory expanded.</dd> 
<dt><code>-Q</code> <var>algo</var></dt> 
<dd>Query supported algorithms. Options are kex, sig, cipher, mac, compress</dd> 
<dt><code>-V</code></dt> 
<dd>Print the version</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>Authorized Keys</dt> 
<dd>~/.ssh/authorized_keys can be set up to allow remote login with a <code>Ed25519</code>, <code>RSA</code>, or <code>ECDSA</code> key. The authorized_keys file and its containing ~/.ssh directory must only be writable by the user, otherwise Dropbear will not allow a login using public key authentication. <p>Each line is of the form</p> <pre>[restrictions] ssh-rsa AAAAB3NzaC1yc2EAAAABIwAAAIgAsp... [comment]</pre> <p>and can be extracted from a Dropbear private host key with ‘<code>dropbearkey -y</code>’. This is the same format as used by OpenSSH, though the restrictions are a subset (keys with unknown restrictions are ignored). Restrictions are comma separated, with double quotes around spaces in arguments. Available restrictions are:</p> <dl> 
<dt><code>no-port-forwarding</code></dt> 
<dd>Don't allow port forwarding for this connection, including unix streams.</dd> 
<dt><code>no-agent-forwarding</code></dt> 
<dd>Don't allow agent forwarding for this connection</dd> 
<dt><code>no-X11-forwarding</code></dt> 
<dd>Don't allow X11 forwarding for this connection</dd> 
<dt><code>no-pty</code></dt> 
<dd>Disable PTY allocation. Note that a user can still obtain most of the same functionality with other means even if no-pty is set.</dd> 
<dt><code>restrict</code></dt> 
<dd>Applies all the no- restrictions listed above.</dd> 
<dt><code>permitopen=</code>&quot;<var>host:port</var>&quot;</dt> 
<dd>Restrict local port forwarding so that connection is allowed only to the specified host and port. Multiple permitopen options separated by commas can be set in authorized_keys. Wildcard character (‘<code>*</code>’) may be used in port specification for matching any port. Hosts must be literal domain names or IP addresses.</dd> 
<dt><code>permitlisten=</code>&quot;<var>port</var>&quot;</dt> 
<dd>Restrict remote port forwarding listeners to the given port. Multiple <code>permitlisten=</code>&quot;<var>port</var>&quot; options separated by commas can be set in authorized_keys. Port can be 0 to allow the listen port to be dynamically allocated on the server.</dd> 
<dt><code>command=</code>&quot;<var>forced_command</var>&quot;</dt> 
<dd>Disregard the command provided by the user and always run <var>forced_command</var>. The <code>-c</code> command line option overrides this. See <code>-c</code> documentation for behaviour of forced commands. <p>When using <code>command=</code> it is often desirable to also use <code>restrict</code> option to avoid other SSH features that may allow additional access.</p> </dd> </dl> </dd> 
<dt>Host Key Files</dt> 
<dd>Host key files are read at startup from a standard location, by default /etc/dropbear/dropbear_dss_host_key, /etc/dropbear/dropbear_rsa_host_key, /etc/dropbear/dropbear_ecdsa_host_key and /etc/dropbear/dropbear_ed25519_host_key <p>If the <code>-r</code> command line option is specified the default files are not loaded. Host key files are of the form generated by <a href="/docs/linux/man/1-dropbearkey/">dropbearkey</a>(1). The <code>-R</code> option can be used to automatically generate keys in the default location - keys will be generated after startup when the first connection is established. This had the benefit that the system /dev/urandom random number source has a better chance of being securely seeded.</p> </dd> 
<dt>Message Of The Day</dt> 
<dd>By default the file /etc/motd will be printed for any login shell (unless disabled at compile-time). This can also be disabled per-user by creating a file ~/.hushlogin.</dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<p>Dropbear sets the standard variables <code>USER</code>, <code>LOGNAME</code>, <code>HOME</code>, <code>SHELL</code>, <code>PATH</code>, and <code>TERM</code>.</p>
<p>The variables below are set for sessions as appropriate.</p>
<dl> 
<dt><code>SSH_TTY</code></dt> 
<dd>This is set to the allocated TTY if a PTY was used.</dd> 
<dt><code>SSH_CONNECTION</code></dt> 
<dd>Contains ‘<code>&lt;remote_ip&gt; &lt;remote_port&gt; &lt;local_ip&gt; &lt;local_port&gt;</code>’.</dd> 
<dt><code>DISPLAY</code></dt> 
<dd>Set X11 forwarding is used.</dd> 
<dt><code>SSH_ORIGINAL_COMMAND</code></dt> 
<dd>If a <code>command=</code> authorized_keys option was used, the original command is specified in this variable. If a shell was requested this is set to an empty value.</dd> 
<dt><code>SSH_AUTH_SOCK</code></dt> 
<dd>Set to a forwarded ssh-agent connection.</dd>
</dl> <h2>NOTES</h2>
<p>Dropbear only supports SSH protocol version 2.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-dbclient/">dbclient</a>(1), <a href="/docs/linux/man/1-dropbearconvert/">dropbearconvert</a>(1), <a href="/docs/linux/man/1-dropbearkey/">dropbearkey</a>(1)</p>
<p><a href="https://matt.ucc.asn.au/dropbear/dropbear.html">https://matt.ucc.asn.au/dropbear/dropbear.html</a></p> <h2>AUTHORS</h2>
<p>Matt Johnston &lt;<a href="mailto:matt@ucc.asn.au">matt@ucc.asn.au</a>&gt;. <br/> Gerrit Pape &lt;<a href="mailto:pape@smarden.org">pape@smarden.org</a>&gt; wrote this manual page.</p>
