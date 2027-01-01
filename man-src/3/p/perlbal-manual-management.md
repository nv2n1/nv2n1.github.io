---
title: "Perlbal::Manual::Management(3)"
name: "perlbal-manual-management"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perlbal-manual-management/"
description: "Perlbal::Manual::Management – Managing Perlbal on-the-fly"
---

<p>Perlbal::Manual::Management – Managing Perlbal on-the-fly</p> <h3>VERSION</h3>
<p>Perlbal 1.78.</p> <h3>DESCRIPTION</h3>
<p>How to configure a Perlbal &quot;management&quot; service for on-the-fly configuration and debugging.</p> <h3>READ ME FIRST</h3>
<p>Please read Perlbal::Manual::Configuration first for a better explanation on how to configure Perlbal. This document will make much more sense after reading that.</p> <h3>Setting up a management service</h3>
<p>You can create a management service in the following way:</p>

<pre>    CREATE SERVICE mgmt
        SET role   = management
        SET listen = 127.0.0.1:16000
    ENABLE mgmt
</pre>
<p><i>Consulting information with a browser</i></p>
<p>If you access the management service (in this case, 127.0.0.1 on port 16000) with a browser you'll reach a page with information on the services that are enabled. You're also able to click those services and reach further information on each of them.</p>
<p><i>Managing Perlbal via telnet</i></p>
<p>If you telnet to the management service you get a connection that allows you manage your Perlbal's instance.</p>

<pre>    $ telnet 127.0.0.1 16000
    Trying 127.0.0.1...
    Connected to 127.0.0.1.
    Escape character is '^]'.
</pre>
<p>You now have access to several commands (which are case insensitive):</p>
<p>Admin Commands</p>
<dl> 
<dt>create pool &lt;name&gt;</dt> 
 
<dt>create service &lt;name&gt;</dt> 
<dd>Creates a pool or a service.  <pre>    create pool my_new_pool
    create service my_new_service
    </pre> </dd> 
<dt>disable &lt;service&gt;</dt> 
<dd>Disables a service (stops listening).  <pre>    disable my_service
    </pre> <p>Note that you can not disable &quot;management&quot; services.</p> </dd> 
<dt>enable &lt;service&gt;</dt> 
<dd>Enables a service (starts listening).  <pre>    enable my_service
    </pre> </dd> 
<dt>header &lt;service&gt; insert &lt;header&gt;:&lt;value&gt;</dt> 
 
<dt>header &lt;service&gt; remove &lt;header&gt;</dt> 
<dd>Inserts or removes headers from the request before they're passed on to the backend. <p>When adding headers you must state the value:</p>  <pre>    header my_service insert x-myamazingheader:myamazingvalue
    </pre> <p>When removing headers you don't need the state any value, the header will be removed regardless of the value it holds:</p>  <pre>    header my_service remove Connection
    </pre> <p>Note: the usage of &quot;x-&quot; in the beginning of your header is not required, but the convention is that non-standard headers be prefixed with &quot;x-&quot;.</p> </dd> 
<dt>load &lt;plugin&gt;</dt> 
<dd>Loads a Perlbal plugin.  <pre>    load AccessControl
    </pre> </dd> 
<dt>plugins</dt> 
<dd>Lists plugins</dd> 
<dt>pool &lt;name&gt; add &lt;ip[:port]&gt;</dt> 
 
<dt>pool &lt;name&gt; remove &lt;ip[:port]&gt;</dt> 
<dd>Allows you to add or remove nodes from a service.  <pre>    pool add my_service 127.0.0.1:1337
    pool remove my_service 127.0.0.1:1337
    </pre> <p>Note that adding a node that already exists or removing a non-existing node do not result in an error message.</p> <p>Also note that the port number defaults to :80 if omitted.</p> </dd> 
<dt>reproxy_state</dt> 
<dd>Dumps the state of reproxy status.  <pre>    reproxy_state
    SERVER max_reproxy_connections = 0
    </pre> </dd> 
