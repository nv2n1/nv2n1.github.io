---
title: "Gearman::Server::Client(3)"
name: "gearman-server-client"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gearman-server-client/"
description: "Used by Gearman::Server to instantiate connections from clients. Clients speak either a binary protocol, for normal operation (calling functions, grabbing function call requests, returning function values, etc), or a..."
---

<p>Gearman::Server::Client – client for gearmand-perl</p> <h2>NAME</h2>
<p>Used by Gearman::Server to instantiate connections from clients. Clients speak either a binary protocol, for normal operation (calling functions, grabbing function call requests, returning function values, etc), or a text-based line protocol, for relatively rare administrative / monitoring commands.</p>
<p>The binary protocol commands aren't currently documented. (FIXME) But they're well-implemented in Gearman::Client, Gearman::Worker, and Gearman::Client::Async, if that's any consolation.</p>
<p>The line-based administrative commands are documented below.</p> <h2>Binary Protocol Structure</h2>
<p>All binary protocol exchanges between clients (which can be callers, workers, or both) and the Gearman server have common packet header:</p>

<pre>  4 byte magic  -- either &quot;\0REQ&quot; for requests to the server, or
                   &quot;\0RES&quot; for responses from the server
  4 byte type   -- network order integer, representing the packet type
  4 byte length -- network order length, for data segment.
  data          -- optional, if length is non-zero
</pre> <h2>Binary Protocol Commands</h2> <h3>echo_req (type=16)</h3>
<p>A debug command. The server will reply with the same data, in a echo_res (type=17) packet.</p> <h3>(and many more...)</h3>
<p>FIXME: auto-generate protocol docs from internal Gearman::Util table, once annotated with some English?</p> <h2>Line based commands</h2>
<p>These commands are used for administrative or statistic tasks to be done on the gearman server. They can be entered using a line based client (telnet, etc.) by connecting to the listening port (7003) and are also intended to be machine parsable.</p> <h3>&quot;workers&quot;</h3>
<p>Emits list of registered workers, their fds, IPs, client ids, and list of registered abilities (function names they can do). Of format:</p>

<pre>  fd ip.x.y.z client_id : func_a func_b func_c
  fd ip.x.y.z client_id : func_a func_b func_c
  fd ip.x.y.z client_id : func_a func_b func_c
  .
</pre>
<p>It ends with a line with just a period.</p> <h3>&quot;status&quot;</h3>
<p>The output format of this function is tab separated columns as follows, followed by a line consisting of a fullstop and a newline (&quot;.\n&quot;) to indicate the end of output.</p>
<dl> 
<dt>Function name</dt> 
<dd>A string denoting the name of the function of the job</dd> 
<dt>Number in queue</dt> 
<dd>A positive integer indicating the total number of jobs for this function in the queue. This includes currently running ones as well (next column)</dd> 
<dt>Number of jobs running</dt> 
<dd>A positive integer showing how many jobs of this function are currently running</dd> 
<dt>Number of capable workers</dt> 
<dd>A positive integer denoting the maximum possible count of workers that could be doing this job. Though they may not all be working on it due to other tasks holding them busy.</dd>
</dl> <h3>&quot;jobs&quot;</h3>
<p>Output format is zero or more lines of:</p>

<pre>    [Job function name]\t[Uniq (coalescing) key]\t[Worker address]\t[Number of listeners]\n
</pre>
<p>Follows by a single line of:</p>

<pre>    .\n
</pre>
<p>\t is a literal tab character \n is perl's definition of newline (literal \n on linux, something else on win32)</p> <h3>&quot;clients&quot;</h3>
<p>Output format is zero or more sections of:</p>

<p>One line of:</p>
<pre>    [Client Address]\n
</pre>
<p>Followed by zero or more lines of:</p>

<pre>    \t[Job Function]\t[Uniq (coalescing) key]\t[Worker Address]\n
</pre> <p>Follows by a single line of:</p>

<pre>    .\n
</pre>
<p>\t is a literal tab character \n is perl's definition of newline (literal \n on linux, something else on win32)</p> <h3>&quot;maxqueue&quot; function [max_queue_size]</h3>
<p>For a given function of job, the maximum queue size is adjusted to be max_queue_size jobs long. A negative value indicates unlimited queue size.</p>
<p>If the max_queue_size value is not supplied then it is unset (and the default maximum queue size will apply to this function).</p>
<p>This function will return OK upon success, and will return ERR incomplete_args upon an invalid number of arguments.</p> <h3>&quot;shutdown&quot; [&quot;graceful&quot;]</h3>
<p>Close the server. Or &quot;shutdown graceful&quot; to close the listening socket, then close the server when traffic has died away.</p> <h3>&quot;version&quot;</h3>
<p>Returns server version.</p>
