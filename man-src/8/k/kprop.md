---
title: "kprop(8)"
name: "kprop"
section: "8"
letter: "k"
url: "/docs/linux/man/8-kprop/"
description: "kprop – propagate a Kerberos V5 principal database to a replica server"
---

<p>kprop – propagate a Kerberos V5 principal database to a replica server</p> <h2>SYNOPSIS</h2>
<pre><code>kprop [-r realm] [-f file] [-d] [-P port] [-s keytab] replica_host</code></pre><h2>DESCRIPTION</h2>
<p>kprop is used to securely propagate a Kerberos V5 database dump file from the primary Kerberos server to a replica Kerberos server, which is specified by <i>replica_host</i>. The dump file must be created by <i>kdb5_util</i>.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-r</b> <i>realm</i></dt> 
<dd>Specifies the realm of the primary server.</dd> 
<dt><b>-f</b> <i>file</i></dt> 
<dd>Specifies the filename where the dumped principal database file is to be found; by default the dumped database file is normally <b>/etc</b><b>/krb5kdc</b><b>/replica_datatrans</b>.</dd> 
<dt><b>-P</b> <i>port</i></dt> 
<dd>Specifies the port to use to contact the <i>kpropd</i> server on the remote host.</dd> 
<dt><b>-d</b></dt> 
<dd>Prints debugging information.</dd> 
<dt><b>-s</b> <i>keytab</i></dt> 
<dd>Specifies the location of the keytab file.</dd>
</dl><h2>ENVIRONMENT</h2>
<p>See <i>kerberos</i> for a description of Kerberos environment variables.</p> <h2>SEE ALSO</h2>
<p><i>kpropd</i>, <i>kdb5_util</i>, <i>krb5kdc</i>, <i>kerberos</i></p> <h2>AUTHOR</h2>
<p>MIT</p> <h2>COPYRIGHT</h2>
<p>1985-2025, MIT</p>
