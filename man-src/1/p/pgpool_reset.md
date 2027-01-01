---
title: "PGPOOL_RESET(1)"
name: "pgpool_reset"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pgpool_reset/"
description: "PGPOOL_RESET – restore the value of a configuration parameter to the default value"
---

<p>PGPOOL_RESET – restore the value of a configuration parameter to the default value</p> <h2>SYNOPSIS</h2>
<pre><code>   PGPOOL RESET configuration_parameter
   PGPOOL RESET ALL
  </code></pre><h2>DESCRIPTION</h2>
<p><b>PGPOOL RESET</b> command restores the value of Pgpool-II configuration parameters to the default value. The default value is defined as the value that the parameter would have had, if no <b>PGPOOL SET</b> had ever been issued for it in the current session. This command is similar to the <b></b><b>RESET</b>[1] command in PostgreSQL with an addition of PGPOOL keyword to distinguish it from the PostgreSQL RESET command.</p> <h2>PARAMETERS</h2>
<p><i>configuration_parameter</i></p>
<p>Name of a settable Pgpool-II configuration parameter. Available parameters are documented in Chapter 5, Server Configuration, in the documentation.</p>
<p>ALL</p>
<p>Resets all settable Pgpool-II configuration parameters to default values.</p> <h2>EXAMPLES</h2>
<p>Reset the value of client_idle_limit parameter:</p>
 <pre>     PGPOOL RESET client_idle_limit;
    </pre> <p>Reset the value of all parameter to default:</p>
 <pre>    PGPOOL RESET ALL;
   </pre> <h2>SEE ALSO</h2>
<p>PGPOOL SET (<b>PGPOOL_SET</b>(1)), PGPOOL SHOW (<b>PGPOOL_SHOW</b>(1))</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd><b>RESET</b></dd>
</dl>
<p>https://www.postgresql.org/docs/current/static/sql-reset.html</p>
