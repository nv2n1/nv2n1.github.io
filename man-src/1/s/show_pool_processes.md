---
title: "SHOW_POOL_PROCESSES(1)"
name: "show_pool_processes"
section: "1"
letter: "s"
url: "/docs/linux/man/1-show_pool_processes/"
description: "SHOW_POOL_PROCESSES – sends back a list of all Pgpool-II processes waiting for connections and dealing with a connection"
---

<p>SHOW_POOL_PROCESSES – sends back a list of all Pgpool-II processes waiting for connections and dealing with a connection</p> <h2>SYNOPSIS</h2>
<pre><code>   SHOW POOL_PROCESSES
  </code></pre><h2>DESCRIPTION</h2>
<p><b>SHOW POOL_PROCESSES</b> sends back a list of all Pgpool-II processes waiting for connections and dealing with a connection.</p>
<p>It has 8 columns:</p>

<p>•pool_pid is the PID of the displayed Pgpool-II process.</p>

<p>•start_time is the timestamp of when this process was launched.</p>
<p>•If child_life_time is set not 0, the time before process restarting is displayed.</p>
 
<p>•client_connection_count counts the number of times this process has been used by clients.</p>

<p>•database is the database name of the currently active backend for this process.</p>

<p>•username is the user name used in the connection of the currently active backend for this process.</p>

<p>•backend_connection_time is the creation time and date of the connection.</p>

<p>•pool_counter counts the number of times this pool of connections (process) has been used by clients.</p>

<p>•status is current status of this process. Possible values are:</p>
<p>•Execute command: Executing a command.</p>

<p>•Idle: The process is waiting for a new client command.</p>

<p>•Idle: The process is waiting for a new client command in a transaction.</p>

<p>•Wait for connection: The process is waiting for a new client connection.</p>
 <p>Here is an example session:</p>
 <pre>test=# show pool_processes;
 pool_pid |                      start_time                      | client_connection_count | database | username | backend_connection_time | pool_counter |       status
----------+------------------------------------------------------+-------------------------+----------+----------+-------------------------+--------------+---------------------
 32641    | 2021-09-28 04:40:45                                  | 0                       |          |          |                         |              | Wait for connection
 32642    | 2021-09-28 04:40:45                                  | 0                       |          |          |                         |              | Wait for connection
 32643    | 2021-09-28 04:40:45                                  | 0                       | test     | kawamoto | 2021-09-28 04:40:48     | 1            | Idle
 32644    | 2021-09-28 04:40:45                                  | 0                       | test     | kawamoto | 2021-09-28 04:43:15     | 1            | Execute command
 32645    | 2021-09-28 04:40:45                                  | 0                       |          |          |                         |              | Wait for connection
 32646    | 2021-09-28 04:40:45                                  | 0                       |          |          |                         |              | Wait for connection
 32647    | 2021-09-28 04:40:45                                  | 0                       |          |          |                         |              | Wait for connection
 32648    | 2021-09-28 04:40:45 (3:15 before process restarting) | 2                       |          |          |                         |              | Wait for connection
(8 rows)
   </pre>