<dt>server &lt;param&gt; = &lt;value&gt;</dt> 
<dd>Sets a server parameter, where param is one of:</dd>
</dl> <ul> <li>max_reproxy_connections = &lt;value&gt; <p>Maximum number of concurrent connections to the backends.</p> </li> <li>max_reproxy_connections(&quot;ip&quot;) = &lt;value&gt; <p>Maximum number of concurrent connections to one specific backend.</p> </li> <li>max_connections = &lt;value&gt; <p>Sets the value of &quot;RLIMIT_NOFILE&quot; (maximum number of open files for this process).</p> <p>Requires BSD::Resource. Also, Perlbal must be run under a superuser.</p> </li> <li>nice_level = &lt;value&gt; <p>Sets the &quot;nice&quot; level for the process.</p> </li> <li>aio_mode = &lt;value&gt; <p>One of &quot;none&quot;, &quot;linux&quot; for Linux::AIO, or &quot;ioaio&quot; for IO::AIO.</p> <p>This controls how disk IO is done asynchronously. Highly recommended to use Linux::AIO or IO::AIO for webserving or reproxying files. For purely reverse proxy or only reproxying URLs, none is fine.</p> </li> <li>aio_threads = &lt;value&gt; <p>Number of child threads doing disk IO. Use between 2 and 50.</p> </li> <li>track_obj = &lt;value&gt; <p>Developer option to track objects.</p> </li> <li>pidfile = &lt;value&gt; <p>Filename to write pidfile to (no pidfile if not specified).</p> </li> <li>crash_backtrace = &lt;value&gt; <p>1 or 0 indicating whether to perform a backtrace while the server is crashing.</p> </li>
</ul> 
<dl> 
<dt>set [&lt;pool_name&gt;] &lt;param&gt; = &lt;value&gt;</dt> 
<dd>Sets a property on a pool. If the pool was just created, specifying the pool name is optional. <p>Setting the file to autoload nodes from (Perlbal will periodically check the file for updates):</p>  <pre>    SET my_pool nodefile = /path/to/file
    </pre> <p>Unsetting the file to autoload nodes from (note that this does not remove current members):</p>  <pre>    SET my_pool nodefile = none
    </pre> <p>&quot;undef&quot;, &quot;null&quot;, &quot;&quot; and '' are interpreted just like &quot;none&quot;.</p> <p>Note that manually modifying the pool (via POOL ADD or POOL REMOVE) will disable the periodic checking of the nodefile.</p> <p>Setting the load balancing method:</p>  <pre>    SET pool balance_method = 'random'
    </pre> <p>Yes, we do realize that &quot;random&quot; is the only method currently available, but hey.</p> </dd> 
<dt>set [&lt;service_name&gt;] &lt;param&gt; = &lt;value&gt;</dt> 
<dd>Sets a property on a service. If the service was just created, specifying the service name is optional. <p>See Perlbal::Manual::LoadBalancer, Perlbal::Manual::ReverseProxy and Perlbal::Manual::WebServer for the list of available parameters.</p> </dd> 
<dt>show service [&lt;service_name&gt;]</dt> 
 
<dt>show pool [&lt;pool_name&gt;]</dt> 
<dd>List all services:  <pre>    show service
    </pre> <p>Show details of a service:</p>  <pre>    show service my_service
    </pre> <p>Lists all pools, nodes and services using them:</p>  <pre>    show pool
    </pre> <p>Show the members of a pool:</p>  <pre>    show pool my_pool
    </pre> </dd> 
