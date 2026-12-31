---

title: "rrdcached(1)"
name: "rrdcached"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rrdcached/"
description: "rrdcached – Data caching daemon for rrdtool"
---

<p>rrdcached – Data caching daemon for rrdtool</p> <h2>SYNOPSIS</h2>
<pre><code>rrdcached [-a alloc_size] [-b base_dir [-B]] [-F] [-f timeout] [-G group]] [-g] [-j journal_dir] [-L] [-l address] [-m mode] [-O] [-o log_file] [-P permissions] [-p pid_file] [-R] [-s group] [-t write_threads] [-U user]] [-V log_level] [-w timeout] [-z delay]</code></pre><h2>DESCRIPTION</h2>
<p><b>rrdcached</b> is a daemon that receives updates to existing RRD files, accumulates them and, if enough have been received or a defined time has passed, writes the updates to the RRD file. A <i>flush</i> command may be used to force writing of values to disk, so that graphing facilities and similar can work with up-to-date data.</p>
<p>The daemon was written with big setups in mind. Those setups usually run into IO related problems sooner or later for reasons that are beyond the scope of this document. Check the wiki at the RRDtool homepage for details. Also check &quot;SECURITY CONSIDERATIONS&quot; below before using this daemon! A detailed description of how the daemon operates can be found in the &quot;HOW IT WORKS&quot; section below.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-l</b> <i>address</i></dt> 
<dd>Tells the daemon to bind to <i>address</i> and accept incoming TCP connections on that socket. If <i>address</i> begins with &quot;unix:&quot;, everything following that prefix is interpreted as the path to a UNIX domain socket. Otherwise the address or node name are resolved using getaddrinfo(). <p>For network sockets, a port may be specified by using the form &quot;<b>[</b><i>address</i><b>]:</b><i>port</i>&quot;. If the address is an IPv4 address or a fully qualified domain name (i. e. the address contains at least one dot (&quot;.&quot;)), the square brackets can be omitted, resulting in the (simpler) &quot;<i>address</i><b>:</b><i>port</i>&quot; pattern. The default port is <b>42217</b>. If you specify a network socket, it is mandatory to read the &quot;SECURITY CONSIDERATIONS&quot; section.</p> <p>The following formats are accepted. Please note that the address of the UNIX domain socket <b>must</b> start with a slash in the second case!</p>  <pre>   unix:&lt;/path/to/unix.sock&gt;
   /&lt;path/to/unix.sock&gt;
   &lt;hostname-or-ip&gt;
   [&lt;hostname-or-ip&gt;]:&lt;port&gt;
   &lt;hostname-or-ipv4&gt;:&lt;port&gt;
    </pre> <p>Given a port without a host (e.g. &quot;-l :42217&quot;) the daemon will listen on that port on all network interfaces. Use &quot;-L&quot; to avoid the need to explicitly provide the port if the default port is desired.</p> <p>If no <b>-l</b> option is not specified the default address, &quot;unix:/tmp/rrdcached.sock&quot;, will be used. Multiple <b>-l</b> options may be provided.</p> </dd> 
