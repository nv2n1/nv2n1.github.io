---
title: "pg_renamecluster(1)"
name: "pg_renamecluster"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pg_renamecluster/"
description: "pg_renamecluster – rename a PostgreSQL cluster"
---

<p>pg_renamecluster – rename a PostgreSQL cluster</p> <h2>SYNOPSIS</h2>
<pre><code>pg_renamecluster version oldname newname</code></pre><h2>DESCRIPTION</h2>
<p><b>pg_renamecluster</b> changes the name of a PostgreSQL cluster, i. e. the name of the config directory in /etc/postgresql/<i>version</i>/ along with the data directory in /var/lib/postgresql/<i>version</i>/. Existing log files in /var/log/postgresql/ are also renamed. The cluster is stopped and started for the operation.</p>
<p>The following <b>postgresql.conf</b> config options are updated to refer to the changed path names: <b>data_directory</b>, <b>hba_file</b>, <b>ident_file</b>, <b>external_pid_file</b>, <b>stats_temp_directory</b>, <b>cluster_name</b>.</p> <h2>OPTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><b>pg_createcluster</b>(8), <b>pg_dropcluster</b>(8), <b>pg_lsclusters</b>(1), <b><a href="/docs/linux/man/1-pg_wrapper/">pg_wrapper</a></b>(1)</p> <h2>AUTHOR</h2>
<p>Christoph Berg &lt;myon@debian.org&gt;</p>
