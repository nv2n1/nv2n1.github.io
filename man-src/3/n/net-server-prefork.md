---
title: "Net::Server::PreFork(3)"
name: "net-server-prefork"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-server-prefork/"
description: "Net::Server::PreFork – Net::Server personality"
---

<p>Net::Server::PreFork – Net::Server personality</p> <h2>SYNOPSIS</h2>
<pre><code>    use base qw(Net::Server::PreFork);
    sub process_request {
        #...code...
    }
    __PACKAGE__-&gt;run();</code></pre><h2>DESCRIPTION</h2>
<p>Please read the pod on Net::Server and Net::Server::PreForkSimple first. This module is a personality, or extension, or sub class, of the Net::Server::PreForkSimple class which is a sub class of Net::Server. See Net::Server::PreForkSimple.</p>
<p>This personality binds to one or more ports and then forks &quot;min_servers&quot; child process. The server will make sure that at any given time there are &quot;min_spare_servers&quot; available to receive a client request, up to &quot;max_servers&quot;. Each of these children will process up to &quot;max_requests&quot; client connections. This type is good for a heavily hit site, and should scale well for most applications. (Multi port accept is accomplished using flock to serialize the children).</p>
<p>At this time, it does not appear that this module will pass tests on Win32 systems. Any ideas or patches for making the tests pass would be welcome.</p> <h2>SAMPLE CODE</h2>
<p>Please see the sample listed in Net::Server.</p> <h2>COMMAND LINE ARGUMENTS</h2>
<p>In addition to the command line arguments of the Net::Server base class and the Net::Server::PreForkSimple parent class, Net::Server::PreFork contains several other configurable parameters. You really should also see Net::Server::PreForkSimple.</p>

<pre>    Key                 Value                   Default
    min_servers         \d+                     5
    min_spare_servers   \d+                     2
    max_spare_servers   \d+                     10
    max_servers         \d+                     50
    max_requests        \d+                     1000
    serialize           (flock|semaphore
                         |pipe|none)            undef
    # serialize defaults to flock on multi_port or on Solaris
    lock_file           &quot;filename&quot;              File::Temp-&gt;new
    check_for_dead      \d+                     30
    check_for_waiting   \d+                     10
    max_dequeue         \d+                     undef
    check_for_dequeue   \d+                     undef
    child_communication 1                       undef
</pre>
<dl> 
<dt>min_servers</dt> 
<dd>The minimum number of servers to keep running.</dd> 
<dt>min_spare_servers</dt> 
<dd>The minimum number of servers to have waiting for requests. Minimum and maximum numbers should not be set to close to each other or the server will fork and kill children too often.</dd> 
<dt>max_spare_servers</dt> 
<dd>The maximum number of servers to have waiting for requests. See <i>min_spare_servers</i>.</dd> 
<dt>max_servers</dt> 
<dd>The maximum number of child servers to start. This does not apply to dequeue processes.</dd> 
<dt>check_for_waiting</dt> 
<dd>Seconds to wait before checking to see if we can kill off some waiting servers.</dd> 
<dt>check_for_spawn</dt> 
<dd>Seconds between checking to see if we need to spawn more children</dd> 
<dt>min_child_ttl</dt> 
<dd>Minimum number of seconds between starting children and killing a child process</dd> 
<dt>child_communication</dt> 
<dd>Enable child communication to parent via unix sockets. If set to true, will let children write to the socket contained in $self-&gt;{'server'}-&gt;{'parent_sock'}. The parent will be notified through child_is_talking_hook where the first argument is the socket to the child. The child's socket is stored in $self-&gt;{'server'}-&gt;{'children'}-&gt;{$child_pid}-&gt;{'sock'}.</dd> 
<dt>serialize</dt> 
<dd>See the documentation under Net::Server::PreForkSimple.</dd>
</dl> <h2>CONFIGURATION FILE</h2>
<p>&quot;Net::Server::PreFork&quot; allows for the use of a configuration file to read in server parameters. The format of this conf file is simple key value pairs. Comments and white space are ignored.</p>

<pre>    #-------------- file test.conf --------------
    ### server information
    min_servers   20
    max_servers   80
    min_spare_servers 10
    min_spare_servers 15
    max_requests  1000
    ### user and group to become
    user        somebody
    group       everybody
    ### logging ?
    log_file    /var/log/server.log
    log_level   3
    pid_file    /tmp/server.pid
    ### access control
    allow       .+\.(net|com)
    allow       domain\.com
    deny        a.+
    ### background the process?
    background  1
    ### ports to bind
    host        127.0.0.1
    port        localhost:20204
    port        20205
    ### reverse lookups ?
    # reverse_lookups on
    ### enable child communication ?
    # child_communication
    #-------------- file test.conf --------------
</pre> <h2>PROCESS FLOW</h2>
<p>Process flow follows Net::Server until the loop phase. At this point &quot;min_servers&quot; are forked and wait for connections. When a child accepts a connection, finishes processing a client, or exits, it relays that information to the parent, which keeps track and makes sure there are enough children to fulfill &quot;min_servers&quot;, &quot;min_spare_servers&quot;, &quot;max_spare_servers&quot;, and &quot;max_servers&quot;.</p> <h2>HOOKS</h2>
<p>The PreFork server has the following hooks in addition to the hooks provided by PreForkSimple. See Net::Server::PreForkSimple.</p>
<dl> 
<dt>&quot;$self-&gt;run_n_children_hook()&quot;</dt> 
<dd>This hook occurs at the top of run_n_children which is called each time the server goes to start more child processes. This gives the parent to do a little of its own accounting (as desired). Idea for this hook came from James FitzGibbon.</dd> 
<dt>&quot;$self-&gt;parent_read_hook()&quot;</dt> 
<dd>This hook occurs any time that the parent reads information from the child. The line from the child is sent as an argument.</dd> 
<dt>&quot;$self-&gt;child_is_talking_hook()&quot;</dt> 
<dd>This hook occurs if child_communication is true and the child has written to $self-&gt;{'server'}-&gt;{'parent_sock'}. The first argument will be the open socket to the child.</dd> 
<dt>&quot;$self-&gt;idle_loop_hook()&quot;</dt> 
<dd>This hook is called in every pass through the main process wait loop, every &quot;check_for_waiting&quot; seconds. The first argument is a reference to an array of file descriptors that can be read at the moment.</dd> 
<dt>&quot;$self-&gt;cleanup_dead_child_hook( $child )&quot;</dt> 
<dd>This hook is called when a dead child is detected. A child is considered dead when the pid does no longer exist. This hook could be used to cleanup possible temporary files or locks left over by a dead child.</dd>
</dl> <h2>HOT DEPLOY</h2>
<p>Since version 2.000, the PreFork server has accepted the TTIN and TTOU signals. When a TTIN is received, the min and max_servers are increased by 1. If a TTOU signal is received the min max_servers are decreased by 1. This allows for adjusting the number of handling processes without having to restart the server.</p> <h2>BUGS</h2>
<p>Tests don't seem to work on Win32. Any ideas or patches would be welcome.</p> <h2>TO DO</h2>
<p>See Net::Server</p> <h2>AUTHOR</h2>
<p>Paul T. Seamons paul@seamons.com</p> <h2>THANKS</h2>
<p>See Net::Server</p> <h2>SEE ALSO</h2>
<p>Please see also Net::Server::Fork, Net::Server::INET, Net::Server::PreForkSimple, Net::Server::MultiType, Net::Server::Single Net::Server::SIG Net::Server::Daemonize Net::Server::Proto</p>