<dt><b>-L</b></dt> 
<dd>Tells the daemon to bind to the default TCP port on all available interfaces. It is equivalent to &quot;-l ''&quot; without the confusion of the empty string parameter.</dd> 
<dt><b>-s</b> <i>group_name</i>|<i>gid</i></dt> 
<dd>Set the group permissions of a UNIX domain socket. The option accepts either a numeric group id or group name. That group will then have both read and write permissions (the socket will have file permissions 0760) for the socket and, therefore, is able to send commands to the daemon. This may be useful in cases where you cannot easily run all RRD processes with the same user privileges (e.g. graph generating CGI scripts that typically run in the permission context of the web server). <p>This option affects the <i>following</i> UNIX socket addresses (the following <b>-l</b> options) or the default socket (if no <b>-l</b> options have been specified), i.e., you may specify different settings for different sockets.</p> <p>The default is not to change ownership or permissions of the socket and, thus, use the system default.</p> </dd> 
<dt><b>-m</b> <i>mode</i></dt> 
<dd>Set the file permissions of a UNIX domain socket. The option accepts an octal number representing the bit pattern for the mode (see <b><a href="/docs/linux/man/1-chmod/">chmod</a></b>(1) for details). <p>Please note that not all systems honor this setting. On Linux, read/write permissions are required to connect to a UNIX socket. However, many BSD-derived systems ignore permissions for UNIX sockets. See <b><a href="/docs/linux/man/7-unix/">unix</a></b>(7) for details.</p> <p>This option affects the <i>following</i> UNIX socket addresses (the following <b>-l</b> options) or the default socket (if no <b>-l</b> options have been specified), i.e., you may specify different settings for different sockets.</p> <p>The default is not to change ownership or permissions of the socket and, thus, use the system default.</p> </dd> 
<dt><b>-P</b> <i>command</i>[,<i>command</i>[,...]]</dt> 
<dd>Specifies the commands accepted via both a network and a UNIX socket. This allows administrators of <i>RRDCacheD</i> to control the actions accepted from various sources. <p>The arguments given to the <b>-P</b> option is a comma separated list of commands. For example, to allow one the &quot;FLUSH&quot; and &quot;PENDING&quot; commands one could specify:</p>  <pre>  rrdcached -P FLUSH,PENDING $MORE_ARGUMENTS
    </pre> <p>The <b>-P</b> option affects the <i>following</i> socket addresses (the following <b>-l</b> options) or the default socket (if no <b>-l</b> options have been specified). In the following example, only the IPv4 network socket (address 10.0.0.1) will be restricted to the &quot;FLUSH&quot; and &quot;PENDING&quot; commands:</p>  <pre>  rrdcached -l unix:/some/path -P FLUSH,PENDING -l 10.0.0.1
    </pre> <p>A complete list of available commands can be found in the section &quot;Valid Commands&quot; below. There are two minor special exceptions:</p> </dd>
