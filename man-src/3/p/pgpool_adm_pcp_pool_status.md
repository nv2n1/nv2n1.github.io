---
title: "pgpool_adm_pcp_pool_status(3)"
name: "pgpool_adm_pcp_pool_status"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pgpool_adm_pcp_pool_status/"
description: "pgpool_adm_pcp_pool_status – a function to retrieves parameters in pgpool.conf."
---

<p>pgpool_adm_pcp_pool_status – a function to retrieves parameters in pgpool.conf.</p> <h2>SYNOPSIS</h2>
<pre><code>pcp_pool_status returns setof record(text host, integer port, text username, text password, out item text, out value text, out description text);
pcp_pool_status returns setof record(text pcp_server, out item text, out value text, out description text);</code></pre><h2>DESCRIPTION</h2>
<p><b>pcp_pool_status</b> retrieves parameters in pgpool.conf.</p> <h2>ARGUMENTS</h2>
<p><i>pcp_server</i></p>
<p>The foreign server name for pcp server.</p>
<p><b>Other arguments </b></p>
<p>See <b><a href="/docs/linux/man/1-pcp_common_options/">pcp_common_options</a></b>(1).</p> <h2>EXAMPLE</h2>
<p>Here is an example output:</p>
 <pre>    test=# SELECT * FROM pcp_pool_status(host =&gt; 'localhost', port =&gt; 11001, username =&gt; 't-ishii', password =&gt; 't-ishii') WHERE item ~ 'backend.*0';
    item           |                     value                      |          description
    -------------------------+------------------------------------------------+-------------------------------
    backend_hostname0       | /tmp                                           | backend #0 hostname
    backend_port0           | 11002                                          | backend #0 port number
    backend_weight0         | 0.500000                                       | weight of backend #0
    backend_data_directory0 | /home/t-ishii/work/pgpool-II/current/aaa/data0 | data directory for backend #0
    backend_status0         | 2                                              | status of backend #0
    backend_flag0           | ALLOW_TO_FAILOVER                              | backend #0 flag
    (6 rows)
   </pre>
