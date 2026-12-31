---
title: "kadmind(8)"
name: "kadmind"
section: "8"
letter: "k"
url: "/docs/linux/man/8-kadmind/"
description: "kadmind – KADM5 administration server"
---

<p>kadmind – KADM5 administration server</p> <h2>SYNOPSIS</h2>
<pre><code>kadmind [-x db_args] [-r realm] [-m] [-nofork] [-proponly] [-port port-number] [-P pid_file] [-p kdb5_util_path] [-K kprop_path] [-k kprop_port] [-F dump_file]</code></pre><h2>DESCRIPTION</h2>
<p>kadmind starts the Kerberos administration server. kadmind typically runs on the primary Kerberos server, which stores the KDC database. If the KDC database uses the LDAP module, the administration server and the KDC server need not run on the same machine. kadmind accepts remote requests from programs such as <i>kadmin</i> and <i>kpasswd</i> to administer the information in these database.</p>
<p>kadmind requires a number of configuration files to be set up in order for it to work:</p> <dl> 
<dt><b><i>kdc.conf</i></b></dt> 
<dd>The KDC configuration file contains configuration information for the KDC and admin servers. kadmind uses settings in this file to locate the Kerberos database, and is also affected by the <b>acl_file</b>, <b>dict_file</b>, <b>kadmind_port</b>, and iprop-related settings.</dd> 
<dt><b><i>kadm5.acl</i></b></dt> 
<dd>kadmind's ACL (access control list) tells it which principals are allowed to perform administration actions. The pathname to the ACL file can be specified with the <b>acl_file</b> <i>kdc.conf</i> variable; by default, it is <b>/etc</b><b>/krb5kdc</b><b>/kadm5.acl</b>.</dd>
</dl><p>After the server begins running, it puts itself in the background and disassociates itself from its controlling terminal.</p>
<p>kadmind can be configured for incremental database propagation. Incremental propagation allows replica KDC servers to receive principal and policy updates incrementally instead of receiving full dumps of the database. This facility can be enabled in the <i>kdc.conf</i> file with the <b>iprop_enable</b> option. Incremental propagation requires the principal <b>kiprop/PRIMARY\@REALM</b> (where PRIMARY is the primary KDC's canonical host name, and REALM the realm name). In release 1.13, this principal is automatically created and registered into the datebase.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-r</b> <i>realm</i></dt> 
<dd>specifies the realm that kadmind will serve; if it is not specified, the default realm of the host is used.</dd> 
<dt><b>-m</b></dt> 
<dd>causes the master database password to be fetched from the keyboard (before the server puts itself in the background, if not invoked with the <b>-nofork</b> option) rather than from a file on disk.</dd> 
<dt><b>-nofork</b></dt> 
<dd>causes the server to remain in the foreground and remain associated to the terminal.</dd> 
<dt><b>-proponly</b></dt> 
<dd>causes the server to only listen and respond to Kerberos replica incremental propagation polling requests. This option can be used to set up a hierarchical propagation topology where a replica KDC provides incremental updates to other Kerberos replicas.</dd> 
<dt><b>-port</b> <i>port-number</i></dt> 
<dd>specifies the port on which the administration server listens for connections. The default port is determined by the <b>kadmind_port</b> configuration variable in <i>kdc.conf</i>.</dd> 
<dt><b>-P</b> <i>pid_file</i></dt> 
<dd>specifies the file to which the PID of kadmind process should be written after it starts up. This file can be used to identify whether kadmind is still running and to allow init scripts to stop the correct process.</dd> 
<dt><b>-p</b> <i>kdb5_util_path</i></dt> 
<dd>specifies the path to the kdb5_util command to use when dumping the KDB in response to full resync requests when iprop is enabled.</dd> 
<dt><b>-K</b> <i>kprop_path</i></dt> 
<dd>specifies the path to the kprop command to use to send full dumps to replicas in response to full resync requests.</dd> 
<dt><b>-k</b> <i>kprop_port</i></dt> 
<dd>specifies the port by which the kprop process that is spawned by kadmind connects to the replica kpropd, in order to transfer the dump file during an iprop full resync request.</dd> 
<dt><b>-F</b> <i>dump_file</i></dt> 
<dd>specifies the file path to be used for dumping the KDB in response to full resync requests when iprop is enabled.</dd> 
<dt><b>-x</b> <i>db_args</i></dt> 
<dd>specifies database-specific arguments. See <i>Database Options</i> in <i>kadmin</i> for supported arguments.</dd>
</dl><h2>ENVIRONMENT</h2>
<p>See <i>kerberos</i> for a description of Kerberos environment variables.</p>
<p>As of release 1.22, kadmind supports systemd socket activation via the LISTEN_PID and LISTEN_FDS environment variables. Sockets provided by the caller must correspond to configured listener addresses (via the <b>kadmind_listen</b> or <b>kpasswd_listen</b> variables or equivalents) or they will be ignored. Any configured listener addresses that do not correspond to caller-provided sockets will be ignored if socket activation is used.</p> <h2>SEE ALSO</h2>
<p><i>kpasswd</i>, <i>kadmin</i>, <i>kdb5_util</i>, <i>kdb5_ldap_util</i>, <i>kadm5.acl</i>, <i>kerberos</i></p> <h2>AUTHOR</h2>
<p>MIT</p> <h2>COPYRIGHT</h2>
<p>1985-2025, MIT</p>