</dl> <ul> <li>The &quot;HELP&quot; and &quot;QUIT&quot; commands are always allowed.</li> <li>If the &quot;BATCH&quot; command is accepted, the <b>.</b> command will automatically be accepted, too.</li>
</ul> <p>Please also read &quot;SECURITY CONSIDERATIONS&quot; below.</p> <dl> 
<dt><b>-V</b> <i>log_level</i></dt> 
<dd>rrdcached under load can severely flood the logs. This command line option specifies the maximum log_level to be used, meaning that a message with verbosity <i>higher</i> than log_level is muted (LOG_EMERG being the lowest and LOG_DEBUG highest). <p>Accepted values for &quot;log_level&quot; (lowest to highest verbosity): LOG_EMERG, LOG_ALERT, LOG_CRIT, LOG_ERR, LOG_WARNING, LOG_NOTICE, LOG_INFO, LOG_DEBUG</p> <p>Default log level when this flag is <i>NOT</i> present: <b>LOG_ERR</b></p> <p>See also: <i>syslog.h</i></p> </dd> 
<dt><b>-o</b> <i>log_file</i></dt> 
<dd>Log to the given file instead of syslog.</dd> 
<dt><b>-w</b> <i>timeout</i></dt> 
<dd>Data is written to disk every <i>timeout</i> seconds. An optional suffix may be used (e.g. &quot;5m&quot; instead of 300 seconds). If this option is not specified the default interval of 300 seconds will be used.</dd> 
<dt><b>-z</b> <i>delay</i></dt> 
<dd>If specified, rrdcached will delay writing of each RRD for a random number of seconds in the range [0,<i>delay</i>). This will avoid too many writes being queued simultaneously. This value should be no greater than the value specified in <b>-w</b>. An optional suffix may be used (e.g. &quot;3m&quot; instead of 180 seconds). By default, there is no delay.</dd> 
<dt><b>-f</b> <i>timeout</i></dt> 
<dd>Every <i>timeout</i> seconds the entire cache is searched for old values which are written to disk. This only concerns files to which updates have stopped, so setting this to a high value, such as 3600 seconds, is acceptable in most cases. An optional suffix may be used (e.g. &quot;1h&quot; instead of 3600 seconds). This timeout defaults to 3600 seconds.</dd> 
<dt><b>-p</b> <i>file</i></dt> 
<dd>Sets the name and location of the PID-file. If not specified, the default, &quot;<i>$localstatedir</i>/run/rrdcached.pid&quot; will be used.</dd> 
<dt><b>-t</b> <i>write_threads</i></dt> 
<dd>Specifies the number of threads used for writing RRD files. The default is 4. Increasing this number will allow rrdcached to have more simultaneous I/O requests into the kernel. This may allow the kernel to re-order disk writes, resulting in better disk throughput.</dd> 
<dt><b>-j</b> <i>dir</i></dt> 
<dd>Write updates to a journal in <i>dir</i>. In the event of a program or system crash, this will allow the daemon to write any updates that were pending at the time of the crash. <p>On startup, the daemon will check for journal files in this directory. If found, all updates therein will be read into memory before the daemon starts accepting new connections.</p> <p>The journal will be rotated with the same frequency as the flush timer given by <b>-f</b>.</p> <p>When journaling is enabled, the daemon will use a fast shutdown procedure. Rather than flushing all files to disk, it will make sure the journal is properly written and exit immediately. Although the RRD data files are not fully up-to-date, no information is lost; all pending updates will be replayed from the journal next time the daemon starts up.</p> <p>To disable fast shutdown, use the <b>-F</b> option.</p> </dd> 
<dt><b>-F</b></dt> 
<dd>ALWAYS flush all updates to the RRD data files when the daemon is shut down, regardless of journal setting.</dd> 
<dt><b>-g</b></dt> 
<dd>Run in the foreground. The daemon will not <b>fork()</b>.</dd> 
<dt><b>-b</b> <i>dir</i></dt> 
<dd>The daemon will change into a specific directory at startup. All files passed to the daemon, that are specified by a <b>relative</b> path, will be interpreted to be relative to this directory. If not given the default, &quot;/tmp&quot;, will be used.  <pre>  +------------------------+------------------------+
  ! Command line           ! File updated           !
  +------------------------+------------------------+
  ! foo.rrd                ! /tmp/foo.rrd           !
  ! foo/bar.rrd            ! /tmp/foo/bar.rrd       !
  ! /var/lib/rrd/foo.rrd   ! /var/lib/rrd/foo.rrd   !
  +------------------------+------------------------+
  Paths given on the command  line and paths actually
  updated by the daemon,  assuming the base directory
  &quot;/tmp&quot;.
    </pre> <p><b>WARNING:</b> The paths up to and including the base directory <b>MUST NOT BE</b> symbolic links. In other words, if the base directory is specified as:</p>  <pre>    -b /base/dir/somewhere
    </pre> <p>... then <b>NONE</b> of the following should be symbolic links:</p>  <pre>    /base
    /base/dir
    /base/dir/somewhere
    </pre> </dd> 