<dt>shutdown [graceful]</dt> 
<dd>Shuts down the server (you'll also lose your telnet session). <p>Can be used instantly, killing all active connections:</p>  <pre>    shutdown
    </pre> <p>Using the parameter &quot;graceful&quot; listening sockets are closed and perlbal stays alive until clients bleed off.</p>  <pre>    shutdown graceful
    </pre> </dd> 
<dt>unload &lt;plugin&gt;</dt> 
<dd>Unloads a plugin.  <pre>    unload AccessControl
    </pre> </dd> 
<dt>use &lt;service&gt;</dt> 
 
<dt>use &lt;pool&gt;</dt> 
<dd>Sets the implied service or pool for future operations. <p>For instance, after:</p>  <pre>    use my_pool
    </pre> <p>You can just type:</p>  <pre>    pool add 127.0.0.1:6000
    </pre> <p>Note that creating a service or pool also sets it as the implied service.</p> </dd> 
<dt>xs</dt> 
 
<dt>xs [enable &lt;module&gt;]</dt> 
 
<dt>xs [disable &lt;module&gt;]</dt> 
<dd>Show status of XS modules loaded:  <pre>    xs
    </pre> <p>Turn on an already-loaded XS module:</p>  <pre>    xs enable module_name
    </pre> <p>Turn off an already-loaded XS module:</p>  <pre>    xs disable module_name
    </pre> </dd>
</dl>
<p>Diagnostic Commands</p>
<dl> 
<dt>aio</dt> 
<dd>Shows Perlbal::AIO stats.</dd> 
<dt>backends</dt> 
<dd>Lists the open connections to the backends.  <pre>    backends
    127.0.0.1:3080 1
    127.0.0.1:3081 2
    </pre> <p>In the above example, there are 3 open connections (they may be being used or they may simply be open according to the value of &quot;connect_ahead&quot;).</p> </dd> 
<dt>dumpconfig</dt> 
<dd>Shows the current configuration for each service. <p>If a service uses a plugin that supports &quot;dumpconfig&quot;, that plugin's configuration is also dumped (see &quot;dumpconfig&quot; under Perlbal::Manual::Plugins for more information).</p> </dd> 
<dt>fd</dt> 
<dd>Shows the maximum number of file descriptors and how many are currently in use.  <pre>    fd
    max 1024
    cur 8
    </pre> </dd> 
<dt>gladiator</dt> 
<dd>Requires Devel::Gladiator. <p>Iterate's Perl's internal memory structures and can be used to enumerate all the currently live SVs.</p> <p>This can be used to hunt leaks and to profile memory usage.</p> </dd> 
<dt>help</dt> 
<dd>Displays the list of available commands.</dd> 
<dt>leaks</dt> 
 
<dt>leaks &lt;code&gt;</dt> 
<dd>Iterates over active objects. <p>If an argument is specified, it is treated as code with $_ being the reference to the object.</p> <p>Shows objects that might have been leaked.</p> </dd> 
<dt>mime</dt> 
<dd>Lists known mime types.  <pre>    mime
    css text/css
    doc application/msword
    ...
    </pre> </dd> 
<dt>node &lt;ip[:port]&gt;</dt> 
<dd>Dumps information on a specific node.  <pre>    node 127.0.0.1:8181
    127.0.0.1:8181 attempts 10
    127.0.0.1:8181 lastattempt 1290461126
    </pre> <p>Calling &quot;node&quot; with a parameter is the same as calling &quot;nodes&quot;.</p> </dd> 
<dt>nodes</dt> 
<dd>Dumps information on all nodes.  <pre>    nodes
    127.0.0.1:8181 attempts 10
    127.0.0.1:8181 lastattempt 1290461126
    127.0.0.1:8081 connects 19
    127.0.0.1:8081 lastconnect 1290461127
    127.0.0.1:8081 attempts 19
    127.0.0.1:8081 responsecodes 200 11
    127.0.0.1:8081 lastattempt 1290461127
    </pre> </dd> 
<dt>noverify</dt> 
<dd>Shows the amount of time left for each node marked as noverify. <p>If the &quot;verify_backend&quot; parameter is set to a true value, perlbal tries to send an &quot;OPTIONS&quot; command to a node before sending it the actual client request. If the node doesn't support the &quot;OPTIONS&quot; command, the node is added to an internal hash so that an &quot;OPTIONS&quot; command is not issued for new requests during the next 60 seconds.</p>  <pre>    noverify
    127.0.0.1:8081 42
    </pre> <p>In the above example, node 127.0.0.1:8081 is on that list and still has 42 seconds until an &quot;OPTIONS&quot; command is tried again.</p> <p>If the time is a negative value it means that the &quot;OPTIONS&quot; command will be issued before the next request.</p> </dd> 
<dt>obj</dt> 
<dd>Shows objects count in scope. <p>The environment variable &quot;DEBUG_OBJ&quot; must be set to a true value (see &quot;Environment Variables&quot; under Perlbal::Manual::Configuration for more information).</p> </dd> 
<dt>pending</dt> 
<dd>Shows pending backend connections by service, node, and age.</dd> 
<dt>proc</dt> 
<dd>Shows CPU usage, current time, pid, and total requests processed.</dd> 
<dt>prof on</dt> 
 
<dt>prof off</dt> 
 
<dt>prof data</dt> 
<dd>Enables/disables profiling or dumps profile data.</dd> 
<dt>queues</dt> 
<dd>Shows status of all queues (normal, high priority and low priority) for all enabled services.  <pre>    queues
    service_mywebsite-normal.age 1
    service_mywebsite-normal.count 8
    service_mywebsite-highpri.age 0
    service_mywebsite-highpri.count 0
    service_mywebsite-lowpri.age 0
    service_mywebsite-lowpri.count 0
    </pre> </dd> 
<dt>reload &lt;plugin_name&gt;</dt> 
<dd>Reloads a plugin that supports reloading.</dd> 
<dt>socks [all]</dt> 
 
<dt>socks summary</dt> 
<dd>Lists all sockets or shows a summary of the sockets (by default lists all sockets).  <pre>    socks
       fd    age
        3   748s Perlbal::ClientManage(R): open to 85.245.86.253:52248
        4  1003s Perlbal::TCPListener(R): open: listening on 82.102.30.112:80 for service 'ws'
        6  1003s Perlbal::TCPListener(R): open: listening on 0.0.0.0:60000 for service 'mgmt'
    socks summary
        1 Perlbal::ClientManage
        2 Perlbal::TCPListener
    Aggregate write buffer: 0.0k
                Open files: 0
    </pre> </dd> 
<dt>state changes</dt> 
<dd>Lists recent state changes of requests. <p>For instance, while a request is being processed this command may issue something like:</p>  <pre>    state changes
    Perlbal::ClientProxy=HASH(0x12d7ec28): reading_headers, wait_backend, backend_req_sent, wait_res
    Perlbal::BackendHTTP=HASH(0x12d75f30): connecting, bored, sending_req, wait_res
    wait_res 2
    </pre> <p>And as soon as the request is processed:</p>  <pre>    state changes
    Perlbal::BackendHTTP=HASH(0x12d75f30): connecting, bored, sending_req, wait_res, xfer_res, closed
    closed 1
    </pre> <p>Note: This functionality depends on the environment variable &quot;PERLBAL_TRACK_STATES&quot; being set to a true value.</p> </dd> 
<dt>states</dt> 
 
<dt>states &lt;service&gt;</dt> 
<dd>Shows how many sockets of which type and in which state currently exist for all services.  <pre>    states
    Perlbal::ClientProxy draining_res 1
    </pre> <p>If a service is specified, shows the information for that service only.</p>  <pre>    states ws
    Perlbal::BackendHTTP wait_res 1
    Perlbal::ClientProxy wait_res 1
    </pre> </dd> 
<dt>track</dt> 
<dd>Dumps objects tracked, sorted by age.  <pre>    track
    15s Perlbal::HTTPHeaders=HASH(0x1a043a50): Perlbal::HTTPHeaders::clone, Perlbal::BackendHTTP::assign_client, Perlbal::Service::register_boredom, Perlbal::BackendHTTP::event_write, Danga::Socket::EpollEventLoop, (eval), Perlbal::run
    15s Perlbal::HTTPHeaders=HASH(0x19594fe0): Perlbal::HTTPHeaders::new, Perlbal::Socket::read_headers, Perlbal::Socket::read_response_headers, Perlbal::BackendHTTP::event_read_waiting_options, Perlbal::BackendHTTP::event_read, Danga::Socket::EpollEventLoop, (eval), Perlbal::run
    15s Perlbal::HTTPHeaders=HASH(0x1a043d80): Perlbal::HTTPHeaders::new, Perlbal::Socket::read_headers, Perlbal::Socket::read_response_headers, Perlbal::BackendHTTP::event_read, Danga::Socket::EpollEventLoop, (eval), Perlbal::run
    15s Perlbal::BackendHTTP=HASH(0x1a044608): Perlbal::BackendHTTP::new, Perlbal::Service::spawn_backends, Perlbal::Service::note_bad_backend_connect, Perlbal::BackendHTTP::event_err, Danga::Socket::EpollEventLoop, (eval), Perlbal::run
    15s Perlbal::BackendHTTP=HASH(0x1a042588): Perlbal::BackendHTTP::new, Perlbal::Service::spawn_backends, Perlbal::Service::note_bad_backend_connect, Perlbal::BackendHTTP::verify_failure, Perlbal::BackendHTTP::event_read_waiting_options, Perlbal::BackendHTTP::event_read, Danga::Socket::EpollEventLoop, (eval), Perlbal::run
    15s Perlbal::BackendHTTP=HASH(0x1a044488): Perlbal::BackendHTTP::new, Perlbal::Service::spawn_backends, Perlbal::Service::request_backend_connection, Perlbal::ClientProxy::request_backend, Perlbal::ClientProxy::handle_request, Perlbal::ClientProxy::event_read, Danga::Socket::EpollEventLoop, (eval), Perlbal::run
    </pre> <p>For this to work you must have the environment variable &quot;DEBUG_OBJ&quot; set to a true value and the server option &quot;track_obj&quot; on:</p>  <pre>    server track_obj = 1
    OK
    </pre> </dd> 
<dt>uptime</dt> 
 
<dt>version</dt> 
<dd>Shows the time the server was started, the current uptime and Perlbal's version.</dd> 
<dt>varsize</dt> 
<dd>Debug management command to track size of internal data structures.  <pre>    varsize
    svc-ws-bored_backends [] 2
    svc-ws-pending_connects {} 2
      {127.0.0.1:3080}  =
      {127.0.0.1:3081}  = Perlbal::BackendHTTP=HASH(0x1cfd2490)
    </pre> </dd> 
<dt>verbose on</dt> 
 
<dt>verbose off</dt> 
<dd>Turns verbose mode on or off.  <pre>    verbose on
    load AccessControl
    OK
    verbose off
    load AccessControl
    verbose on
    OK
    load AccessControl
    OK
    </pre> <p>Yes, verbose mode only activates the printing of an OK message upon completion of some commands such as &quot;load&quot;. Errors are displayed regardless of verbose status.</p> </dd>
</dl> <h3>CAVEAT</h3>
<p>Note that this functionality doesn't implement any sort of authentication. If you can telnet to the address you specify, you can access the information and change things on the fly.</p>
<p>Some alternatives to authentication are commonly employed:</p>
<ul> <li>specifying the address as being 127.0.0.1 means that no one outside the machine can telnet to the management service;</li> <li>setting the management address as a private IP available only through a VPN, for instance, will allow you to manage these accesses on the VPN instead.</li>
</ul> <h3>SEE ALSO</h3>
<p>Perlbal::Manual::Configuration, Perlbal::Manual::Debugging.</p>
