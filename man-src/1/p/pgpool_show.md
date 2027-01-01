---
title: "PGPOOL_SHOW(1)"
name: "pgpool_show"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pgpool_show/"
description: "PGPOOL_SHOW – show the value of a configuration parameter"
---

<p>PGPOOL_SHOW – show the value of a configuration parameter</p> <h2>SYNOPSIS</h2>
<pre><code>   PGPOOL SHOW configuration_parameter
   PGPOOL SHOW configuration_parameter_group
   PGPOOL SHOW ALL
  </code></pre><h2>DESCRIPTION</h2>
<p><b>PGPOOL SHOW</b> will display the current value of Pgpool-II configuration parameters. This command is similar to the <b></b><b>SHOW</b>[1] command in PostgreSQL with an addition of PGPOOL keyword to distinguish it from the PostgreSQL SHOW command.</p> <h2>PARAMETERS</h2>
<p><i>configuration_parameter</i></p>
<p>The name of a Pgpool-II configuration parameter. Available parameters are documented in Chapter 5, Server Configuration, in the documentation.</p>
<p><br/>
<b>Note</b>
<br/>
If the parameter contains uppercase letters (e.g. delegate_ip), the parameter name must be enclosed in double quotes.</p> <p><i>configuration_parameter_group</i></p>
<p>The name of the Pgpool-II configuration parameter group. Currently there are four parameter groups.</p><p>backend</p>
<p>Configuration group of all backend config parameters.</p>
<p>watchdog</p>
<p>Configuration group of all watchdog node config parameters.</p>
<p>heartbeat</p>
<p>configuration group of all watchdog heartbeat config parameters.</p>
<p>health_check</p>
<p>configuration group of all health check parameters.</p> <p>ALL</p>
<p>Show the values of all configuration parameters, with descriptions.</p> <h2>EXAMPLES</h2>
<p>Show the current setting of the parameter port:</p>
 <pre>PGPOOL SHOW port;
port
------
9999
(1 row)
    </pre> <p>Show the current setting of the parameter write_function_list:</p>
 <pre>PGPOOL SHOW write_function_list;
write_function_list
---------------------
nextval,setval
(1 row)
    </pre> <p>Show the current settings of all the configuration parameters belonging to backend group:</p>
 <pre>PGPOOL SHOW backend;
item                     |          value          |              description
-------------------------+-------------------------+-----------------------------------------------------------
backend_hostname0        | 127.0.0.1               | hostname or IP address of PostgreSQL backend.
backend_port0            | 5434                    | port number of PostgreSQL backend.
backend_weight0          | 0                       | load balance weight of backend.
backend_data_directory0  | /var/lib/pgsql/data     | data directory of the backend.
backend_flag0            | ALLOW_TO_FAILOVER       | Controls various backend behavior.
backend_hostname1        | 127.0.0.1               | hostname or IP address of PostgreSQL backend.
backend_port1            | 5432                    | port number of PostgreSQL backend.
backend_weight1          | 1                       | load balance weight of backend.
backend_data_directory1  | /home/work/installed/pg | data directory of the backend.
backend_flag1            | ALLOW_TO_FAILOVER       | Controls various backend behavior.
(10 rows)
   </pre> <p>Show all settings:</p>
 <pre>PGPOOL SHOW ALL;
item                     |          value          |              description
-------------------------+-------------------------+-----------------------------------------------------------
backend_hostname0        | 127.0.0.1               | hostname or IP address of PostgreSQL backend.
backend_port0            | 5434                    | port number of PostgreSQL backend.
backend_weight0          | 0                       | load balance weight of backend.
backend_data_directory0  | /var/lib/pgsql/data     | data directory of the backend.
backend_flag0            | ALLOW_TO_FAILOVER       | Controls various backend behavior.
backend_hostname1        | 127.0.0.1               | hostname or IP address of PostgreSQL backend.
backend_port1            | 5432                    | port number of PostgreSQL backend.
backend_weight1          | 1                       | load balance weight of backend.
backend_data_directory1  | /home/work/installed/pg | data directory of the backend.
backend_flag1            | ALLOW_TO_FAILOVER       | Controls various backend behavior.
hostname0                | localhost               | Hostname of pgpool node for watchdog connection.
.
.
.
ssl                      | off                     | Enables SSL support for frontend and backend connections
(138 rows)
   </pre> <h2>SEE ALSO</h2>
<p>PGPOOL SET (<b>PGPOOL_SET</b>(1))</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd><b>SHOW</b></dd>
</dl>
<p>https://www.postgresql.org/docs/current/static/sql-show.html</p>