<dt><b>-B</b></dt> 
<dd>Only permit writes into the base directory specified in <b>-b</b> (and any sub-directories). This does <b>NOT</b> detect symbolic links. Paths containing &quot;../&quot; will also be blocked.</dd> 
<dt><b>-R</b></dt> 
<dd>Permit recursive subdirectory creation in the base directory specified in <b>-b</b> (and any sub-directories). Can only be used when <b>-B</b> is also set.</dd> 
<dt><b>-a</b> <i>alloc_size</i></dt> 
<dd>Allocate value pointers in chunks of <i>alloc_size</i>. This may improve CPU utilization on machines with slow realloc() implementations, in exchange for slightly higher memory utilization. The default is 1. Do not set this more than the <b>-w</b> value divided by your average RRD step size.</dd> 
<dt><b>-O</b></dt> 
<dd>Prevent the CREATE command from overwriting existing files, even when it is instructed to do so. This is for added security.</dd> 
<dt><b>-G</b> -<i>group</i></dt> 
<dd>When running as daemon and invoked from a privileged account, reset group privileges to those of <i>group</i>. The group may be specified as a name or as a group ID. The daemon will exit with a diagnostic if it cannot successfully transition to the specified group.</dd> 
<dt><b>-U</b> -<i>user</i></dt> 
<dd>When running as daemon and invoked from a privileged account, reset user privileges to those of <i>user</i>. The user may be specified as a name or as a user ID. The daemon will exit with a diagnostic if it cannot successfully transition to the specified user.</dd>
</dl> <h2>AFFECTED RRDTOOL COMMANDS</h2>
<p>The following commands may be made aware of the <b>rrdcached</b> using the command line argument <b>--daemon</b> or the environment variable <b>RRDCACHED_ADDRESS</b>:</p>
<ul> <li>dump</li> <li>fetch</li> <li>flush</li> <li>graph</li> <li>graphv</li> <li>info</li> <li>first</li> <li>last</li> <li>lastupdate</li> <li>update</li> <li>xport</li> <li>create</li> <li>list</li>
</ul>
<p>The <b>update</b> command can send values to the daemon instead of writing them to the disk itself. All other commands can send a <b>FLUSH</b> command (see below) to the daemon before accessing the files, so they work with up-to-date data even if the cache timeout is large.</p> <h2>ERROR REPORTING</h2>
<p>The daemon reports errors in one of two ways: During startup, error messages are printed to &quot;STDERR&quot;. One of the steps when starting up is to fork to the background and closing &quot;STDERR&quot; - after this writing directly to the user is no longer possible. Once this has happened, the daemon will send log messages to the system logging daemon using <b><a href="/docs/linux/man/3-syslog/">syslog</a></b>(3). The facility used is &quot;LOG_DAEMON&quot;.</p> <h2>HOW IT WORKS</h2>
<p>When receiving an update, <b>rrdcached</b> does not write to disk but looks for an entry for that file in its internal tree. If not found, an entry is created including the current time (called &quot;First&quot; in the diagram below). This time is <b>not</b> the time specified on the command line but the time the operating system considers to be &quot;now&quot;. The value and time of the value (called &quot;Time&quot; in the diagram below) are appended to the tree node.</p>
<p>When appending a value to a tree node, it is checked whether it's time to write the values to disk. Values are written to disk if &quot;now() - First &gt;= timeout&quot;, where &quot;timeout&quot; is the timeout specified using the <b>-w</b> option, see &quot;OPTIONS&quot;. If the values are &quot;old enough&quot; they will be enqueued in the &quot;update queue&quot;, i. e. they will be appended to the linked list shown below. Because the tree nodes and the elements of the linked list are the same data structures in memory, any update to a file that has already been enqueued will be written with the next write to the RRD file, too.</p>
<p>A separate &quot;update thread&quot; constantly dequeues the first element in the update queue and writes all its values to the appropriate file. So as long as the update queue is not empty files are written at the highest possible rate.</p>
<p>Since the timeout of files is checked only when new values are added to the file, &quot;dead&quot; files, i. e. files that are not updated anymore, would never be written to disk. Therefore, every now and then, controlled by the <b>-f</b> option, the entire tree is walked and all &quot;old&quot; values are enqueued. Since this only affects &quot;dead&quot; files and walking the tree is relatively expensive, you should set the &quot;flush interval&quot; to a reasonably high value. The default is 3600 seconds (one hour).</p>
<p>The downside of caching values is that they won't show up in graphs generated from the RRD files. To get around this, the daemon provides the &quot;flush command&quot; to flush specific files. This means that the file is inserted at the <b>head</b> of the update queue or moved there if it is already enqueued. The flush command will return only after the file's pending updates have been written to disk.</p>

