---
title: "pg_dropcluster(1)"
name: "pg_dropcluster"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pg_dropcluster/"
description: "pg_dropcluster – completely delete a PostgreSQL cluster"
---

<p>pg_dropcluster – completely delete a PostgreSQL cluster</p> <h2>SYNOPSIS</h2>
<pre><code>pg_dropcluster [--stop] cluster-version cluster-name</code></pre><h2>DESCRIPTION</h2>
<p>This program removes all files that belong to a given PostgreSQL cluster; that includes the data, wal, and tablespace directories, the log file, and all configuration files that were created by <b>pg_createcluster</b>(1). If the configuration directory (/etc/postgresql/<i>version</i>/<i>cluster</i>) is empty after this, it is removed as well. An empty socket directory other than <b>/var/run/postgresql</b> or <b>/tmp</b> is also removed.</p>
<p>Usually a cluster which still has a running server attached will not be deleted. To override this, the <b>--stop</b> option forces a server shutdown before the files are removed.</p> <h2>SEE ALSO</h2>
<p><b>pg_createcluster</b>(1), <b>pg_ctlcluster</b>(1)</p> <h2>AUTHOR</h2>
<p>Martin Pitt &lt;mpitt@debian.org&gt;</p>
