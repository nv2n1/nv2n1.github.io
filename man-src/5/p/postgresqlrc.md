---
title: "postgresqlrc(5)"
name: "postgresqlrc"
section: "5"
letter: "p"
url: "/docs/linux/man/5-postgresqlrc/"
description: "~/.postgresqlrc – Per-user PostgreSQL cluster configuration"
---

<p>~/.postgresqlrc – Per-user PostgreSQL cluster configuration</p>
 <h2>DESCRIPTION</h2>
<p>The file <b>~/.postgresqlrc</b> configures the default PostgreSQL version/cluster and the default database for an user. If it is not present, the system-wide file <b>/etc/postgresql-common/user_clusters</b> is used instead.</p>
 <h2>FORMAT</h2>
<p>Comments are introduced by the character <b>#</b>. Comments may follow data on a line; the first comment character terminates the data. Leading whitespace and blank lines are ignored.</p>
<p>The first uncommented, non-blank line is used, all following lines are ignored.</p>
<p>Fields must be given in the following order, separated by white space:</p>

<dl> 
<dt><b>VERSION</b></dt> 
<dd>The major PostgreSQL version of the cluster to connect to.</dd> 
<dt><b>CLUSTER</b></dt> 
<dd>The name of a cluster to connect to. A remote cluster is specified with <i>host</i>:<i>port</i>. If port is empty, it defaults to 5432.</dd> 
<dt><b>DATABASE</b></dt> 
<dd>Within the cluster, the database to which the user will connect by default if he does not specify a database on the command line. If this is <b>*</b>, the default database will be the one named by the user's login id.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>pg_wrapper</b>(1), <b>user_clusters</b>(5)</p>
