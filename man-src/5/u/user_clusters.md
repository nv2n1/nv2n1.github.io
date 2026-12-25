---
title: "user_clusters(5)"
name: "user_clusters"
section: "5"
letter: "u"
url: "/docs/linux/man/5-user_clusters/"
description: "user_clusters – File linking users to PostgreSQL clusters"
---

<p>user_clusters – File linking users to PostgreSQL clusters</p>
 <h2>DESCRIPTION</h2>
<p>The file <b>/etc/postgresql-common/user_clusters</b> maps users against the database clusters to which they will connect by default. However, every user can override these settings in <b>~/.postgresqlrc.</b></p>
<p>When scanning this file, the first matching line will be used. It is a good idea to provide a default explicitly, with a final line where both user and group are set to <b>*</b>.</p>
<p>If there is no default, the implicit default is to connect to the cluster listening on port 5432 and to the database matching the user's login name.</p>
 <h2>FORMAT</h2>
<p>Comments are introduced by the character <b>#</b>. Comments may follow data on a line; the first comment character terminates the data. Leading whitespace and blank lines are ignored.</p>
<p>Each uncommented, non-blank line must describe a user, group or the default (where both user and group are set to <b>*</b>).</p>
<p>Fields must be given in the following order, separated by white space:</p>

<dl> 
<dt><b>USER</b></dt> 
<dd>The login id of the Unix user to whom this line applies. The wildcard character <b>*</b> means any user.</dd> 
<dt><b>GROUP</b></dt> 
<dd>The group name of the Unix group to which this line applies. The wildcard character <b>*</b> means any group.</dd> 
<dt><b>VERSION</b></dt> 
<dd>The major PostgreSQL version of the cluster to connect to.</dd> 
<dt><b>CLUSTER</b></dt> 
<dd>The name of a cluster to connect to. A remote cluster is specified with <i>host</i>:<i>port</i>. If port is empty, it defaults to 5432.</dd> 
<dt><b>DATABASE</b></dt> 
<dd>Within the cluster, the database to which the user will connect by default if he does not specify a database on the command line. If this is <b>*</b>, the default database will be the one named by the user's login id.  </dd>
</dl> <h2>NOTES</h2>
<p>Since the first matching line is used, the default line must come last.</p> <h2>SEE ALSO</h2>
<p><b>pg_wrapper</b>(1),<b> postgresqlrc</b>(5)</p>
