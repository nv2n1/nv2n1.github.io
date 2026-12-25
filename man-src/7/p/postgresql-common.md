---
title: "postgresql-common(7)"
name: "postgresql-common"
section: "7"
letter: "p"
url: "/docs/linux/man/7-postgresql-common/"
description: "pg_wrapper – wrapper for PostgreSQL client commands"
---

<p>pg_wrapper – wrapper for PostgreSQL client commands</p> <h2>SYNOPSIS</h2>
<p>client-program [--cluster version/cluster] [...]</p><p>(client-program: psql, createdb, dropuser, and all other client programs installed in /usr/lib/postgresql/version/bin).</p><h2>DESCRIPTION</h2>
<p>This program is run only as a link to names which correspond to PostgreSQL programs in /usr/lib/postgresql/<i>version</i>/bin. It determines the configured cluster and database for the user and calls the appropriate version of the desired program to connect to that cluster and database, supplying any specified options to that command.</p>
<p>The target cluster is selected by the following means, in descending order of precedence:</p>
<ul> <li>explicit specification with the <b>--host</b> option</li> <li>explicit specification with the <b>--cluster</b> option</li> <li>if the <b>PGHOST</b> environment variable is set, no further cluster selection is performed. The default PostgreSQL version and port number (from the command line, the environment variable <b>PGPORT</b>, or default 5432) will be used.</li> <li>explicit specification with the <b>PGCLUSTER</b> environment variable</li> <li>if a port is given (either via <b>-p</b>, <b>--port</b>, or <b>PGPORT</b>), and no host is given, the local cluster matching that port number is used</li> <li>matching entry in ~/.postgresqlrc (see <b>postgresqlrc</b>(5)), if that file exists</li> <li>matching entry in /etc/postgresql-common/user_clusters (see <b>user_clusters</b>(5)), if that file exists</li> <li>If only one cluster exists on the local system, that one will be selected.</li> <li>If several clusters exist on the local system, the one listening on the default port 5432 will be selected.</li>
</ul>
<p>If none of these rules match, <b>pg_wrapper</b> does not set any environment variables and the program called will likely error out with a message like &quot;could not connect to server: Connection refused&quot;.</p>
<p>For <b>psql</b>, <b>pg_archivecleanup</b>, and <b>pg_isready</b>, <b>pg_wrapper</b> will always use the binary from the newest PostgreSQL version installed, as these are downwards compatible. If the cluster version is older than 9.2, the newest considered binary version is 14.</p>
<p>Note that <b>pg_wrapper</b> needs to be able to read the server config to get the port number to connect to. If a non-standard port is configured in a place that pg_wrapper cannot read, connecting will fail. This particularly holds if the port was configured via <b>ALTER SYSTEM</b> in postgresql.auto.conf and pg_wrapper is invoked as any user other than <b>postgres</b> and <b>root</b>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--cluster</b> <i>version</i><b>/</b><i>cluster</i></dt> 
 
<dt><b>--cluster</b> <i>version</i><b>/</b><i>host</i><b>:</b>[<i>port</i>]</dt> 
<dd><i>cluster</i> is either the name of a cluster on the local system, or takes the form <i>host</i>:<i>port</i> for a remote cluster. If <i>port</i> is left empty (i. e. you just specify <i>host:</i>), it defaults to 5432.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>PGCLUSTER</b></dt> 
<dd>If $PGCLUSTER is set, its value (of the form <i>version</i>/<i>cluster</i>) specifies the desired cluster, similar to the <b>--cluster</b> option. However, if <b>--cluster</b> is specified, it overrides the value of $PGCLUSTER.</dd> 
<dt><b>PG_CLUSTER_CONF_ROOT</b></dt> 
<dd>This specifies an alternative base directory for cluster configurations. This is usually /etc/postgresql/, but for testing/development purposes you can change this to point to e. g. your home directory, so that you can use the postgresql-common tools without root privileges.</dd> 
<dt><b>PGSYSCONFDIR</b></dt> 
<dd>This is the location of PostgreSQL's and postgresql-common's global configuration (e. g. pg_service.conf, <b>user_clusters</b>(5)). The default is /etc/postgresql-common/.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/etc/postgresql-common/user_clusters</dt> 
<dd>stores the default cluster and database for users and groups as set by the administrators.</dd> 
<dt>$HOME/.postgresqlrc</dt> 
<dd>stores defaults set by the user himself.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>user_clusters</b>(5), <b>postgresqlrc</b>(5)</p> <h2>AUTHOR</h2>
<p>Martin Pitt &lt;mpitt@debian.org&gt;</p>
