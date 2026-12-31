---
title: "kpropd(8)"
name: "kpropd"
section: "8"
letter: "k"
url: "/docs/linux/man/8-kpropd/"
description: "kpropd – Kerberos V5 replica KDC update server"
---

<p>kpropd – Kerberos V5 replica KDC update server</p> <h2>SYNOPSIS</h2>
<pre><code>kpropd [-r realm] [-A admin_server] [-a acl_file] [-f replica_dumpfile] [-F principal_database] [-p kdb5_util_prog] [-P port] [--pid-file=pid_file] [-D] [-d] [-s keytab_file]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>kpropd</i> command runs on the replica KDC server. It listens for update requests made by the <i>kprop</i> program. If incremental propagation is enabled, it periodically requests incremental updates from the primary KDC.</p>
<p>When the replica receives a kprop request from the primary, kpropd accepts the dumped KDC database and places it in a file, and then runs <i>kdb5_util</i> to load the dumped database into the active database which is used by <i>krb5kdc</i>. This allows the primary Kerberos server to use <i>kprop</i> to propagate its database to the replica servers. Upon a successful download of the KDC database file, the replica Kerberos server will have an up-to-date KDC database.</p>
<p>Where incremental propagation is not used, kpropd is commonly invoked out of inetd(8) as a nowait service. This is done by adding a line to the <b>/etc/inetd.conf</b> file which looks like this:</p> 
<pre>kprop  stream  tcp  nowait  root  /usr/local/sbin/kpropd  kpropd
</pre>
<p>kpropd can also run as a standalone daemon, backgrounding itself and waiting for connections on port 754 (or the port specified with the <b>-P</b> option if given). Standalone mode is required for incremental propagation. Starting in release 1.11, kpropd automatically detects whether it was run from inetd and runs in standalone mode if it is not. Prior to release 1.11, the <b>-S</b> option is required to run kpropd in standalone mode; this option is now accepted for backward compatibility but does nothing.</p>
<p>Incremental propagation may be enabled with the <b>iprop_enable</b> variable in <i>kdc.conf</i>. If incremental propagation is enabled, the replica periodically polls the primary KDC for updates, at an interval determined by the <b>iprop_replica_poll</b> variable. If the replica receives updates, kpropd updates its log file with any updates from the primary. <i>kproplog</i> can be used to view a summary of the update entry log on the replica KDC. If incremental propagation is enabled, the principal <b>kiprop/replicahostname@REALM</b> (where <i>replicahostname</i> is the name of the replica KDC host, and <i>REALM</i> is the name of the Kerberos realm) must be present in the replica's keytab file.</p>
<p><i>kproplog</i> can be used to force full replication when iprop is enabled.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-r</b> <i>realm</i></dt> 
<dd>Specifies the realm of the primary server.</dd> 
<dt><b>-A</b> <i>admin_server</i></dt> 
<dd>Specifies the server to be contacted for incremental updates; by default, the primary admin server is contacted.</dd> 
<dt><b>-f</b> <i>file</i></dt> 
<dd>Specifies the filename where the dumped principal database file is to be stored; by default the dumped database file is <b>/etc</b><b>/krb5kdc</b><b>/from_master</b>.</dd> 
<dt><b>-F</b> <i>kerberos_db</i></dt> 
<dd>Path to the Kerberos database file, if not the default.</dd> 
<dt><b>-p</b></dt> 
<dd>Allows the user to specify the pathname to the <i>kdb5_util</i> program; by default the pathname used is <b>/usr/sbin</b><b>/kdb5_util</b>.</dd> 
<dt><b>-D</b></dt> 
<dd>In this mode, kpropd will not detach itself from the current job and run in the background. Instead, it will run in the foreground.</dd> 
<dt><b>-d</b></dt> 
<dd>Turn on debug mode. kpropd will print out debugging messages during the database propogation and will run in the foreground (implies <b>-D</b>).</dd> 
<dt><b>-P</b></dt> 
<dd>Allow for an alternate port number for kpropd to listen on. This is only useful in combination with the <b>-S</b> option.</dd> 
<dt><b>-a</b> <i>acl_file</i></dt> 
<dd>Allows the user to specify the path to the kpropd.acl file; by default the path used is <b>/etc</b><b>/krb5kdc</b><b>/kpropd.acl</b>.</dd> 
<dt><b>--pid-file</b>=<i>pid_file</i></dt> 
<dd>In standalone mode, write the process ID of the daemon into <i>pid_file</i>.</dd> 
<dt><b>-s</b> <i>keytab_file</i></dt> 
<dd>Path to a keytab to use for acquiring acceptor credentials.</dd> 
<dt><b>-x</b> <i>db_args</i></dt> 
<dd>Database-specific arguments. See <i>Database Options</i> in <i>kadmin</i> for supported arguments.</dd>
</dl><h2>FILES</h2> <dl> 
<dt><b>kpropd.acl</b></dt> 
<dd>Access file for kpropd; the default location is <b>/usr/local/var/krb5kdc/kpropd.acl</b>. Each entry is a line containing the principal of a host from which the local machine will allow Kerberos database propagation via <i>kprop</i>.</dd>
</dl><h2>ENVIRONMENT</h2>
<p>See <i>kerberos</i> for a description of Kerberos environment variables.</p> <h2>SEE ALSO</h2>
<p><i>kprop</i>, <i>kdb5_util</i>, <i>krb5kdc</i>, <i>kerberos</i>, inetd(8)</p> <h2>AUTHOR</h2>
<p>MIT</p> <h2>COPYRIGHT</h2>
<p>1985-2025, MIT</p>