<pre> +------+   +------+                               +------+
 ! head !   ! root !                               ! tail !
 +---+--+   +---+--+                               +---+--+
     !         /\                                      !
     !        /  \                                     !
     !       /\  /\                                    !
     !      /\/\ \ `----------------- ... --------,    !
     V     /      `-------,                       !    V
 +---+----+---+    +------+-----+             +---+----+---+
 ! File:  foo !    ! File:  bar !             ! File:  qux !
 ! First: 101 !    ! First: 119 !             ! First: 180 !
 ! Next:&amp;bar -+---&gt;! Next:&amp;... -+---&gt; ... ---&gt;! Next:NULL  !
 | Prev:NULL  !&lt;---+-Prev:&amp;foo  !&lt;--- ... ----+-Prev: &amp;... !
 +============+    +============+             +============+
 ! Time:  100 !    ! Time:  120 !             ! Time:  180 !
 ! Value:  10 !    ! Value: 0.1 !             ! Value: 2,2 !
 +------------+    +------------+             +------------+
 ! Time:  110 !    ! Time:  130 !             ! Time:  190 !
 ! Value:  26 !    ! Value: 0.1 !             ! Value: 7,3 !
 +------------+    +------------+             +------------+
 :            :    :            :             :            :
 +------------+    +------------+             +------------+
 ! Time:  230 !    ! Time:  250 !             ! Time:  310 !
 ! Value:  42 !    ! Value: 0.2 !             ! Value: 1,2 !
 +------------+    +------------+             +------------+
</pre>
<p>The above diagram demonstrates:</p>
<ul> <li>Files/values are stored in a (balanced) tree.</li> <li>Tree nodes and entries in the update queue are the same data structure.</li> <li>The local time (&quot;First&quot;) and the time specified in updates (&quot;Time&quot;) may differ.</li> <li>Timed out values are inserted at the &quot;tail&quot;.</li> <li>Explicitly flushed values are inserted at the &quot;head&quot;.</li> <li>ASCII art rocks.</li>
</ul> <h2>SECURITY CONSIDERATIONS</h2> <h3>Authentication</h3>
<p>If your rrdtool installation was built without libwrap there is no form of authentication for clients connecting to the rrdcache daemon!</p>
<p>If your rrdtool installation was built with libwrap then you can use hosts_access to restrict client access to the rrdcache daemon (rrdcached). For more information on how to use hosts_access to restrict access to the rrdcache daemon you should read the <b><a href="/docs/linux/man/5-hosts_access/">hosts_access</a></b>(5) man pages.</p>
<p>It is still highly recommended to install a packet filter or similar mechanism to prevent unauthorized connections. Unless you have a dedicated VLAN or VPN for this, using network sockets is probably a bad idea!</p> <h3>Authorization</h3>
<p>There is minimal per-socket authorization.</p>
<p>Authorization is currently done on a per-socket basis. That means each socket has a list of commands it will accept and it will accept. It will accept only those commands explicitly listed but it will (currently) accept these commands from anyone reaching the socket.</p>
<p>If the networking sockets are to be used, it is necessary to restrict the accepted commands to those needed by external clients. If, for example, external clients want to draw graphs of the cached data, they should only be allowed to use the &quot;FLUSH&quot; command.</p>
<p>Authorization does not work when rrdcached is socket-activated by systemd.</p> <h3>Encryption</h3>
<p>There is no encryption.</p>
<p>Again, this may be added in the future, but for the time being it is your job to keep your private data private. Install a VPN or an encrypted tunnel if you statistics are confidential!</p> <h3>Sanity checking</h3>
<p>There is no sanity checking.</p>
<p>The daemon will blindly write to any file it gets told, so you really should create a separate user just for this daemon. Also it does not do any sanity checks, so if it gets told to write values for a time far in the future, your files will be messed up good!</p> <h3>Conclusion</h3>
<ul> <li>Security is the job of the administrator.</li> <li>We recommend to allow write access via UNIX domain sockets only.</li> <li>You have been warned.</li>
</ul> <h2>PROTOCOL</h2>
<p>The daemon communicates with clients using a line based ASCII protocol which is easy to read and easy to type. This makes it easy for scripts to implement the protocol and possible for users to use telnet to connect to the daemon and test stuff &quot;by hand&quot;.</p>
<p>The protocol is line based, this means that each record consists of one or more lines. A line is terminated by the line feed character 0x0A, commonly written as &quot;\n&quot;. In the examples below, this character will be written as &quot;&lt;LF&gt;&quot; (&quot;line feed&quot;).</p>
<p>After the connection has been established, the client is expected to send a &quot;command&quot;. A command consists of the command keyword, possibly some arguments, and a terminating newline character. For a list of commands, see &quot;Valid Commands&quot; below.</p>
<p>Example:</p>

