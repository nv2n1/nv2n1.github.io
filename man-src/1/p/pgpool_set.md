---
title: "PGPOOL_SET(1)"
name: "pgpool_set"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pgpool_set/"
description: "PGPOOL_SET – change a configuration parameter"
---

<p>PGPOOL_SET – change a configuration parameter</p> <h2>SYNOPSIS</h2>
<pre><code>   PGPOOL SET  configuration_parameter { TO | = } { value | 'value' | DEFAULT }
  </code></pre><h2>DESCRIPTION</h2>
<p>The <b>PGPOOL SET</b> command changes the value of Pgpool-II configuration parameters for the current session. This command is similar to the <b></b><b>SET</b>[1] command in PostgreSQL with an addition of PGPOOL keyword to distinguish it from the PostgreSQL SET command. Many of the configuration parameters listed in Chapter 5, Server Configuration, in the documentation can be changed on-the-fly with <b>PGPOOL SET</b> and it only affects the value used by the current session.</p> <h2>EXAMPLES</h2>
<p>Change the value of client_idle_limit parameter:</p>
 <pre>     PGPOOL SET client_idle_limit = 350;
    </pre> <p>Reset the value of client_idle_limit parameter to default:</p>
 <pre>     PGPOOL SET client_idle_limit TO DEFAULT;
    </pre> <p>Change the value of log_min_messages parameter:</p>
 <pre>     PGPOOL SET log_min_messages TO INFO;
    </pre>  <h2>SEE ALSO</h2>
<p>PGPOOL RESET (<b>PGPOOL_RESET</b>(1)), PGPOOL SHOW (<b>PGPOOL_SHOW</b>(1))</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd><b>SET</b></dd>
</dl>
<p>https://www.postgresql.org/docs/current/static/sql-set.html</p>
