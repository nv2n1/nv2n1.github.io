---
title: "krb5kdc(8)"
name: "krb5kdc"
section: "8"
letter: "k"
url: "/docs/linux/man/8-krb5kdc/"
description: "krb5kdc – Kerberos V5 KDC"
---

<p>krb5kdc – Kerberos V5 KDC</p> <h2>SYNOPSIS</h2>
<pre><code>krb5kdc [-x db_args] [-d dbname] [-k keytype] [-M mkeyname] [-p portnum] [-m] [-r realm] [-n] [-w numworkers] [-P pid_file] [-T time_offset]</code></pre><h2>DESCRIPTION</h2>
<p>krb5kdc is the Kerberos version 5 Authentication Service and Key Distribution Center (AS/KDC).</p> <h2>OPTIONS</h2>
<p>The <b>-r</b> <i>realm</i> option specifies the realm for which the server should provide service. This option may be specified multiple times to serve multiple realms. If no <b>-r</b> option is given, the default realm (as specified in <i>krb5.conf</i>) will be served.</p>
<p>The <b>-d</b> <i>dbname</i> option specifies the name under which the principal database can be found. This option does not apply to the LDAP database.</p>
<p>The <b>-k</b> <i>keytype</i> option specifies the key type of the master key to be entered manually as a password when <b>-m</b> is given; the default is <b>aes256-cts-hmac-sha1-96</b>.</p>
<p>The <b>-M</b> <i>mkeyname</i> option specifies the principal name for the master key in the database (usually <b>K/M</b> in the KDC's realm).</p>
<p>The <b>-m</b> option specifies that the master database password should be fetched from the keyboard rather than from a stash file.</p>
<p>The <b>-n</b> option specifies that the KDC does not put itself in the background and does not disassociate itself from the terminal.</p>
<p>The <b>-P</b> <i>pid_file</i> option tells the KDC to write its PID into <i>pid_file</i> after it starts up. This can be used to identify whether the KDC is still running and to allow init scripts to stop the correct process.</p>
<p>The <b>-p</b> <i>portnum</i> option specifies the default UDP and TCP port numbers which the KDC should listen on for Kerberos version 5 requests, as a comma-separated list. This value overrides the port numbers specified in the <i>[kdcdefaults]</i> section of <i>kdc.conf</i>, but may be overridden by realm-specific values. If no value is given from any source, the default port is 88.</p>
<p>The <b>-w</b> <i>numworkers</i> option tells the KDC to fork <i>numworkers</i> processes to listen to the KDC ports and process requests in parallel. The top level KDC process (whose pid is recorded in the pid file if the <b>-P</b> option is also given) acts as a supervisor. The supervisor will relay SIGHUP signals to the worker subprocesses, and will terminate the worker subprocess if the it is itself terminated or if any other worker process exits.</p>
<p>The <b>-x</b> <i>db_args</i> option specifies database-specific arguments. See <i>Database Options</i> in <i>kadmin</i> for supported arguments.</p>
<p>The <b>-T</b> <i>offset</i> option specifies a time offset, in seconds, which the KDC will operate under. It is intended only for testing purposes.</p> <h2>EXAMPLE</h2>
<p>The KDC may service requests for multiple realms (maximum 32 realms). The realms are listed on the command line. Per-realm options that can be specified on the command line pertain for each realm that follows it and are superseded by subsequent definitions of the same option.</p>
<p>For example:</p> 
<pre>krb5kdc -p 2001 -r REALM1 -p 2002 -r REALM2 -r REALM3
</pre>
<p>specifies that the KDC listen on port 2001 for REALM1 and on port 2002 for REALM2 and REALM3. Additionally, per-realm parameters may be specified in the <i>kdc.conf</i> file. The location of this file may be specified by the <b>KRB5_KDC_PROFILE</b> environment variable. Per-realm parameters specified in this file take precedence over options specified on the command line. See the <i>kdc.conf</i> description for further details.</p> <h2>ENVIRONMENT</h2>
<p>See <i>kerberos</i> for a description of Kerberos environment variables.</p>
<p>As of release 1.22, krb5kdc supports systemd socket activation via the LISTEN_PID and LISTEN_FDS environment variables. Sockets provided by the caller must correspond to configured listener addresses (via the <b>kdc_listen</b> variable or equivalent) or they will be ignored. Any configured listener addresses that do not correspond to caller-provided sockets will be ignored if socket activation is used.</p> <h2>SEE ALSO</h2>
<p><i>kdb5_util</i>, <i>kdc.conf</i>, <i>krb5.conf</i>, <i>kdb5_ldap_util</i>, <i>kerberos</i></p> <h2>AUTHOR</h2>
<p>MIT</p> <h2>COPYRIGHT</h2>
<p>1985-2025, MIT</p>