<pre>  FLUSH /tmp/foo.rrd&lt;LF&gt;
</pre>
<p>The daemon answers with a line consisting of a status code and a short status message, separated by one or more space characters. A negative status code signals an error, a positive status code or zero signal success. If the status code is greater than zero, it indicates the number of lines that follow the status line.</p>
<p>Examples:</p>

<pre> 0 Success&lt;LF&gt;
 2 Two lines follow&lt;LF&gt;
 This is the first line&lt;LF&gt;
 And this is the second line&lt;LF&gt;
</pre> <h3>Valid Commands</h3>
<p>The following commands are understood by the daemon:</p>
<dl> 
<dt><b>FLUSH</b> <i>filename</i></dt> 
<dd>Causes the daemon to put <i>filename</i> to the <b>head</b> of the update queue (possibly moving it there if the node is already enqueued). The answer will be sent <b>after</b> the node has been dequeued.</dd> 
<dt><b>FLUSHALL</b></dt> 
<dd>Causes the daemon to start flushing ALL pending values to disk. This returns immediately, even though the writes may take a long time.</dd> 
<dt><b>PENDING</b> <i>filename</i></dt> 
<dd>Shows any &quot;pending&quot; updates for a file, in order. The updates shown have not yet been written to the underlying RRD file.</dd> 
<dt><b>FETCH</b> <i>filename</i> <i>CF</i> [<i>start</i> [<i>end</i>] [<i>ds</i> ...]]</dt> 
<dd>Calls &quot;rrd_fetch&quot; with the specified arguments and returns the result in text form. If necessary, the file is flushed to disk first. The client side function &quot;rrdc_fetch&quot; (declared in &quot;rrd_client.h&quot;) parses the output and behaves just like &quot;rrd_fetch_r&quot; for easy integration of remote queries. ds defines the columns to dump - if none are given then all are returned</dd> 
<dt><b>FETCHBIN</b> <i>filename</i> <i>CF</i> [<i>start</i> [<i>end</i>] [<i>ds</i> ...]]</dt> 
<dd>Calls &quot;rrd_fetch&quot; with the specified arguments and returns the result in text/binary form to avoid unnecessary un/marshalling overhead. If necessary, the file is flushed to disk first. The client side function &quot;rrdc_fetch&quot; (declared in &quot;rrd_client.h&quot;) parses the output and behaves just like &quot;rrd_fetch_r&quot; for easy integration of remote queries. ds defines the columns to dump - if none are given then all are returned</dd> 
<dt><b>FORGET</b> <i>filename</i></dt> 
<dd>Removes <i>filename</i> from the cache. Any pending updates <b>WILL BE LOST</b>.</dd> 
<dt><b>QUEUE</b></dt> 
<dd>Shows the files that are on the output queue. Returns zero or more lines in the following format, where &lt;num_vals&gt; is the number of values to be written for the &lt;file&gt;:  <pre>    &lt;num_vals&gt; &lt;file&gt;
    </pre> </dd> 
<dt><b>HELP</b> [<i>command</i>]</dt> 
<dd>Returns a short usage message. If no command is given, or <i>command</i> is <b>HELP</b>, a list of commands supported by the daemon is returned. Otherwise a short description, possibly containing a pointer to a manual page, is returned. Obviously, this is meant for interactive usage and the format in which the commands and usage summaries are returned is not well defined.</dd> 
<dt><b>STATS</b></dt> 
<dd>Returns a list of metrics which can be used to measure the daemons performance and check its status. For a description of the values returned, see &quot;Performance Values&quot; below. <p>The format in which the values are returned is similar to many other line based protocols: Each value is printed on a separate line, each consisting of the name of the value, a colon, one or more spaces and the actual value.</p> <p>Example:</p>  <pre> 9 Statistics follow
 QueueLength: 0
 UpdatesReceived: 30
 FlushesReceived: 2
 UpdatesWritten: 13
 DataSetsWritten: 390
 TreeNodesNumber: 13
 TreeDepth: 4
 JournalBytes: 190
 JournalRotate: 0
    </pre> </dd> 
