---
title: "gearmand(8)"
name: "gearmand"
section: "8"
letter: "g"
url: "/docs/linux/man/8-gearmand/"
description: "gearmand – Gearmand Documentation, http://gearman.info/"
---

<p>gearmand – Gearmand Documentation, http://gearman.info/</p> <h2>SYNOPSIS</h2>
<p>General options</p><dl> 
<dt><b>-b [ --backlog ] arg (=32)</b></dt> 
<dd>Number of backlog connections for listen.</dd>
</dl><dl> 
<dt><b>--check-args</b></dt> 
<dd>Check command line and configuration file arguments and then exit.</dd>
</dl><dl> 
<dt><b>-d [ --daemon ]</b></dt> 
<dd>Daemon, detach and run in the background.</dd>
</dl><dl> 
<dt><b>-f [ --file-descriptors ] arg</b></dt> 
<dd>Number of file descriptors to allow for the process (total connections will be slightly less). Default is max allowed for user.</dd>
</dl><dl> 
<dt><b>-h [ --help ]</b></dt> 
<dd>Print this help menu.</dd>
</dl><dl> 
<dt><b>-j [ --job-retries ] arg (=0)</b></dt> 
<dd>Number of attempts to run the job before the job server removes it. This is helpful to ensure a bad job does not crash all available workers. Default is no limit.</dd>
</dl><dl> 
<dt><b>-l [ --log-file ] arg</b></dt> 
<dd>Log file to write errors and information to. Turning this option on also forces the first verbose level to be enabled.</dd>
</dl><dl> 
<dt><b>-L [ --listen ] arg</b></dt> 
<dd>Address the server should listen on. Default is INADDR_ANY.</dd>
</dl><dl> 
<dt><b>-p [ --port ] arg (=4730)</b></dt> 
<dd>Port the server should listen on.</dd>
</dl><dl> 
<dt><b>-P [ --pid-file ] arg</b></dt> 
<dd>File to write process ID out to.</dd>
</dl><dl> 
<dt><b>-r [ --protocol ] arg</b></dt> 
<dd>Load protocol module.</dd>
</dl><dl> 
<dt><b>-R [ --round-robin ]</b></dt> 
<dd>Assign work in round-robin order per worker connection. The default is to assign work in the order of functions added by the worker.</dd>
</dl><dl> 
<dt><b>-q [ --queue-type ] arg</b></dt> 
<dd>Persistent queue type to use.</dd>
</dl><dl> 
<dt><b>-t [ --threads ] arg (=4)</b></dt> 
<dd>Number of I/O threads to use. Default=4.</dd>
</dl><dl> 
<dt><b>-u [ --user ] arg</b></dt> 
<dd>Switch to given user after startup.</dd>
</dl><dl> 
<dt><b>-v [ --verbose ] arg (=v)</b></dt> 
<dd>Set verbosity level. Defaults to ERROR. Accepts FATAL, ALERT, CRITICAL, ERROR, WARNING, NOTICE, INFO, and DEBUG.</dd>
</dl><dl> 
<dt><b>-V [ --version ]</b></dt> 
<dd>Display the version of gearmand and exit.</dd>
</dl><dl> 
<dt><b>-w [ --worker-wakeup ] arg (=0)</b></dt> 
<dd>Number of workers to wakeup for each job received. The default is to wakeup all available workers.</dd>
</dl><dl> 
<dt><b>--keepalive</b></dt> 
<dd>Enable keepalive on sockets.</dd>
</dl><dl> 
<dt><b>--keepalive-idle arg (=-1)</b></dt> 
<dd>If keepalive is enabled, set the value for TCP_KEEPIDLE for systems that support it. A value of -1 means that either the system does not support it or an error occurred when trying to retrieve the default value.</dd>
</dl><dl> 
<dt><b>--keepalive-interval arg (=-1)</b></dt> 
<dd>If keepalive is enabled, set the value for TCP_KEEPINTVL for systems that support it. A value of -1 means that either the system does not support it or an error occurred when trying to retrieve the default value.</dd>
</dl><dl> 
<dt><b>--keepalive-count arg (=-1)</b></dt> 
<dd>If keepalive is enabled, set the value for TCP_KEEPCNT for systems that support it. A value of -1 means that either the system does not support it or an error occurred when trying to retrieve the default value.</dd>
</dl><p>HTTP:</p><dl> 
<dt><b>--http-port arg (=8080)</b></dt> 
<dd>Port to listen on.</dd>
</dl><p>sqlite</p><dl> 
<dt><b>--libsqlite3-db arg</b></dt> 
<dd>Database file to use.</dd>
</dl><dl> 
<dt><b>--libsqlite3-table arg (=gearman_queue)</b></dt> 
<dd>Table to use.</dd>
</dl><pre><code>Memcached(libmemcached)</code></pre><dl> 
<dt><b>--libmemcached-servers arg</b></dt> 
<dd>List of Memcached servers to use.</dd>
</dl><pre><code>Drizzle/MySQL(libdrizzle)</code></pre><dl> 
<dt><b>--libdrizzle-host arg</b></dt> 
<dd>Host of server.</dd>
</dl><dl> 
<dt><b>--libdrizzle-port arg</b></dt> 
<dd>Port of server. (by default Drizzle)</dd>
</dl><dl> 
<dt><b>--libdrizzle-uds arg</b></dt> 
<dd>Unix domain socket for server.</dd>
</dl><dl> 
<dt><b>--libdrizzle-user arg</b></dt> 
<dd>User name for authentication.</dd>
</dl><dl> 
<dt><b>--libdrizzle-password arg</b></dt> 
<dd>Password for authentication.</dd>
</dl><dl> 
<dt><b>--libdrizzle-db arg</b></dt> 
<dd>Schema/Database to use.</dd>
</dl><dl> 
<dt><b>--libdrizzle-table arg</b></dt> 
<dd>Table to use.</dd>
</dl><dl> 
<dt><b>--libdrizzle-mysql arg</b></dt> 
<dd>Use MySQL protocol.</dd>
</dl><p>Postgres</p><dl> 
<dt><b>--libpq-conninfo arg</b></dt> 
<dd>PostgreSQL connection information string.</dd>
</dl><dl> 
<dt><b>--libpq-table arg (=queue)</b></dt> 
<dd>Table to use.</dd>
</dl><p>tokyocabinet</p><dl> 
<dt><b>--libtokyocabinet-file arg</b></dt> 
<dd>File name of the database. [see: man tcadb, tcadbopen() for name guidelines]</dd>
</dl><dl> 
<dt><b>--libtokyocabinet-optimize</b></dt> 
<dd>Optimize database on open. [default=true]</dd>
</dl><h2>DESCRIPTION</h2>
<p>Gearman provides a generic application framework to farm out work to other machines or processes that are better suited to do the work. It allows you to do work in parallel, to load balance processing, and to call functions between languages. It can be used in a variety of applications, from high-availability web sites to the transport of database replication events. In other words, it is the nervous system for how distributed processing communicates. A few strong points about Gearman:</p> <ul> <li>Open Source - It's free! (in both meanings of the word) Gearman has an active open source community that is easy to get involved with if you need help or want to contribute.</li> <li>Multi-language - There are interfaces for a number of languages, and this list is growing. You also have the option to write heterogeneous applications with clients submitting work in one language and workers performing that work in another.</li> <li>Flexible - You are not tied to any specific design pattern. You can quickly put together distributed applications using any model you choose, one of those options being Map/Reduce.</li> <li>Fast - Gearman has a simple protocol and interface with a new optimized server in C to minimize your application overhead.</li> <li>Embeddable - Since Gearman is fast and lightweight, it is great for applications of all sizes. It is also easy to introduce into existing applications with minimal overhead.</li> <li>No single point of failure - Gearman can not only help scale systems, but can do it in a fault tolerant way.</li>
</ul><h3>Thread Model</h3>
<p>The -t option to gearmand allows you to specify multiple I/O threads, this is enabled by default. There are currently three types of threads in the job server:</p>
<p>Listening and management thread - only one I/O thread - can have many Processing thread - only one</p>
<p>When no -t option is given or -t 0 is given, all of three thread types happen within a single thread. When -t 1 is given, there is a thread for listening/management and a thread for I/O and processing. When -t 2 is given, there is a thread for each type of thread above. For all -t option values above 2, more I/O threads are created.</p>
<p>The listening and management thread is mainly responsible for accepting new connections and assigning those connections to an I/O thread (if there are many). It also coordinates startup and shutdown within the server. This thread will have an instance of libevent for managing socket events and signals on an internal pipe. This pipe is used to wakeup the thread or to coordinate shutdown.</p>
<p>The I/O thread is responsible for doing the read and write system calls on the sockets and initial packet parsing. Once the packet has been parsed it it put into an asynchronous queue for the processing thread (each thread has it's own queue so there is very little contention). Each I/O thread has it's own instance of libevent for managing socket events and signals on an internal pipe like the listening thread.</p>
<p>The processing thread should have no system calls within it (except for the occasional brk() for more memory), and manages the various lists and hash tables used for tracking unique keys, job handles, functions, and job queues. All packets that need to be sent back to connections are put into an asynchronous queue for the I/O thread. The I/O thread will pick these up and send them back over the connected socket. All packets flow through the processing thread since it contains the information needed to process the packets. This is due to the complex nature of the various lists and hash tables. If multiple threads were modifying them the locking overhead would most likely cause worse performance than having it in a single thread (and would also complicate the code). In the future more work may be pushed to the I/O threads, and the processing thread can retain minimal functionality to manage those tables and lists. So far this has not been a significant bottleneck, a 16 core Intel machine is able to process upwards of 50k jobs per second.</p>
<p>For thread safety to work when UUID are generated, you must be running the uuidd daemon.</p> <h3>Persistent Queues</h3>
<p>Inside the Gearman job server, all job queues are stored in memory. This means if a server restarts or crashes with pending jobs, they will be lost and are never run by a worker. Persistent queues were added to allow background jobs to be stored in an external durable queue so they may live between server restarts and crashes. The persistent queue is only enabled for background jobs because foreground jobs have an attached client. If a job server goes away, the client can detect this and restart the foreground job somewhere else (or report an error back to the original caller). Background jobs on the other hand have no attached client and are simply expected to be run when submitted.</p>
<p>The persistent queue works by calling a module callback function right before putting a new job in the internal queue for pending jobs to be run. This allows the module to store the job about to be run in some persistent way so that it can later be replayed during a restart. Once it is stored through the module, the job is put onto the active runnable queue, waking up available workers if needed. Once the job has been successfully completed by a worker, another module callback function is called to notify the module the job is done and can be removed. If a job server crashes or is restarted between these two calls for a job, the jobs are reloaded during the next job server start. When the job server starts up, it will call a replay callback function in the module to provide a list of all jobs that were not complete. This is used to populate the internal memory queue of jobs to be run. Once this replay is complete, the job server finishes its initialization and the jobs are now runnable once workers connect (the queue should be in the same state as when it crashed). These jobs are removed from the persistent queue when completed as normal. NOTE: Deleting jobs from the persistent queue storage will not remove them from the in-memory queue while the server is running.</p>
<p>The queues are implemented using a modular interface so it is easy to add new data stores for the persistent queue.</p>
<p>A persistent queue module is enabled by passing the -q or –queue-type option to gearmand. Run gearmand –help to see which queue modules are supported on your system. If you are missing options for one you would like to use, you will need to install any dependencies and then recompile the gearmand package.</p> <h3>Extended Protocols</h3>
<p>The protocol plugin interface allows you to take over the packet send and receive functions, allowing you to pack the buffers as required by the protocol. The core read and write functions can (and should) be used by the protocol plugin.</p> <h3>HTTP</h3>
<p>This protocol plugin allows you to map HTTP requests to Gearman jobs. It only provides client job submission currently, but it may be extended to support other request types in the future. The plugin can handle both GET and POST data, the latter being used to send a workload to the job server. The URL being requested is translated into the function being called.</p>
<p>For example, the request:</p> 
<pre>POST /reverse HTTP/1.1
Content-Length: 12
Hello world!
</pre>
<p>Is translated into a job submission request for the function “reverse” and workload “Hello world!”. This will respond with:</p> 
<pre>HTTP/1.0 200 OK
X-Gearman-Job-Handle: H:lap:4
Content-Length: 12
Server: Gearman/0.8
!dlrow olleH
</pre>
<p>The following headers can be passed to change the behavior of the job:</p> 
<pre>* X-Gearman-Unique: &lt;unique key&gt;
* X-Gearman-Background: true
* X-Gearman-Priority: &lt;high|low&gt;
</pre>
<p>For example, to run a low priority background job, the following request can be sent:</p> 
<pre>POST /reverse HTTP/1.1
Content-Length: 12
X-Gearman-Background: true
X-Gearman-Priority: low
Hello world!
</pre>
<p>The response for this request will not have any data associated with it since it was a background job:</p> 
<pre>HTTP/1.0 200 OK
X-Gearman-Job-Handle: H:lap:6
Content-Length: 0
Server: Gearman/0.8
</pre>
<p>The HTTP protocol should be considered experimental.</p> <h2>HOME</h2>
<p>To find out more information please check: &lt;http://gearman.info/&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gearman/">gearman</a>(1)</b> <b><a href="/docs/linux/man/1-gearadmin/">gearadmin</a>(1)</b> <b>libgearmand(3)</b></p> <h2>Author</h2>
<p>Data Differential http://www.datadifferential.com/</p> <h2>Copyright</h2>
<p>2011-2014, Data Differential, http://www.datadifferential.com/</p>