<dt><b>PING</b></dt> 
<dd>PING-PONG, this is very useful when using connection pool between user client and RRDCACHED. <p>Example:</p>  <pre> 0 PONG
    </pre> </dd> 
<dt><b>UPDATE</b> <i>filename</i> <i>values</i> [<i>values</i> ...]</dt> 
<dd>Adds more data to a filename. This is <b>the</b> operation the daemon was designed for, so describing the mechanism again is unnecessary. Read &quot;HOW IT WORKS&quot; above for a detailed explanation. <p>Note that rrdcached only accepts absolute timestamps in the update values. Updates strings like &quot;N:1:2:3&quot; are automatically converted to absolute time by the RRD client library before sending to rrdcached.</p> </dd> 
<dt><b>WROTE</b> <i>filename</i></dt> 
<dd>This command is written to the journal after a file is successfully written out to disk. It is used during journal replay to determine which updates have already been applied. It is <i>only</i> valid in the journal; it is not accepted from the other command channels.</dd> 
<dt><b>FIRST</b> <i>filename</i> [<i>rranum</i>]</dt> 
<dd>Return the timestamp for the first CDP in the specified RRA. Default is to use RRA zero if none is specified.</dd> 
<dt><b>LAST</b> <i>filename</i></dt> 
<dd>Return the timestamp for the last update to the specified RRD. Note that the cache is <i>not</i> flushed before checking, as the client is expected to request this separately if it is required.</dd> 
<dt><b>INFO</b> <i>filename</i></dt> 
<dd>Return the configuration information for the specified RRD. Note that the cache is <i>not</i> flushed before checking, as the client is expected to request this separately if it is required. <p>The information is returned, one item per line, with the format:</p>  <pre> I&lt;keyname&gt; I&lt;type&gt; I&lt;value&gt;
    </pre> </dd> 
<dt><b>CREATE</b> <i>filename</i> [-s <i>stepsize</i>] [-b <i>begintime</i>] [-r <i>sourcefile</i> ...] [-t <i>templatefile</i>] [-O] <i>DSdefinitions</i> ... <i>RRAdefinitions</i> ...</dt> 
<dd>This will create the RRD file according to the supplied parameters, provided the parameters are valid, and (if the -O option is given or if the rrdcached was started with the -O flag) the specified <i>filename</i> does not already exist.</dd> 
<dt><b>BATCH</b></dt> 
<dd>This command initiates the bulk load of multiple commands. This is designed for installations with extremely high update rates, since it permits more than one command to be issued per <b>read()</b> and <b>write()</b>. <p>All commands are executed just as they would be if given individually, except for output to the user. Messages indicating success are suppressed, and error messages are delayed until the client is finished.</p> <p>Command processing is finished when the client sends a dot (&quot;.&quot;) on its own line. After the client has finished, the server responds with an error count and the list of error messages (if any). Each error messages indicates the number of the command to which it corresponds, and the error message itself. The first user command after <b>BATCH</b> is command number one.</p>  <pre>    client:  BATCH
    server:  0 Go ahead.  End with dot '.' on its own line.
    client:  UPDATE x.rrd 1223661439:1:2:3            &lt;--- command #1
    client:  UPDATE y.rrd 1223661440:3:4:5            &lt;--- command #2
    client:  and so on...
    client:  .
    server:  2 Errors
    server:  1 message for command 1
    server:  12 message for command 12
    </pre> </dd> 
<dt><b>LIST</b> [RECURSIVE] I/&lt;path&gt;</dt> 
<dd>This command allows to list directories and rrd databases as seen by the daemon. The root &quot;directory&quot; is the base_dir (see '-b dir'). When invoked with 'LIST RECURSIVE /&lt;path&gt;' it will behave similarly to 'ls -R' but limited to rrd files (listing all the rrd bases in the subtree of &lt;path&gt;, skipping empty directories).</dd> 
<dt><b>SUSPEND</b> <i>filename</i></dt> 
<dd>Suspend writing to an RRD file. While a file is suspended, all metrics for it are cached in memory until <b>RESUME</b> is called for that file or <b>RESUMEALL</b> is called.</dd> 
<dt><b>RESUME</b> <i>filename</i></dt> 
<dd>Resume writing to an RRD file previously suspended by <b>SUSPEND</b> or <b>SUSPENDALL</b>.</dd> 
<dt><b>SUSPENDALL</b></dt> 
<dd>Suspend writing to all RRD files. While a file is suspended, all metrics for it are cached in memory until <b>RESUME</b> is called for that file or <b>RESUMEALL</b> is called.</dd> 
<dt><b>RESUMEALL</b></dt> 
<dd>Resume writing to all RRD files previously suspended by <b>SUSPEND</b> or <b>SUSPENDALL</b>.</dd> 
<dt><b>QUIT</b></dt> 
<dd>Disconnect from rrdcached.</dd>
</dl> <h3>Performance Values</h3>
<p>The following counters are returned by the <b>STATS</b> command:</p>
<dl> 
<dt><b>QueueLength</b> <i>(unsigned 64bit integer)</i></dt> 
<dd>Number of nodes currently enqueued in the update queue.</dd> 
<dt><b>UpdatesReceived</b> <i>(unsigned 64bit integer)</i></dt> 
<dd>Number of UPDATE commands received.</dd> 
<dt><b>FlushesReceived</b> <i>(unsigned 64bit integer)</i></dt> 
<dd>Number of FLUSH commands received.</dd> 
<dt><b>UpdatesWritten</b> <i>(unsigned 64bit integer)</i></dt> 
<dd>Total number of updates, i. e. calls to &quot;rrd_update_r&quot;, since the daemon was started.</dd> 
<dt><b>DataSetsWritten</b> <i>(unsigned 64bit integer)</i></dt> 
<dd>Total number of &quot;data sets&quot; written to disk since the daemon was started. A data set is one or more values passed to the <b>UPDATE</b> command. For example: &quot;1223661439:123:456&quot; is one data set with two values. The term &quot;data set&quot; is used to prevent confusion whether individual values or groups of values are counted.</dd> 
<dt><b>TreeNodesNumber</b> <i>(unsigned 64bit integer)</i></dt> 
<dd>Number of nodes in the cache.</dd> 
<dt><b>TreeDepth</b> <i>(unsigned 64bit integer)</i></dt> 
<dd>Depth of the tree used for fast key lookup.</dd> 
<dt><b>JournalBytes</b> <i>(unsigned 64bit integer)</i></dt> 
<dd>Total number of bytes written to the journal since startup.</dd> 
<dt><b>JournalRotate</b> <i>(unsigned 64bit integer)</i></dt> 
<dd>Number of times the journal has been rotated since startup.</dd>
</dl> <h2>SIGNALS</h2>
<dl> 
<dt>SIGINT and SIGTERM</dt> 
<dd>The daemon exits normally on receipt of either of these signals. Pending updates are handled in accordance with the <b>-j</b> and <b>-F</b> options.</dd> 
<dt>SIGUSR1</dt> 
<dd>The daemon exits AFTER flushing all updates out to disk. This may take a while.</dd> 
<dt>SIGUSR2</dt> 
<dd>The daemon exits immediately, without flushing updates out to disk. Pending updates will be replayed from the journal when the daemon starts up again. <b>WARNING: if journaling (-j) is NOT enabled, any pending</b> <b>updates WILL BE LOST</b>.</dd>
</dl> <h2>BUGS</h2>
<p>No known bugs at the moment.</p> <h2>SEE ALSO</h2>
<p>rrdtool, rrdgraph</p> <h2>AUTHOR</h2>
<p>Florian Forster &lt;octo at verplant.org&gt;</p>
<p>Both <b>rrdcached</b> and this manual page have been written by Florian.</p> <h2>CONTRIBUTORS</h2>
<p>kevin brintnall &lt;kbrint@rufus.net&gt; Steve Shipway &lt;steve@steveshipway.org&gt; Martin Sperl &lt;rrdtool@martin.sperl.org&gt;</p>
