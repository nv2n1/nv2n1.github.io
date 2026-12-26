---

title: "varnishd(1)"
name: "varnishd"
section: "1"
letter: "v"
url: "/docs/linux/man/1-varnishd/"
description: "varnishd – HTTP accelerator daemon"
---

<p>varnishd - HTTP accelerator daemon</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>varnishd</b></dt> 
<dd>[-a [name=][listen_address[,PROTO|,option=value,...]] [-b [host[:port]|path]] [-C] [-d] [-F] [-f config] [-h type[,options]] [-I clifile] [-i identity] [-j jail[,jailoptions]] [-l vsl] [-M address:port] [-n workdir] [-P file] [-p param=value] [-r param[,param...]] [-S secret-file] [-s [name=]kind[,options]] [-T address[:port]] [-t TTL] [-V] [-W waiter]</dd>
</dl><p>varnishd [-x parameter|vsl|cli|builtin|optstring]</p><p>varnishd [-?]</p><h2>DESCRIPTION</h2>
<p>The <i>varnishd</i> daemon accepts HTTP requests from clients, passes them on to a backend server and caches the returned documents to better satisfy future requests for the same document.</p> <h2>OPTIONS</h2> <h3>Basic options</h3> <dl> 
<dt><b>-a</b><i> &lt;[name=][listen_address[,PROTO|,option=value,...]]&gt;</i></dt> 
<dd>Generic syntax to accept client requests on a listen_address. See below for details. <p>Name is referenced in logs and available to vcl as <b>local.socket</b>. If name is not specified, <b>a</b> with a numerical sequence (&quot;a0&quot;, &quot;a1&quot;, etc.) is used.</p> <p>Any arguments after the listen_address separated by comma are taken as either an acceptor <b>option=value</b> pair if containing a <b>=</b>, or as a PROTO(col) selection otherwise.</p> <p>Valid options depend on the acceptor type, see below.</p> <p>PROTO can be &quot;HTTP&quot; (the default) or &quot;PROXY&quot;. Both version 1 and 2 of the proxy protocol can be used.</p> <p>Multiple -a arguments are allowed.</p> <p>If no -a argument is given, the default <i>-a :80</i> will listen on all IPv4 and IPv6 interfaces.</p> </dd> 
<dt><b>-a</b><i> &lt;[name=][ip_address][:port][,PROTO]&gt;</i></dt> 
<dd>The ip_address can be a host name (&quot;localhost&quot;), an IPv4 dotted-quad (&quot;127.0.0.1&quot;) or an IPv6 address enclosed in square brackets (&quot;[::1]&quot;) <p>The port can be a port number (80), a service name (http), or a port range (80-81). Port ranges are inclusive and cannot overlap. If port is not specified, port 80 (http) is used.</p> <p>At least one of ip_address or port is required.</p> </dd> 
<dt><b>-a</b><i> &lt;[name=][path][,PROTO][,user=name][,group=name][,mode=octal]&gt;</i></dt> 
<dd>(VCL4.1 and higher) <p>Accept connections on a Unix domain socket. Path must be absolute (&quot;/path/to/listen.sock&quot;) or &quot;@&quot; followed by the name of an abstract socket (&quot;@myvarnishd&quot;).</p> <p>The user, group and mode sub-arguments may be used to specify the permissions of the socket file -- use names for user and group, and a 3-digit octal value for mode. These sub-arguments do not apply to abstract sockets.</p> </dd> 
<dt><b>-b</b><i> &lt;[host[:port]|path]&gt;</i></dt> 
<dd>Use the specified host as backend server. If port is not specified, the default is 8080. <p>If the value of <b>-b</b> begins with <b>/</b>, it is interpreted as the absolute path of a Unix domain socket to which Varnish connects. In that case, the value of <b>-b</b> must satisfy the conditions required for the <b>.path</b> field of a backend declaration, see <i><a href="/docs/linux/man/7-vcl/">vcl</a>(7)</i>. Backends with Unix socket addresses may only be used with VCL versions &gt;= 4.1.</p> <p>-b can be used only once, and not together with f.</p> </dd> 
<dt><b>-f</b><i> config</i></dt> 
<dd>Use the specified VCL configuration file instead of the builtin default. See <i><a href="/docs/linux/man/7-vcl/">vcl</a>(7)</i> for details on VCL syntax. <p>If a single -f option is used, then the VCL instance loaded from the file is named &quot;boot&quot; and immediately becomes active. If more than one -f option is used, the VCL instances are named &quot;boot0&quot;, &quot;boot1&quot; and so forth, in the order corresponding to the -f arguments, and the last one is named &quot;boot&quot;, which becomes active.</p> <p>Either -b or one or more -f options must be specified, but not both, and they cannot both be left out, unless -d is used to start <i>varnishd</i> in debugging mode. If the empty string is specified as the sole -f option, then <i>varnishd</i> starts without starting the worker process, and the management process will accept CLI commands. You can also combine an empty -f option with an initialization script (-I option) and the child process will be started if there is an active VCL at the end of the initialization.</p> <p>When used with a relative file name, config is searched in the <b>vcl_path</b>. It is possible to set this path prior to using <b>-f</b> options with a <b>-p</b> option. During startup, <i>varnishd</i> doesn't complain about unsafe VCL paths: unlike the <i><a href="/docs/linux/man/7-varnish-cli/">varnish-cli</a>(7)</i> that could later be accessed remotely, starting <i>varnishd</i> requires local privileges.</p> </dd>
</dl><dl> 
<dt><b>-n</b><i> workdir</i></dt> 
<dd>Runtime directory for the shared memory, compiled VCLs etc. <p>In performance critical applications, this directory should be on a RAM backed filesystem.</p> <p>When running multiple varnishd instances, separate directories need to be used.</p> <p>The default is taken from the <b>VARNISH_DEFAULT_N</b> environment variable.</p> <p>Relative paths will be appended to <b>/var/lib/varnish</b>.</p> <p>If neither <b>VARNISH_DEFAULT_N</b> nor <b>-n</b> are present, the value is <b>/var/lib/varnish/varnishd</b>.</p> <p>Note: These defaults may be distribution specific.</p> </dd>
</dl><h3>Documentation options</h3>
<p>For these options, <i>varnishd</i> prints information to standard output and exits. When a -x option is used, it must be the only option (it outputs documentation in reStructuredText, aka RST).</p>
<p>-?</p> <p>Print the usage message.</p><dl> 
<dt><b>-x</b><i> parameter</i></dt> 
<dd>Print documentation of the runtime parameters (-p options), see List of Parameters.</dd> 
<dt><b>-x</b><i> vsl</i></dt> 
<dd>Print documentation of the tags used in the Varnish shared memory log, see <i><a href="/docs/linux/man/7-vsl/">vsl</a>(7)</i>.</dd> 
<dt><b>-x</b><i> cli</i></dt> 
<dd>Print documentation of the command line interface, see <i><a href="/docs/linux/man/7-varnish-cli/">varnish-cli</a>(7)</i>.</dd> 
<dt><b>-x</b><i> builtin</i></dt> 
<dd>Print the contents of the default VCL program <b>builtin.vcl</b>.</dd> 
<dt><b>-x</b><i> optstring</i></dt> 
<dd>Print the optstring parameter to <b><a href="/docs/linux/man/3-getopt/">getopt</a>(3)</b> to help writing wrapper scripts.</dd>
</dl><h3>Operations options</h3> <dl> 
<dt><b>-F</b></dt> 
<dd>Do not fork, run in the foreground. Only one of -F or -d can be specified, and -F cannot be used together with -C.</dd> 
<dt><b>-T</b><i> &lt;address[:port]&gt;</i></dt> 
<dd>Offer a management interface on the specified address and port. See <i><a href="/docs/linux/man/7-varnish-cli/">varnish-cli</a>(7)</i> for documentation of the management commands. To disable the management interface use <b>none</b>.</dd> 
<dt><b>-M</b><i> &lt;address:port&gt;</i></dt> 
<dd>Connect to this port and offer the command line interface. Think of it as a reverse shell. When running with -M and there is no backend defined the child process (the cache) will not start initially.</dd> 
<dt><b>-P</b><i> file</i></dt> 
<dd>Write the PID of the process to the specified file.</dd> 
<dt><b>-i</b><i> identity</i></dt> 
<dd>Specify the identity of the Varnish server. This can be accessed using <b>server.identity</b> from VCL. <p>The server identity is used for the <b>received-by</b> field of <b>Via</b> headers generated by Varnish. For this reason, it must be a valid token as defined by the HTTP grammar.</p> <p>If not specified the output of <b><a href="/docs/linux/man/3-gethostname/">gethostname</a>(3)</b> is used, in which case the syntax is assumed to be correct.</p> </dd> 
<dt><b>-I</b><i> clifile</i></dt> 
<dd>Execute the management commands in the file given as <b>clifile</b> before the worker process starts, see CLI Command File.</dd>
</dl><h3>Tuning options</h3> <dl> 
<dt><b>-t</b><i> TTL</i></dt> 
<dd>Specifies the default time to live (TTL) for cached objects. This is a shortcut for specifying the <i>default_ttl</i> run-time parameter.</dd> 
<dt><b>-p</b><i> &lt;param=value&gt;</i></dt> 
<dd>Set the parameter specified by param to the specified value, see List of Parameters for details. This option can be used multiple times to specify multiple parameters.</dd> 
<dt><b>-s</b><i> &lt;[name=]type[,options]&gt;</i></dt> 
<dd>Use the specified storage backend. See Storage Backend section. <p>This option can be used multiple times to specify multiple storage files. Name is referenced in logs, VCL, statistics, etc. If name is not specified, &quot;s0&quot;, &quot;s1&quot; and so forth is used.</p> </dd> 
<dt><b>-l</b><i> &lt;vsl&gt;</i></dt> 
<dd>Specifies size of the space for the VSL records, shorthand for <b>-p vsl_space=&lt;vsl&gt;</b>. Scaling suffixes like 'K' and 'M' can be used up to (G)igabytes. See vsl_space for more information.</dd>
</dl><h3>Security options</h3> <dl> 
<dt><b>-r</b><i> &lt;param[,param...]&gt;</i></dt> 
<dd>Make the listed parameters read only. This gives the system administrator a way to limit what the Varnish CLI can do. Consider making parameters such as <i>cc_command</i>, <i>vcc_allow_inline_c</i> and <i>vmod_path</i> read only as these can potentially be used to escalate privileges from the CLI.</dd> 
<dt><b>-S</b><i> secret-file</i></dt> 
<dd>Path to a file containing a secret used for authorizing access to the management port. To disable authentication use <b>none</b>. <p>If this argument is not provided, a secret drawn from the system PRNG will be written to a file called <b>_.secret</b> in the working directory (see opt_n) with default ownership and permissions of the user having started varnish.</p> <p>Thus, users wishing to delegate control over varnish will probably want to create a custom secret file with appropriate permissions (ie. readable by a unix group to delegate control to).</p> </dd> 
<dt><b>-j</b><i> &lt;jail[,jailoptions]&gt;</i></dt> 
<dd>Specify the jailing mechanism to use. See Jail section.</dd>
</dl><h3>Advanced, development and debugging options</h3> <dl> 
<dt><b>-d</b></dt> 
<dd>Enables debugging mode: The parent process runs in the foreground with a CLI connection on stdin/stdout, and the child process must be started explicitly with a CLI command. Terminating the parent process will also terminate the child. <p>Only one of -d or -F can be specified, and -d cannot be used together with -C.</p> </dd> 
<dt><b>-C</b></dt> 
<dd>Print VCL code compiled to C language and exit. Specify the VCL file to compile with the -f option. Either -f or -b must be used with -C, and -C cannot be used with -F or -d.</dd> 
<dt><b>-V</b></dt> 
<dd>Display the version number and exit. This must be the only option.</dd> 
<dt><b>-h</b><i> &lt;type[,options]&gt;</i></dt> 
<dd>Specifies the hash algorithm. See Hash Algorithm section for a list of supported algorithms.</dd> 
<dt><b>-W</b><i> waiter</i></dt> 
<dd>Specifies the waiter type to use.</dd>
</dl><h3>Hash Algorithm</h3>
<p>The following hash algorithms are available:</p> <dl> 
<dt><b>-h</b><i> critbit</i></dt> 
<dd>self-scaling tree structure. The default hash algorithm in Varnish Cache 2.1 and onwards. In comparison to a more traditional B tree the critbit tree is almost completely lockless. Do not change this unless you are certain what you're doing.</dd> 
<dt><b>-h</b><i> simple_list</i></dt> 
<dd>A simple doubly-linked list. Not recommended for production use.</dd> 
<dt><b>-h</b><i> &lt;classic[,buckets]&gt;</i></dt> 
<dd>A standard hash table. The hash key is the CRC32 of the object's URL modulo the size of the hash table. Each table entry points to a list of elements which share the same hash key. The buckets parameter specifies the number of entries in the hash table. The default is 16383.</dd>
</dl><h3>Storage Backend</h3>
<p>Multiple storage backends (where the cached and in-flight objects are held) can be defined, and VCL can pilot which store is used by setting the <i>beresp.storage</i> variable (see <i>man vcl-var</i> for more information).</p>
<p>The argument format to define storage backends is:</p> <dl> 
<dt><b>-s</b><i> &lt;[name]=kind[,options]&gt;</i></dt> 
<dd>If <i>name</i> is omitted, Varnish will name storages <b>s</b><i>N</i>, starting with <b>s0</b> and incrementing <i>N</i> for every new storage. <p>For <i>kind</i> and <i>options</i> see details below.</p> </dd>
</dl><p>Storages can be used in vcl as <b>storage.</b><i>name</i>, so, for example if <b>myStorage</b> was defined by <b>-s myStorage=malloc,5G</b>, it could be used in VCL like so:</p> 
<pre>set beresp.storage = storage.myStorage;
</pre>
<p>A special <i>name</i> is <b>Transient</b> which is the default storage for uncacheable objects as resulting from a pass, hit-for-miss or hit-for-pass.</p>
<p>If no <b>-s</b> options are given, the default is:</p> 
<pre>-s default,100m
</pre>
<p>If no <b>Transient</b> storage is defined, the default is an unbound <b>default</b> storage as if defined as:</p> 
<pre>-s Transient=default
</pre>
<p>The following storage types and options are available:</p> <dl> 
<dt><b>-s</b><i> &lt;default[,size]&gt;</i></dt> 
<dd>The default storage type resolves to <b>umem</b> where available and <b>malloc</b> otherwise.</dd> 
<dt><b>-s</b><i> &lt;malloc[,size]&gt;</i></dt> 
<dd>malloc is a memory based backend.</dd> 
<dt><b>-s</b><i> &lt;umem[,size]&gt;</i></dt> 
<dd>umem is a storage backend which is more efficient than malloc on platforms where it is available. <p>See the section on umem in chapter <i>Storage backends</i> of <i>The</i> <i>Varnish Users Guide</i> for details.</p> </dd> 
<dt><b>-s</b><i> &lt;file,path[,size[,granularity[,advice]]]&gt;</i></dt> 
<dd>The file backend stores data in a file on disk. The file will be accessed using mmap. Note that this storage provide no cache persistence. <p>The path is mandatory. If path points to a directory, a temporary file will be created in that directory and immediately unlinked. If path points to a non-existing file, the file will be created.</p> <p>If size is omitted, and path points to an existing file with a size greater than zero, the size of that file will be used. If not, an error is reported.</p> <p>Granularity sets the allocation block size. Defaults to the system page size or the filesystem block size, whichever is larger.</p> <p>Advice tells the kernel how <i>varnishd</i> expects to use this mapped region so that the kernel can choose the appropriate read-ahead and caching techniques. Possible values are <b>normal</b>, <b>random</b> and <b>sequential</b>, corresponding to MADV_NORMAL, MADV_RANDOM and MADV_SEQUENTIAL madvise() advice argument, respectively. Defaults to <b>random</b>.</p> </dd> 
<dt><b>-s</b><i> &lt;persistent,path,size&gt;</i></dt> 
<dd>Persistent storage. Varnish will store objects in a file in a manner that will secure the survival of <i>most</i> of the objects in the event of a planned or unplanned shutdown of Varnish. The persistent storage backend has multiple issues with it and will likely be removed from a future version of Varnish.</dd>
</dl><h3>Jail</h3>
<p>Varnish jails are a generalization over various platform specific methods to reduce the privileges of varnish processes. They may have specific options. Available jails are:</p> <dl> 
<dt><b>-j</b><i> &lt;solaris[,worker=`privspec`]&gt;</i></dt> 
<dd>Reduce <i>privileges(5)</i> for <i>varnishd</i> and sub-processes to the minimally required set. Only available on platforms which have the <i>setppriv(2)</i> call. <p>The optional <i>worker</i> argument can be used to pass a privilege-specification (see <i>ppriv(1)</i>) by which to extend the effective set of the varnish worker process. While extended privileges may be required by custom vmods, <i>not</i> using the <i>worker</i> option is always more secure.</p> <p>Example to grant basic privileges to the worker process:</p> </dd>
</dl> 
<pre>-j solaris,worker=basic
</pre>
<dl> 
<dt><b>-j</b><i> &lt;linux[,transparent_hugepage=`thp_setting`][,`unix</i><b>jail</b><i>option`...]&gt;</i></dt> 
<dd>Default on Linux platforms, it extends the UNIX jail with Linux-specific mechanisms:</dd>
</dl> <ul> <li>It warns when <i>workdir</i> is not on a <b>tmpfs</b>.</li> <li>It tries to keep the process dumpable after dropping privileges.</li> <li>It adds control over the transparent hugepage (THP) setting.</li>
</ul>
<p><i>thp_setting</i> can take these values:</p> <ul> <li><b>ignore</b>: Do nothing</li> <li><b>enable</b>: Enable THP (see Note below)</li> <li><b>disable</b>: Disable THP</li> <li><b>try-disable</b> (default): Try to disable, ignore failure (but emit a warning)</li>
</ul>
<p>Note: Technically, <b>enable</b> is &quot;disable the disable&quot;, so it does not necessarily enable THP. The setting names have been chosen to avoid a confusing double negation.</p>
<dl> 
<dt><b>-j</b><i> &lt;unix[,user=`user`][,ccgroup=`group`][,workuser=`user`]&gt;</i></dt> 
<dd>Default on all other platforms when <i>varnishd</i> is started with an effective uid of 0 (&quot;as root&quot;). <p>With the <b>unix</b> jail mechanism activated, varnish will switch to an alternative user for subprocesses and change the effective uid of the master process whenever possible.</p> <p>The optional <i>user</i> argument specifies which alternative user to use. It defaults to <b>varnish</b>.</p> <p>The optional <i>ccgroup</i> argument specifies a group to add to varnish subprocesses requiring access to a c-compiler. There is no default.</p> <p>The optional <i>workuser</i> argument specifies an alternative user to use for the worker process. It defaults to <b>vcache</b>.</p> <p>The users given for the <i>user</i> and <i>workuser</i> arguments need to have the same primary (&quot;login&quot;) group.</p> <p>To set up a system for the default users with a group name <b>varnish</b>, shell commands similar to these may be used:</p> </dd>
</dl> 
<pre>groupadd varnish
useradd -g varnish -d /nonexistent -s /bin/false \
  -c &quot;Varnish-Cache Daemon User&quot; varnish
useradd -g varnish -d /nonexistent -s /bin/false \
  -c &quot;Varnish-Cache Worker User&quot; vcache
</pre>
<dl> 
<dt><b>-j</b><i> none</i></dt> 
<dd>last resort jail choice: With jail mechanism <b>none</b>, varnish will run all processes with the privileges it was started with.</dd>
</dl><h3>Management Interface</h3>
<p>If the -T option was specified, <i>varnishd</i> will offer a command-line management interface on the specified address and port. The recommended way of connecting to the command-line management interface is through <i><a href="/docs/linux/man/1-varnishadm/">varnishadm</a>(1)</i>.</p>
<p>The commands available are documented in <i><a href="/docs/linux/man/7-varnish-cli/">varnish-cli</a>(7)</i>.</p> <h3>CLI Command File</h3>
<p>The -I option makes it possible to run arbitrary management commands when <i>varnishd</i> is launched, before the worker process is started. In particular, this is the way to load configurations, apply labels to them, and make a VCL instance active that uses those labels on startup:</p> 
<pre>vcl.load panic /etc/varnish_panic.vcl
vcl.load siteA0 /etc/varnish_siteA.vcl
vcl.load siteB0 /etc/varnish_siteB.vcl
vcl.load siteC0 /etc/varnish_siteC.vcl
vcl.label siteA siteA0
vcl.label siteB siteB0
vcl.label siteC siteC0
vcl.load main /etc/varnish_main.vcl
vcl.use main
</pre>
<p>Every line in the file, including the last line, must be terminated by a newline or carriage return or is otherwise considered truncated, which is a fatal error.</p>
<p>If a command in the file is prefixed with '-', failure will not abort the startup.</p>
<p>Note that it is necessary to include an explicit <i>vcl.use</i> command to select which VCL should be the active VCL when relying on CLI Command File to load the configurations at startup.</p> <h2>RUN TIME PARAMETERS</h2>
<p>Runtime parameters can either be set during startup with the <b>-p</b> command line option for <b><a href="/docs/linux/man/1-varnishd/">varnishd</a>(1)</b> or through the CLI using the <b>param.set</b> or <b>param.reset</b> commands. They can be locked during startup with the <b>-r</b> command line option.</p> <h3>Run Time Parameter Units</h3>
<p>There are different types of parameters that may accept a list of specific values, or optionally take a unit suffix.</p> <h3>bool</h3>
<p>A boolean parameter accepts the values <b>on</b> and <b>off</b>.</p>
<p>It will also recognize the following values:</p> <ul> <li><b>yes</b> and <b>no</b></li> <li><b>true</b> and <b>false</b></li> <li><b>enable</b> and <b>disable</b></li>
</ul><h3>bytes</h3>
<p>A bytes parameter requires one of the following units suffixes:</p> <ul> <li><b>b</b> (bytes)</li> <li><b>k</b> (kibibytes, 1024 bytes)</li> <li><b>m</b> (mebibytes, 1024 kibibytes)</li> <li><b>g</b> (gibibytes, 1024 mebibytes)</li> <li><b>t</b> (tebibytes, 1024 gibibytes)</li> <li><b>p</b> (pebibytes, 1024 tebibytes)</li>
</ul><p>Multiplicator units may be appended with an extra <b>b</b>. For example <b>32k</b> is equivalent to <b>32kb</b>. Bytes units are case-insensitive.</p> <h3>seconds</h3>
<p>A duration parameter may accept the following units suffixes:</p> <ul> <li><b>ms</b> (milliseconds)</li> <li><b>s</b> (seconds)</li> <li><b>m</b> (minutes)</li> <li><b>h</b> (hours)</li> <li><b>d</b> (days)</li> <li><b>w</b> (weeks)</li> <li><b>y</b> (years)</li>
</ul><p>If the parameter is a timeout or a deadline, a value of &quot;never&quot; (when allowed) disables the effect of the parameter.</p> <h3>Run Time Parameter Flags</h3>
<p>Runtime parameters are marked with shorthand flags to avoid repeating the same text over and over in the table below. The meaning of the flags are:</p> <ul> <li><i>experimental</i> <p>We have no solid information about good/bad/optimal values for this parameter. Feedback with experience and observations are most welcome.</p> </li> <li><i>delayed</i> <p>This parameter can be changed on the fly, but will not take effect immediately.</p> </li> <li><i>restart</i> <p>The worker process must be stopped and restarted, before this parameter takes effect.</p> </li> <li><i>reload</i> <p>The VCL programs must be reloaded for this parameter to take effect.</p> </li> <li><i>wizard</i> <p>Do not touch unless you <i>really</i> know what you're doing.</p> </li> <li><i>only_root</i> <p>Only works if <i>varnishd</i> is running as root.</p> </li>
</ul><h3>Default Value Exceptions on 32 bit Systems</h3>
<p>Be aware that on 32 bit systems, certain default or maximum values are reduced relative to the values listed below, in order to conserve VM space:</p> <ul> <li>workspace_client: 24k</li> <li>workspace_backend: 20k</li> <li>http_resp_size: 8k</li> <li>http_req_size: 12k</li> <li>gzip_buffer: 4k</li> <li>vsl_buffer: 4k</li> <li>vsl_space: 1G (maximum)</li> <li>thread_pool_stack: 64k</li>
</ul><h3>List of Parameters</h3>
<p>This text is produced from the same text you will find in the CLI if you use the param.show command:</p> <h3>accept_filter</h3>
<p>NB: This parameter depends on a feature which is not available on all platforms.</p> <ul> <li>Units: bool</li> <li>Default: on (if your platform supports accept filters)</li>
</ul>
<p>Enable kernel accept-filters. This may require a kernel module to be loaded to have an effect when enabled.</p>
<p>Enabling accept_filter may prevent some requests to reach Varnish in the first place. Malformed requests may go unnoticed and not increase the client_req_400 counter. GET or HEAD requests with a body may be blocked altogether.</p> <h3>acceptor_sleep_decay</h3> <ul> <li>Default: 0.9</li> <li>Minimum: 0</li> <li>Maximum: 1</li> <li>Flags: experimental</li>
</ul>
<p>If we run out of resources, such as file descriptors or worker threads, the acceptor will sleep between accepts. This parameter (multiplicatively) reduce the sleep duration for each successful accept. (ie: 0.9 = reduce by 10%)</p> <h3>acceptor_sleep_incr</h3> <ul> <li>Units: seconds</li> <li>Default: 0.000</li> <li>Minimum: 0.000</li> <li>Maximum: 1.000</li> <li>Flags: experimental</li>
</ul>
<p>If we run out of resources, such as file descriptors or worker threads, the acceptor will sleep between accepts. This parameter control how much longer we sleep, each time we fail to accept a new connection.</p> <h3>acceptor_sleep_max</h3> <ul> <li>Units: seconds</li> <li>Default: 0.050</li> <li>Minimum: 0.000</li> <li>Maximum: 10.000</li> <li>Flags: experimental</li>
</ul>
<p>If we run out of resources, such as file descriptors or worker threads, the acceptor will sleep between accepts. This parameter limits how long it can sleep between attempts to accept new connections.</p> <h3>auto_restart</h3> <ul> <li>Units: bool</li> <li>Default: on</li>
</ul>
<p>Automatically restart the child/worker process if it dies.</p> <h3>backend_idle_timeout</h3> <ul> <li>Units: seconds</li> <li>Default: 60.000</li> <li>Minimum: 1.000</li>
</ul>
<p>Timeout before we close unused backend connections.</p> <h3>backend_local_error_holddown</h3> <ul> <li>Units: seconds</li> <li>Default: 10.000</li> <li>Minimum: 0.000</li> <li>Flags: experimental</li>
</ul>
<p>When connecting to backends, certain error codes (EADDRNOTAVAIL, EACCESS, EPERM) signal a local resource shortage or configuration issue for which retrying connection attempts may worsen the situation due to the complexity of the operations involved in the kernel. This parameter prevents repeated connection attempts for the configured duration.</p> <h3>backend_remote_error_holddown</h3> <ul> <li>Units: seconds</li> <li>Default: 0.250</li> <li>Minimum: 0.000</li> <li>Flags: experimental</li>
</ul>
<p>When connecting to backends, certain error codes (ECONNREFUSED, ENETUNREACH) signal fundamental connection issues such as the backend not accepting connections or routing problems for which repeated connection attempts are considered useless This parameter prevents repeated connection attempts for the configured duration.</p> <h3>backend_wait_limit</h3> <ul> <li>Default: 0</li> <li>Minimum: 0</li> <li>Flags: experimental</li>
</ul>
<p>Maximum number of transactions that can queue waiting for a backend connection to become available. This default of 0 (zero) means that there is no transaction queueing. VCL can override this default value for each backend.</p>
<p>Note that this feature must be used with caution, as it can cause threads to pile up and increase response times.</p> <h3>backend_wait_timeout</h3> <ul> <li>Units: seconds</li> <li>Default: 0.000</li> <li>Minimum: 0.000</li> <li>Flags: timeout, experimental</li>
</ul>
<p>When a backend has no connections available for a transaction, the transaction can be queued (see backend_wait_limit) to wait for a connection. This is the default time that the transaction will wait before giving up. VCL can override this default value for each backend.</p>
<p>It is strongly advised to never set this higher than a couple of seconds.</p> <h3>ban_any_variant</h3> <ul> <li>Units: checks</li> <li>Default: 10000</li> <li>Minimum: 0</li>
</ul>
<p>Maximum number of possibly non matching variants that we evaluate against the ban list during a lookup. Setting this to 0 means that only the matching variants will be evaluated against the current ban list.</p> <h3>ban_cutoff</h3> <ul> <li>Units: bans</li> <li>Default: 0</li> <li>Minimum: 0</li> <li>Flags: experimental</li>
</ul>
<p>Expurge long tail content from the cache to keep the number of bans below this value. 0 disables.</p>
<p>When this parameter is set to a non-zero value, the ban lurker continues to work the ban list as usual top to bottom, but when it reaches the ban_cutoff-th ban, it treats all objects as if they matched a ban and expunges them from cache. As actively used objects get tested against the ban list at request time and thus are likely to be associated with bans near the top of the ban list, with ban_cutoff, least recently accessed objects (the &quot;long tail&quot;) are removed.</p>
<p>This parameter is a safety net to avoid bad response times due to bans being tested at lookup time. Setting a cutoff trades response time for cache efficiency. The recommended value is proportional to rate(bans_lurker_tests_tested) / n_objects while the ban lurker is working, which is the number of bans the system can sustain. The additional latency due to request ban testing is in the order of ban_cutoff / rate(bans_lurker_tests_tested). For example, for rate(bans_lurker_tests_tested) = 2M/s and a tolerable latency of 100ms, a good value for ban_cutoff may be 200K.</p> <h3>ban_dups</h3> <ul> <li>Units: bool</li> <li>Default: on</li>
</ul>
<p>Eliminate older identical bans when a new ban is added. This saves CPU cycles by not comparing objects to identical bans. This is a waste of time if you have many bans which are never identical.</p> <h3>ban_lurker_age</h3> <ul> <li>Units: seconds</li> <li>Default: 60.000</li> <li>Minimum: 0.000</li>
</ul>
<p>The ban lurker will ignore bans until they are this old. When a ban is added, the active traffic will be tested against it as part of object lookup. Because many applications issue bans in bursts, this parameter holds the ban-lurker off until the rush is over. This should be set to the approximate time which a ban-burst takes.</p> <h3>ban_lurker_batch</h3> <ul> <li>Default: 1000</li> <li>Minimum: 1</li>
</ul>
<p>The ban lurker sleeps ${ban_lurker_sleep} after examining this many objects. Use this to pace the ban-lurker if it eats too many resources.</p> <h3>ban_lurker_holdoff</h3> <ul> <li>Units: seconds</li> <li>Default: 0.010</li> <li>Minimum: 0.000</li> <li>Flags: experimental</li>
</ul>
<p>How long the ban lurker sleeps when giving way to lookup due to lock contention.</p> <h3>ban_lurker_sleep</h3> <ul> <li>Units: seconds</li> <li>Default: 0.010</li> <li>Minimum: 0.000</li>
</ul>
<p>How long the ban lurker sleeps after examining ${ban_lurker_batch} objects. Use this to pace the ban-lurker if it eats too many resources. A value of zero will disable the ban lurker entirely.</p> <h3>between_bytes_timeout</h3> <ul> <li>Units: seconds</li> <li>Default: 60.000</li> <li>Minimum: 0.000</li> <li>Flags: timeout</li>
</ul>
<p>We only wait for this many seconds between bytes received from the backend before giving up the fetch. VCL values, per backend or per backend request take precedence. This parameter does not apply to pipe'ed requests.</p> <h3>cc_command</h3>
<p>NB: The actual default value for this parameter depends on the Varnish build environment and options.</p> <ul> <li>Default: exec $CC $CFLAGS %w -shared -o %o %s</li> <li>Flags: must_reload</li>
</ul>
<p>The command used for compiling the C source code to a <a href="/docs/linux/man/3-dlopen/">dlopen</a>(3) loadable object. The following expansions can be used:</p> <ul> <li>%s: the source file name</li> <li>%o: the output file name</li> <li>%w: the cc_warnings parameter</li> <li>%d: the raw default cc_command</li> <li>%D: the expanded default cc_command</li> <li>%n: the working directory (-n option)</li> <li>%%: a percent sign</li>
</ul><p>Unknown percent expansion sequences are ignored, and to avoid future incompatibilities percent characters should be escaped with a double percent sequence.</p>
<p>The %d and %D expansions allow passing the parameter's default value to a wrapper script to perform additional processing.</p> <h3>cc_warnings</h3>
<p>NB: The actual default value for this parameter depends on the Varnish build environment and options.</p> <ul> <li>Default: -Wall -Werror</li> <li>Flags: must_reload</li>
</ul>
<p>Warnings used when compiling the C source code with the cc_command parameter. By default, VCL is compiled with the same set of warnings as Varnish itself.</p> <h3>cli_limit</h3> <ul> <li>Units: bytes</li> <li>Default: 64k</li> <li>Minimum: 128b</li> <li>Maximum: 99999999b</li>
</ul>
<p>Maximum size of CLI response. If the response exceeds this limit, the response code will be 201 instead of 200 and the last line will indicate the truncation.</p> <h3>cli_timeout</h3> <ul> <li>Units: seconds</li> <li>Default: 60.000</li> <li>Minimum: 0.000</li> <li>Flags: timeout</li>
</ul>
<p>Timeout for the child's replies to CLI requests.</p> <h3>clock_skew</h3> <ul> <li>Units: seconds</li> <li>Default: 10</li> <li>Minimum: 0</li>
</ul>
<p>How much clockskew we are willing to accept between the backend and our own clock.</p> <h3>clock_step</h3> <ul> <li>Units: seconds</li> <li>Default: 1.000</li> <li>Minimum: 0.000</li>
</ul>
<p>How much observed clock step we are willing to accept before we panic.</p> <h3>connect_timeout</h3> <ul> <li>Units: seconds</li> <li>Default: 3.500</li> <li>Minimum: 0.000</li> <li>Flags: timeout</li>
</ul>
<p>Default connection timeout for backend connections. We only try to connect to the backend for this many seconds before giving up. VCL can override this default value for each backend and backend request.</p> <h3>critbit_cooloff</h3> <ul> <li>Units: seconds</li> <li>Default: 180.000</li> <li>Minimum: 60.000</li> <li>Maximum: 254.000</li> <li>Flags: wizard</li>
</ul>
<p>How long the critbit hasher keeps deleted objheads on the cooloff list.</p> <h3>debug</h3> <dl> 
<dt>•</dt> 
<dd>Default: none</dd>
</dl>
<p>Enable/Disable various kinds of debugging.</p> <dl> 
<dt><b><i>none</i></b></dt> 
<dd>Disable all debugging</dd>
</dl>
<p>Use +/- prefix to set/reset individual bits:</p> <dl> 
<dt><b><i>req_state</i></b></dt> 
<dd>VSL Request state engine</dd> 
<dt><b><i>workspace</i></b></dt> 
<dd>VSL Workspace operations</dd> 
<dt><b><i>waitinglist</i></b></dt> 
<dd>VSL Waitinglist events</dd> 
<dt><b><i>syncvsl</i></b></dt> 
<dd>Make VSL synchronous</dd> 
<dt><b><i>hashedge</i></b></dt> 
<dd>Edge cases in Hash</dd> 
<dt><b><i>vclrel</i></b></dt> 
<dd>Rapid VCL release</dd> 
<dt><b><i>lurker</i></b></dt> 
<dd>VSL Ban lurker</dd> 
<dt><b><i>esi_chop</i></b></dt> 
<dd>Chop ESI fetch to bits</dd> 
<dt><b><i>flush_head</i></b></dt> 
<dd>Flush after http1 head</dd> 
<dt><b><i>vtc_mode</i></b></dt> 
<dd>Varnishtest Mode</dd> 
<dt><b><i>witness</i></b></dt> 
<dd>Emit WITNESS lock records</dd> 
<dt><b><i>vsm_keep</i></b></dt> 
<dd>Keep the VSM file on restart</dd> 
<dt><b><i>slow_acceptor</i></b></dt> 
<dd>Slow down Acceptor</dd> 
<dt><b><i>h2_nocheck</i></b></dt> 
<dd>Disable various H2 checks</dd> 
<dt><b><i>vmod_so_keep</i></b></dt> 
<dd>Keep copied VMOD libraries</dd> 
<dt><b><i>processors</i></b></dt> 
<dd>Fetch/Deliver processors</dd> 
<dt><b><i>protocol</i></b></dt> 
<dd>Protocol debugging</dd> 
<dt><b><i>vcl_keep</i></b></dt> 
<dd>Keep VCL C and so files</dd> 
<dt><b><i>lck</i></b></dt> 
<dd>Additional lock statistics</dd>
</dl>
<h3>default_grace</h3> <ul> <li>Units: seconds</li> <li>Default: 10s</li> <li>Minimum: 0.000</li> <li>Flags: obj_sticky</li>
</ul>
<p>Default grace period. We will deliver an object this long after it has expired, provided another thread is attempting to get a new copy.</p> <h3>default_keep</h3> <ul> <li>Units: seconds</li> <li>Default: 0s</li> <li>Minimum: 0.000</li> <li>Flags: obj_sticky</li>
</ul>
<p>Default keep period. We will keep a useless object around this long, making it available for conditional backend fetches. That means that the object will be removed from the cache at the end of ttl+grace+keep.</p> <h3>default_ttl</h3> <ul> <li>Units: seconds</li> <li>Default: 2m</li> <li>Minimum: 0.000</li> <li>Flags: obj_sticky</li>
</ul>
<p>The TTL assigned to objects if neither the backend nor the VCL code assigns one.</p> <h3>experimental</h3> <dl> 
<dt>•</dt> 
<dd>Default: none</dd>
</dl>
<p>Enable/Disable experimental features.</p> <dl> 
<dt><b><i>none</i></b></dt> 
<dd>Disable all experimental features</dd>
</dl>
<p>Use +/- prefix to set/reset individual bits:</p> <dl> 
<dt><b><i>drop_pools</i></b></dt> 
<dd>Drop thread pools</dd>
</dl>
<h3>feature</h3> <dl> 
<dt>•</dt> 
<dd>Default: none,+https_scheme,+validate_headers,+vcl_req_reset</dd>
</dl>
<p>Enable/Disable various minor features.</p> <dl> 
<dt><b><i>default</i></b></dt> 
<dd>Set default value (deprecated: use param.reset)</dd> 
<dt><b><i>none</i></b></dt> 
<dd>Disable all features.</dd>
</dl>
<p>Use +/- prefix to enable/disable individual feature:</p> <dl> 
<dt><b><i>http2</i></b></dt> 
<dd>Enable HTTP/2 protocol support.</dd> 
<dt><b><i>short_panic</i></b></dt> 
<dd>Short panic message.</dd> 
<dt><b><i>no_coredump</i></b></dt> 
<dd>No coredumps. Must be set before child process starts.</dd> 
<dt><b><i>https_scheme</i></b></dt> 
<dd>Extract host from full URI in the HTTP/1 request line, if the scheme is https.</dd> 
<dt><b><i>http_date_postel</i></b></dt> 
<dd>Tolerate non compliant timestamp headers like <i>Date</i>, <i>Last-Modified</i>, <i>Expires</i> etc.</dd> 
<dt><b><i>esi_ignore_https</i></b></dt> 
<dd>Convert <i>&lt;esi:include src&quot;https://...</i> to <i>http://...</i></dd> 
<dt><b><i>esi_disable_xml_check</i></b></dt> 
<dd>Allow ESI processing on non-XML ESI bodies</dd> 
<dt><b><i>esi_ignore_other_elements</i></b></dt> 
<dd>Ignore XML syntax errors in ESI bodies.</dd> 
<dt><b><i>esi_remove_bom</i></b></dt> 
<dd>Ignore UTF-8 BOM in ESI bodies.</dd> 
<dt><b><i>esi_include_onerror</i></b></dt> 
<dd>Parse the onerror attribute of &lt;esi:include&gt; tags.</dd> 
<dt><b><i>wait_silo</i></b></dt> 
<dd>Wait for persistent silos to completely load before serving requests.</dd> 
<dt><b><i>validate_headers</i></b></dt> 
<dd>Validate all header set operations to conform to RFC9110 section 5.5.</dd> 
<dt><b><i>busy_stats_rate</i></b></dt> 
<dd>Make busy workers comply with thread_stats_rate.</dd> 
<dt><b><i>trace</i></b></dt> 
<dd>Enable VCL tracing by default (enable (be)req.trace). Required for tracing vcl_init / vcl_fini</dd> 
<dt><b><i>vcl_req_reset</i></b></dt> 
<dd>Stop processing client VCL once the client is gone. When this happens MAIN.req_reset is incremented.</dd>
</dl>
<h3>fetch_chunksize</h3> <ul> <li>Units: bytes</li> <li>Default: 16k</li> <li>Minimum: 4k</li> <li>Flags: experimental</li>
</ul>
<p>The default chunksize used by fetcher. This should be bigger than the majority of objects with short TTLs. Internal limits in the storage_file module makes increases above 128kb a dubious idea.</p> <h3>fetch_maxchunksize</h3> <ul> <li>Units: bytes</li> <li>Default: 0.25G</li> <li>Minimum: 64k</li> <li>Flags: experimental</li>
</ul>
<p>The maximum chunksize we attempt to allocate from storage. Making this too large may cause delays and storage fragmentation.</p> <h3>first_byte_timeout</h3> <ul> <li>Units: seconds</li> <li>Default: 60.000</li> <li>Minimum: 0.000</li> <li>Flags: timeout</li>
</ul>
<p>Default timeout for receiving first byte from backend. We only wait for this many seconds for the first byte before giving up. VCL can override this default value for each backend and backend request. This parameter does not apply to pipe'ed requests.</p> <h3>gzip_buffer</h3> <ul> <li>Units: bytes</li> <li>Default: 32k</li> <li>Minimum: 2k</li> <li>Flags: experimental</li>
</ul>
<p>Size of malloc buffer used for gzip processing. These buffers are used for in-transit data, for instance gunzip'ed data being sent to a client.Making this space to small results in more overhead, writes to sockets etc, making it too big is probably just a waste of memory.</p> <h3>gzip_level</h3> <ul> <li>Default: 6</li> <li>Minimum: 0</li> <li>Maximum: 9</li>
</ul>
<p>Gzip compression level: 0=debug, 1=fast, 9=best</p> <h3>gzip_memlevel</h3> <ul> <li>Default: 8</li> <li>Minimum: 1</li> <li>Maximum: 9</li>
</ul>
<p>Gzip memory level 1=slow/least, 9=fast/most compression. Memory impact is 1=1k, 2=2k, ... 9=256k.</p> <h3>h2_header_table_size</h3> <ul> <li>Units: bytes</li> <li>Default: 4k</li> <li>Minimum: 0b</li>
</ul>
<p>HTTP2 header table size. This is the size that will be used for the HPACK dynamic decoding table.</p>
<p>The value of this parameter defines SETTINGS_HEADER_TABLE_SIZE in the initial SETTINGS frame sent to the client when a new HTTP2 session is established.</p> <h3>h2_initial_window_size</h3> <ul> <li>Units: bytes</li> <li>Default: 65535b</li> <li>Minimum: 65535b</li> <li>Maximum: 2147483647b</li>
</ul>
<p>HTTP2 initial flow control window size.</p>
<p>The value of this parameter defines SETTINGS_INITIAL_WINDOW_SIZE in the initial SETTINGS frame sent to the client when a new HTTP2 session is established.</p> <h3>h2_max_concurrent_streams</h3> <ul> <li>Units: streams</li> <li>Default: 100</li> <li>Minimum: 0</li>
</ul>
<p>HTTP2 Maximum number of concurrent streams. This is the number of requests that can be active at the same time for a single HTTP2 connection.</p>
<p>The value of this parameter defines SETTINGS_MAX_CONCURRENT_STREAMS in the initial SETTINGS frame sent to the client when a new HTTP2 session is established.</p> <h3>h2_max_frame_size</h3> <ul> <li>Units: bytes</li> <li>Default: 16k</li> <li>Minimum: 16k</li> <li>Maximum: 16777215b</li>
</ul>
<p>HTTP2 maximum per frame payload size we are willing to accept.</p>
<p>The value of this parameter defines SETTINGS_MAX_FRAME_SIZE in the initial SETTINGS frame sent to the client when a new HTTP2 session is established.</p> <h3>h2_max_header_list_size</h3> <ul> <li>Units: bytes</li> <li>Default: 0b</li> <li>Minimum: 0b</li> <li>Maximum: 2147483647b</li>
</ul>
<p>HTTP2 maximum size of an uncompressed header list. This parameter is not mapped to SETTINGS_MAX_HEADER_LIST_SIZE in the initial SETTINGS frame, the http_req_size parameter is instead.</p>
<p>The http_req_size advises HTTP2 clients of the maximum size for the header list. Exceeding http_req_size results in a reset stream after processing the HPACK block to preserve the connection, but exceeding h2_max_header_list_size results in the HTTP2 connection going away immediately.</p>
<p>If h2_max_header_list_size is lower than http_req_size, it has no effect, except for the special value zero interpreted as 150% of http_req_size.</p> <h3>h2_rapid_reset</h3> <ul> <li>Units: seconds</li> <li>Default: 1.000</li> <li>Minimum: 0.000</li> <li>Flags: delayed, experimental</li>
</ul>
<p>The upper threshold for how soon an http/2 RST_STREAM frame has to be parsed after a HEADERS frame for it to be treated as suspect and subjected to the rate limits specified by h2_rapid_reset_limit and h2_rapid_reset_period. Changes to this parameter affect the default for new HTTP2 sessions. vmod_h2(3) can be used to adjust it from VCL.</p> <h3>h2_rapid_reset_limit</h3> <ul> <li>Default: 100</li> <li>Minimum: 0</li> <li>Flags: delayed, experimental</li>
</ul>
<p>HTTP2 RST Allowance. Specifies the maximum number of allowed stream resets issued by a client over a time period before the connection is closed. Setting this parameter to 0 disables the limit. Changes to this parameter affect the default for new HTTP2 sessions. vmod_h2(3) can be used to adjust it from VCL.</p> <h3>h2_rapid_reset_period</h3> <ul> <li>Units: seconds</li> <li>Default: 60.000</li> <li>Minimum: 1.000</li> <li>Flags: delayed, experimental, wizard</li>
</ul>
<p>HTTP2 sliding window duration for h2_rapid_reset_limit. Changes to this parameter affect the default for new HTTP2 sessions. vmod_h2(3) can be used to adjust it from VCL.</p> <h3>h2_rx_window_increment</h3> <ul> <li>Units: bytes</li> <li>Default: 1M</li> <li>Minimum: 1M</li> <li>Maximum: 1G</li> <li>Flags: wizard</li>
</ul>
<p>HTTP2 Receive Window Increments. How big credits we send in WINDOW_UPDATE frames Only affects incoming request bodies (ie: POST, PUT etc.)</p> <h3>h2_rx_window_low_water</h3> <ul> <li>Units: bytes</li> <li>Default: 10M</li> <li>Minimum: 65535b</li> <li>Maximum: 1G</li> <li>Flags: wizard</li>
</ul>
<p>HTTP2 Receive Window low water mark. We try to keep the window at least this big Only affects incoming request bodies (ie: POST, PUT etc.)</p> <h3>h2_rxbuf_storage</h3> <ul> <li>Default: Transient</li> <li>Flags: must_restart</li>
</ul>
<p>The name of the storage backend that HTTP/2 receive buffers should be allocated from.</p> <h3>h2_window_timeout</h3> <ul> <li>Units: seconds</li> <li>Default: 5.000</li> <li>Minimum: 0.000</li> <li>Flags: timeout, wizard</li>
</ul>
<p>HTTP2 time limit without window credits. How long a stream may wait for the client to credit the window and allow for more DATA frames to be sent.</p> <h3>http1_iovs</h3> <ul> <li>Units: struct iovec (=16 bytes)</li> <li>Default: 64</li> <li>Minimum: 5</li> <li>Maximum: 1024</li> <li>Flags: wizard</li>
</ul>
<p>Number of io vectors to allocate for HTTP1 protocol transmission. A HTTP1 header needs 7 + 2 per HTTP header field. Allocated from workspace_thread. This parameter affects only io vectors used for client delivery. For backend fetches, the maximum number of io vectors (up to IOV_MAX) is allocated from available workspace_thread memory.</p> <h3>http_gzip_support</h3> <ul> <li>Units: bool</li> <li>Default: on</li>
</ul>
<dl> 
<dt><b>Enable gzip support. When enabled Varnish request compressed objects from the backend and store them compressed. If a client does not support gzip encoding Varnish will uncompress compressed objects on demand. Varnish will also rewrite the Accept-Encoding header of clients indicating support for gzip to:</b></dt> 
<dd>Accept-Encoding: gzip</dd>
</dl><p>Clients that do not support gzip will have their Accept-Encoding header removed. For more information on how gzip is implemented please see the chapter on gzip in the Varnish reference.</p>
<p>When gzip support is disabled the variables beresp.do_gzip and beresp.do_gunzip have no effect in VCL.</p> <h3>http_max_hdr</h3> <ul> <li>Units: header lines</li> <li>Default: 64</li> <li>Minimum: 32</li> <li>Maximum: 65535</li>
</ul>
<p>Maximum number of HTTP header lines we allow in {req|resp|bereq|beresp}.http (obj.http is autosized to the exact number of headers). Cheap, ~20 bytes, in terms of workspace memory. Note that the first line occupies five header lines.</p> <h3>http_range_support</h3> <ul> <li>Units: bool</li> <li>Default: on</li>
</ul>
<p>Enable support for HTTP Range headers.</p> <h3>http_req_hdr_len</h3> <ul> <li>Units: bytes</li> <li>Default: 8k</li> <li>Minimum: 40b</li>
</ul>
<p>Maximum length of any HTTP client request header we will allow. The limit is inclusive its continuation lines.</p> <h3>http_req_overflow_status</h3> <ul> <li>Units: HTTP status code or 0 to disable</li> <li>Default: 0</li> <li>Minimum: 400</li> <li>Maximum: 499</li>
</ul>
<p>HTTP status code to be returned if http_req_size is exceeded. The default value of 0 closes the connection silently without sending a HTTP response. Note that there is no standard HTTP status which exactly matches the implementation of http_req_size. 414 applies to the URL only, while 413 applies to the request body. 400 is probably the least incorrect alternative value to sending no response at all (0).</p> <h3>http_req_size</h3> <ul> <li>Units: bytes</li> <li>Default: 32k</li> <li>Minimum: 0.25k</li>
</ul>
<p>Maximum number of bytes of HTTP client request we will deal with. This is a limit on all bytes up to the double blank line which ends the HTTP request. The memory for the request is allocated from the client workspace (param: workspace_client) and this parameter limits how much of that the request is allowed to take up.</p>
<p>For HTTP2 clients, it is advertised as MAX_HEADER_LIST_SIZE in the initial SETTINGS frame.</p> <h3>http_resp_hdr_len</h3> <ul> <li>Units: bytes</li> <li>Default: 8k</li> <li>Minimum: 40b</li>
</ul>
<p>Maximum length of any HTTP backend response header we will allow. The limit is inclusive its continuation lines.</p> <h3>http_resp_size</h3> <ul> <li>Units: bytes</li> <li>Default: 32k</li> <li>Minimum: 0.25k</li>
</ul>
<p>Maximum number of bytes of HTTP backend response we will deal with. This is a limit on all bytes up to the double blank line which ends the HTTP response. The memory for the response is allocated from the backend workspace (param: workspace_backend) and this parameter limits how much of that the response is allowed to take up.</p> <h3>idle_send_timeout</h3> <ul> <li>Units: seconds</li> <li>Default: 60.000</li> <li>Minimum: 0.000</li> <li>Maximum: 3600.000</li> <li>Flags: timeout, delayed</li>
</ul>
<p>Send timeout for individual pieces of data on client connections. May get extended if 'send_timeout' applies.</p>
<p>When this timeout is hit, the session is closed.</p>
<p>See the man page for <i><a href="/docs/linux/man/2-setsockopt/">setsockopt</a>(2)</i> or <i><a href="/docs/linux/man/7-socket/">socket</a>(7)</i> under <b>SO_SNDTIMEO</b> for more information.</p> <h3>listen_depth</h3> <ul> <li>Units: connections</li> <li>Default: 1024</li> <li>Minimum: 0</li> <li>Flags: must_restart</li>
</ul>
<p>Listen queue depth.</p> <h3>lru_interval</h3> <ul> <li>Units: seconds</li> <li>Default: 2.000</li> <li>Minimum: 0.000</li> <li>Flags: experimental</li>
</ul>
<p>Grace period before object moves on LRU list. Objects are only moved to the front of the LRU list if they have not been moved there already inside this timeout period. This reduces the amount of lock operations necessary for LRU list access.</p> <h3>max_esi_depth</h3> <ul> <li>Units: levels</li> <li>Default: 5</li> <li>Minimum: 0</li>
</ul>
<p>Maximum depth of esi:include processing.</p> <h3>max_restarts</h3> <ul> <li>Units: restarts</li> <li>Default: 4</li> <li>Minimum: 0</li> <li>Flags: delayed</li>
</ul>
<p>Upper limit on how many times a request can restart.</p> <h3>max_retries</h3> <ul> <li>Units: retries</li> <li>Default: 4</li> <li>Minimum: 0</li> <li>Flags: delayed</li>
</ul>
<p>Upper limit on how many times a backend fetch can retry.</p> <h3>max_vcl</h3> <ul> <li>Default: 100</li> <li>Minimum: 0</li>
</ul>
<p>Threshold of loaded VCL programs. (VCL labels are not counted.) Parameter max_vcl_handling determines behaviour.</p> <h3>max_vcl_handling</h3> <ul> <li>Default: 1</li> <li>Minimum: 0</li> <li>Maximum: 2</li>
</ul>
<p>Behaviour when attempting to exceed max_vcl loaded VCL.</p> <ul> <li>0 - Ignore max_vcl parameter.</li> <li>1 - Issue warning.</li> <li>2 - Refuse loading VCLs.</li>
</ul><h3>nuke_limit</h3> <ul> <li>Units: allocations</li> <li>Default: 50</li> <li>Minimum: 0</li> <li>Flags: experimental</li>
</ul>
<p>Maximum number of objects we attempt to nuke in order to make space for a object body.</p> <h3>panic_buffer</h3> <ul> <li>Units: bytes</li> <li>Default: 64k</li> <li>Minimum: 4k</li> <li>Maximum: 10M</li> <li>Flags: must_restart</li>
</ul>
<p>Size of the panic message buffer. The panic buffer is allocated in the working directory as memory shared between the management and worker process, so sufficient working directory space should be accounted for if this value is adjusted. Panic messages are truncated to the configured size.</p> <h3>pcre2_depth_limit</h3> <ul> <li>Default: 20</li> <li>Minimum: 1</li>
</ul>
<p>The recursion depth-limit for the internal match logic in a pcre2_match().</p>
<p>(See: pcre2_set_depth_limit() in pcre2 docs.)</p>
<p>This puts an upper limit on the amount of stack used by PCRE2 for certain classes of regular expressions.</p>
<p>We have set the default value low in order to prevent crashes, at the cost of possible regexp matching failures.</p>
<p>Matching failures will show up in the log as VCL_Error messages.</p> <h3>pcre2_jit_compilation</h3> <ul> <li>Units: bool</li> <li>Default: on</li>
</ul>
<p>Use the pcre2 JIT compiler if available.</p> <h3>pcre2_match_limit</h3> <ul> <li>Default: 10000</li> <li>Minimum: 1</li>
</ul>
<p>The limit for the number of calls to the internal match logic in pcre2_match().</p>
<p>(See: pcre2_set_match_limit() in pcre2 docs.)</p>
<p>This parameter limits how much CPU time regular expression matching can soak up.</p> <h3>ping_interval</h3> <ul> <li>Units: seconds</li> <li>Default: 3</li> <li>Minimum: 0</li> <li>Flags: must_restart</li>
</ul>
<p>Interval between pings from parent to child. Zero will disable pinging entirely, which makes it possible to attach a debugger to the child.</p> <h3>pipe_sess_max</h3> <ul> <li>Units: connections</li> <li>Default: 0</li> <li>Minimum: 0</li>
</ul>
<p>Maximum number of sessions dedicated to pipe transactions.</p> <h3>pipe_task_deadline</h3> <ul> <li>Units: seconds</li> <li>Default: 0.000</li> <li>Minimum: 0.000</li> <li>Flags: timeout</li>
</ul>
<p>Deadline for PIPE sessions. Regardless of activity in either direction after this many seconds, the session is closed.</p> <h3>pipe_timeout</h3> <ul> <li>Units: seconds</li> <li>Default: 60.000</li> <li>Minimum: 0.000</li> <li>Flags: timeout</li>
</ul>
<p>Idle timeout for PIPE sessions. If nothing have been received in either direction for this many seconds, the session is closed.</p> <h3>pool_req</h3> <dl> 
<dt>•</dt> 
<dd>Default: 10,100,10</dd>
</dl>
<p>Parameters for per worker pool request memory pool.</p>
<p>The three numbers are:</p> <dl> 
<dt><b><i>min_pool</i></b></dt> 
<dd>minimum size of free pool.</dd> 
<dt><b><i>max_pool</i></b></dt> 
<dd>maximum size of free pool.</dd> 
<dt><b><i>max_age</i></b></dt> 
<dd>max age of free element.</dd>
</dl>
<h3>pool_sess</h3> <dl> 
<dt>•</dt> 
<dd>Default: 10,100,10</dd>
</dl>
<p>Parameters for per worker pool session memory pool.</p>
<p>The three numbers are:</p> <dl> 
<dt><b><i>min_pool</i></b></dt> 
<dd>minimum size of free pool.</dd> 
<dt><b><i>max_pool</i></b></dt> 
<dd>maximum size of free pool.</dd> 
<dt><b><i>max_age</i></b></dt> 
<dd>max age of free element.</dd>
</dl>
<h3>pool_vbo</h3> <dl> 
<dt>•</dt> 
<dd>Default: 10,100,10</dd>
</dl>
<p>Parameters for backend object fetch memory pool.</p>
<p>The three numbers are:</p> <dl> 
<dt><b><i>min_pool</i></b></dt> 
<dd>minimum size of free pool.</dd> 
<dt><b><i>max_pool</i></b></dt> 
<dd>maximum size of free pool.</dd> 
<dt><b><i>max_age</i></b></dt> 
<dd>max age of free element.</dd>
</dl>
<h3>prefer_ipv6</h3> <ul> <li>Units: bool</li> <li>Default: off</li>
</ul>
<p>Prefer IPv6 address when connecting to backends which have both IPv4 and IPv6 addresses.</p> <h3>rush_exponent</h3> <ul> <li>Units: requests per request</li> <li>Default: 3</li> <li>Minimum: 2</li> <li>Flags: experimental</li>
</ul>
<p>How many parked request we start for each completed request on the object. NB: Even with the implicit delay of delivery, this parameter controls an exponential increase in number of worker threads.</p> <h3>send_timeout</h3> <ul> <li>Units: seconds</li> <li>Default: 600.000</li> <li>Minimum: 0.000</li> <li>Flags: timeout, delayed</li>
</ul>
<p>Total timeout for ordinary HTTP1 responses. Does not apply to some internally generated errors and pipe mode.</p>
<p>When 'idle_send_timeout' is hit while sending an HTTP1 response, the timeout is extended unless the total time already taken for sending the response in its entirety exceeds this many seconds.</p>
<p>When this timeout is hit, the session is closed</p> <h3>shortlived</h3> <ul> <li>Units: seconds</li> <li>Default: 10.000</li> <li>Minimum: 0.000</li>
</ul>
<p>Objects created with (ttl+grace+keep) shorter than this are always put in transient storage.</p> <h3>sigsegv_handler</h3> <ul> <li>Units: bool</li> <li>Default: on</li> <li>Flags: must_restart</li>
</ul>
<p>Install a signal handler which tries to dump debug information on segmentation faults, bus errors and abort signals.</p> <h3>startup_timeout</h3> <ul> <li>Units: seconds</li> <li>Default: 0.000</li> <li>Minimum: 0.000</li> <li>Flags: timeout</li>
</ul>
<p>Alternative timeout for the initial worker process startup. If cli_timeout is longer than startup_timeout, it is used instead.</p> <h3>syslog_cli_traffic</h3> <ul> <li>Units: bool</li> <li>Default: on</li>
</ul>
<p>Log all CLI traffic to syslog(LOG_INFO).</p> <h3>tcp_fastopen</h3>
<p>NB: This parameter depends on a feature which is not available on all platforms.</p> <ul> <li>Units: bool</li> <li>Default: off</li> <li>Flags: must_restart</li>
</ul>
<p>Enable TCP Fast Open extension.</p> <h3>tcp_keepalive_intvl</h3>
<p>NB: This parameter depends on a feature which is not available on all platforms.</p> <ul> <li>Units: seconds</li> <li>Default: platform dependent</li> <li>Minimum: 1.000</li> <li>Maximum: 100.000</li> <li>Flags: experimental</li>
</ul>
<p>The number of seconds between TCP keep-alive probes. Ignored for Unix domain sockets.</p> <h3>tcp_keepalive_probes</h3>
<p>NB: This parameter depends on a feature which is not available on all platforms.</p> <ul> <li>Units: probes</li> <li>Default: platform dependent</li> <li>Minimum: 1</li> <li>Maximum: 100</li> <li>Flags: experimental</li>
</ul>
<p>The maximum number of TCP keep-alive probes to send before giving up and killing the connection if no response is obtained from the other end. Ignored for Unix domain sockets.</p> <h3>tcp_keepalive_time</h3>
<p>NB: This parameter depends on a feature which is not available on all platforms.</p> <ul> <li>Units: seconds</li> <li>Default: platform dependent</li> <li>Minimum: 1.000</li> <li>Maximum: 7200.000</li> <li>Flags: experimental</li>
</ul>
<p>The number of seconds a connection needs to be idle before TCP begins sending out keep-alive probes. Ignored for Unix domain sockets.</p> <h3>thread_pool_add_delay</h3> <ul> <li>Units: seconds</li> <li>Default: 0.000</li> <li>Minimum: 0.000</li> <li>Flags: experimental</li>
</ul>
<p>Wait at least this long after creating a thread.</p>
<p>Some (buggy) systems may need a short (sub-second) delay between creating threads. Set this to a few milliseconds if you see the 'threads_failed' counter grow too much.</p>
<p>Setting this too high results in insufficient worker threads.</p> <h3>thread_pool_destroy_delay</h3> <ul> <li>Units: seconds</li> <li>Default: 1.000</li> <li>Minimum: 0.010</li> <li>Flags: delayed, experimental</li>
</ul>
<p>Wait this long after destroying a thread.</p>
<p>This controls the decay of thread pools when idle(-ish).</p> <h3>thread_pool_fail_delay</h3> <ul> <li>Units: seconds</li> <li>Default: 0.200</li> <li>Minimum: 0.010</li> <li>Flags: experimental</li>
</ul>
<p>Wait at least this long after a failed thread creation before trying to create another thread.</p>
<p>Failure to create a worker thread is often a sign that the end is near, because the process is running out of some resource. This delay tries to not rush the end on needlessly.</p>
<p>If thread creation failures are a problem, check that thread_pool_max is not too high.</p>
<p>It may also help to increase thread_pool_timeout and thread_pool_min, to reduce the rate at which treads are destroyed and later recreated.</p> <h3>thread_pool_max</h3> <ul> <li>Units: threads</li> <li>Default: 5000</li> <li>Minimum: thread_pool_min</li> <li>Flags: delayed</li>
</ul>
<p>The maximum number of worker threads in each pool.</p>
<p>Do not set this higher than you have to, since excess worker threads soak up RAM and CPU and generally just get in the way of getting work done.</p> <h3>thread_pool_min</h3> <ul> <li>Units: threads</li> <li>Default: 100</li> <li>Minimum: 5</li> <li>Maximum: thread_pool_max</li> <li>Flags: delayed</li>
</ul>
<p>The minimum number of worker threads in each pool.</p>
<p>Increasing this may help ramp up faster from low load situations or when threads have expired.</p>
<p>Technical minimum is 5 threads, but this parameter is strongly recommended to be at least 10</p> <h3>thread_pool_reserve</h3> <ul> <li>Units: threads</li> <li>Default: 0 (auto-tune: 5% of thread_pool_min)</li> <li>Maximum: 95% of thread_pool_min</li> <li>Flags: delayed</li>
</ul>
<p>The number of worker threads reserved for vital tasks in each pool.</p>
<p>Tasks may require other tasks to complete (for example, client requests may require backend requests, http2 sessions require streams, which require requests). This reserve is to ensure that lower priority tasks do not prevent higher priority tasks from running even under high load.</p>
<p>The effective value is at least 5 (the number of internal priority classes), irrespective of this parameter.</p> <h3>thread_pool_stack</h3> <ul> <li>Units: bytes</li> <li>Default: 80k</li> <li>Minimum: sysconf(_SC_THREAD_STACK_MIN)</li> <li>Flags: delayed</li>
</ul>
<p>Worker thread stack size. This will likely be rounded up to a multiple of 4k (or whatever the page_size might be) by the kernel.</p>
<p>The required stack size is primarily driven by the depth of the call-tree. The most common relevant determining factors in varnish core code are GZIP (un)compression, ESI processing and regular expression matches. VMODs may also require significant amounts of additional stack. The nesting depth of VCL subs is another factor, although typically not predominant.</p>
<p>The stack size is per thread, so the maximum total memory required for worker thread stacks is in the order of size = thread_pools x thread_pool_max x thread_pool_stack.</p>
<p>Thus, in particular for setups with many threads, keeping the stack size at a minimum helps reduce the amount of memory required by Varnish.</p>
<p>On the other hand, thread_pool_stack must be large enough under all circumstances, otherwise varnish will crash due to a stack overflow. Usually, a stack overflow manifests itself as a segmentation fault (aka segfault / SIGSEGV) with the faulting address being near the stack pointer (sp).</p>
<p>Unless stack usage can be reduced, thread_pool_stack must be increased when a stack overflow occurs. Setting it in 150%-200% increments is recommended until stack overflows cease to occur.</p> <h3>thread_pool_timeout</h3> <ul> <li>Units: seconds</li> <li>Default: 300.000</li> <li>Minimum: 10.000</li> <li>Flags: delayed, experimental</li>
</ul>
<p>Thread idle threshold.</p>
<p>Threads in excess of thread_pool_min, which have been idle for at least this long, will be destroyed.</p> <h3>thread_pool_watchdog</h3> <ul> <li>Units: seconds</li> <li>Default: 60.000</li> <li>Minimum: 0.100</li> <li>Flags: experimental</li>
</ul>
<p>Thread queue stuck watchdog.</p>
<p>If no queued work have been released for this long, the worker process panics itself.</p> <h3>thread_pools</h3> <ul> <li>Units: pools</li> <li>Default: 2</li> <li>Minimum: 1</li> <li>Maximum: 32</li> <li>Flags: delayed, experimental</li>
</ul>
<p>Number of worker thread pools.</p>
<p>Increasing the number of worker pools decreases lock contention. Each worker pool also has a thread accepting new connections, so for very high rates of incoming new connections on systems with many cores, increasing the worker pools may be required.</p>
<p>Too many pools waste CPU and RAM resources, and more than one pool for each CPU is most likely detrimental to performance.</p>
<p>Can be increased on the fly, but decreases require a restart to take effect, unless the drop_pools experimental debug flag is set.</p> <h3>thread_queue_limit</h3> <ul> <li>Units: requests</li> <li>Default: 20</li> <li>Minimum: 0</li> <li>Flags: experimental</li>
</ul>
<p>Permitted request queue length per thread-pool.</p>
<p>This sets the number of requests we will queue, waiting for an available thread. Above this limit sessions will be dropped instead of queued.</p> <h3>thread_stats_rate</h3> <ul> <li>Units: requests</li> <li>Default: 10</li> <li>Minimum: 0</li> <li>Flags: experimental</li>
</ul>
<p>Worker threads accumulate statistics, and dump these into the global stats counters if the lock is free when they finish a job (request/fetch etc.) This parameters defines the maximum number of jobs a worker thread may handle, before it is forced to dump its accumulated stats into the global counters.</p> <h3>timeout_idle</h3> <ul> <li>Units: seconds</li> <li>Default: 5.000</li> <li>Minimum: 0.000</li> <li>Maximum: 3600.000</li>
</ul>
<p>Idle timeout for client connections.</p>
<p>A connection is considered idle until we have received the full request headers.</p>
<p>This parameter is particularly relevant for HTTP1 keepalive connections which are closed unless the next request is received before this timeout is reached.</p> <h3>timeout_linger</h3> <ul> <li>Units: seconds</li> <li>Default: 0.050</li> <li>Minimum: 0.000</li> <li>Flags: experimental</li>
</ul>
<p>How long the worker thread lingers on an idle session before handing it over to the waiter. When sessions are reused, as much as half of all reuses happen within the first 100 msec of the previous request completing. Setting this too high results in worker threads not doing anything for their keep, setting it too low just means that more sessions take a detour around the waiter.</p> <h3>transit_buffer</h3> <ul> <li>Units: bytes</li> <li>Default: 0b</li> <li>Minimum: 0b</li>
</ul>
<p>The number of bytes which Varnish buffers for uncacheable backend streaming fetches - in other words, how many bytes Varnish reads from the backend ahead of what has been sent to the client. A zero value means no limit, the object is fetched as fast as possible.</p>
<p>When dealing with slow clients, setting this parameter to non-zero can prevent large uncacheable objects from being stored in full when the intent is to simply stream them to the client. As a result, a slow client transaction holds onto a backend connection until the end of the delivery.</p>
<p>This parameter is the default to the VCL variable <b>beresp.transit_buffer</b>, which can be used to control the transit buffer per backend request.</p> <h3>vary_notice</h3> <ul> <li>Units: variants</li> <li>Default: 10</li> <li>Minimum: 1</li>
</ul>
<p>How many variants need to be evaluated to log a Notice that there might be too many variants.</p> <h3>vcc_allow_inline_c</h3>
<p>Deprecated alias for the vcc_feature parameter.</p> <h3>vcc_err_unref</h3>
<p>Deprecated alias for the vcc_feature parameter.</p> <h3>vcc_feature</h3> <dl> 
<dt>•</dt> 
<dd>Default: none,+err_unref,+unsafe_path</dd>
</dl>
<p>Enable/Disable various VCC behaviors.</p> <dl> 
<dt><b><i>default</i></b></dt> 
<dd>Set default value (deprecated: use param.reset)</dd> 
<dt><b><i>none</i></b></dt> 
<dd>Disable all behaviors.</dd>
</dl>
<p>Use +/- prefix to enable/disable individual behavior:</p> <dl> 
<dt><b><i>err_unref</i></b></dt> 
<dd>Unreferenced VCL objects result in error.</dd> 
<dt><b><i>allow_inline_c</i></b></dt> 
<dd>Allow inline C code in VCL.</dd> 
<dt><b><i>unsafe_path</i></b></dt> 
<dd>Allow '/' in vmod &amp; include paths. Allow 'import ... from ...'.</dd>
</dl>
<h3>vcc_unsafe_path</h3>
<p>Deprecated alias for the vcc_feature parameter.</p> <h3>vcl_cooldown</h3> <ul> <li>Units: seconds</li> <li>Default: 600.000</li> <li>Minimum: 1.000</li>
</ul>
<p>How long a VCL is kept warm after being replaced as the active VCL (granularity approximately 30 seconds).</p> <h3>vcl_path</h3>
<p>NB: The actual default value for this parameter depends on the Varnish build environment and options.</p> <dl> 
<dt>•</dt> 
<dd>Default: ${sysconfdir}/varnish:${datadir}/varnish/vcl</dd>
</dl>
<p>Directory (or colon separated list of directories) from which relative VCL filenames (vcl.load and include) are to be found. By default Varnish searches VCL files in both the system configuration and shared data directories to allow packages to drop their VCL files in a standard location where relative includes would work. Includes using +glob cannot be searched in vcl_path.</p> <h3>vmod_path</h3>
<p>NB: The actual default value for this parameter depends on the Varnish build environment and options.</p> <dl> 
<dt>•</dt> 
<dd>Default: ${libdir}/varnish/vmods</dd>
</dl>
<p>Directory (or colon separated list of directories) where VMODs are to be found.</p> <h3>vsl_buffer</h3> <ul> <li>Units: bytes</li> <li>Default: 16k</li> <li>Minimum: vsl_reclen + 12 bytes</li>
</ul>
<p>Bytes of (req-/backend-)workspace dedicated to buffering VSL records. When this parameter is adjusted, most likely workspace_client and workspace_backend will have to be adjusted by the same amount.</p>
<p>Setting this too high costs memory, setting it too low will cause more VSL flushes and likely increase lock-contention on the VSL mutex.</p> <h3>vsl_mask</h3> <dl> 
<dt>•</dt> 
<dd>Default: all,-Debug,-ObjProtocol,-ObjStatus,-ObjReason,-ObjHeader,-ExpKill,-WorkThread,-Hash,-VfpAcct,-H2RxHdr,-H2RxBody,-H2TxHdr,-H2TxBody,-VdpAcct</dd>
</dl>
<p>Mask individual VSL messages from being logged.</p> <dl> 
<dt><b><i>all</i></b></dt> 
<dd>Enable all tags</dd> 
<dt><b><i>default</i></b></dt> 
<dd>Set default value (deprecated: use param.reset)</dd>
</dl>
<p>Use +/- prefix in front of VSL tag name to unmask/mask individual VSL messages. See <a href="/docs/linux/man/7-vsl/">vsl</a>(7) for possible values.</p> <h3>vsl_reclen</h3> <ul> <li>Units: bytes</li> <li>Default: 255b</li> <li>Minimum: 16b</li> <li>Maximum: vsl_buffer - 12 bytes</li>
</ul>
<p>Maximum number of bytes in SHM log record.</p> <h3>vsl_space</h3> <ul> <li>Units: bytes</li> <li>Default: 80M</li> <li>Minimum: 1M</li> <li>Maximum: 4G</li> <li>Flags: must_restart</li>
</ul>
<p>The amount of space to allocate for the VSL fifo buffer in the VSM memory segment. If you make this too small, varnish{ncsa|log} etc will not be able to keep up. Making it too large just costs memory resources.</p> <h3>vsm_free_cooldown</h3> <ul> <li>Units: seconds</li> <li>Default: 60.000</li> <li>Minimum: 10.000</li> <li>Maximum: 600.000</li>
</ul>
<p>How long VSM memory is kept warm after a deallocation (granularity approximately 2 seconds).</p> <h3>workspace_backend</h3> <ul> <li>Units: bytes</li> <li>Default: 96k</li> <li>Minimum: 1k</li> <li>Flags: delayed</li>
</ul>
<p>Bytes of HTTP protocol workspace for backend HTTP req/resp. If larger than 4k, use a multiple of 4k for VM efficiency.</p> <h3>workspace_client</h3> <ul> <li>Units: bytes</li> <li>Default: 96k</li> <li>Minimum: 9k</li> <li>Flags: delayed</li>
</ul>
<p>Bytes of HTTP protocol workspace for clients HTTP req/resp. Use a multiple of 4k for VM efficiency. For HTTP/2 compliance this must be at least 20k, in order to receive fullsize (=16k) frames from the client. That usually happens only in POST/PUT bodies. For other traffic-patterns smaller values work just fine.</p> <h3>workspace_session</h3> <ul> <li>Units: bytes</li> <li>Default: 0.75k</li> <li>Minimum: 384b</li> <li>Flags: delayed</li>
</ul>
<p>Allocation size for session structure and workspace. The workspace is primarily used for TCP connection addresses. If larger than 4k, use a multiple of 4k for VM efficiency.</p> <h3>workspace_thread</h3> <ul> <li>Units: bytes</li> <li>Default: 2k</li> <li>Minimum: 0.25k</li> <li>Maximum: 8k</li> <li>Flags: delayed</li>
</ul>
<p>Bytes of auxiliary workspace per thread. This workspace is used for certain temporary data structures during the operation of a worker thread. One use is for the IO-vectors used during delivery. Setting this parameter too low may increase the number of writev() syscalls, setting it too high just wastes space. ~0.1k + UIO_MAXIOV * sizeof(struct iovec) (typically = ~16k for 64bit) is considered the maximum sensible value under any known circumstances (excluding exotic vmod use).</p> <h2>EXIT CODES</h2>
<p>Varnish and bundled tools will, in most cases, exit with one of the following codes</p> <ul> <li><i>0</i> OK</li> <li><i>1</i> Some error which could be system-dependent and/or transient</li> <li><i>2</i> Serious configuration / parameter error - retrying with the same configuration / parameters is most likely useless</li>
</ul><p>The <i>varnishd</i> master process may also OR its exit code</p> <ul> <li>with <i>0x20</i> when the <i>varnishd</i> child process died,</li> <li>with <i>0x40</i> when the <i>varnishd</i> child process was terminated by a signal and</li> <li>with <i>0x80</i> when a core was dumped.</li>
</ul><h2>SEE ALSO</h2> <ul> <li><i><a href="/docs/linux/man/1-varnishlog/">varnishlog</a>(1)</i></li> <li><i><a href="/docs/linux/man/1-varnishhist/">varnishhist</a>(1)</i></li> <li><i><a href="/docs/linux/man/1-varnishncsa/">varnishncsa</a>(1)</i></li> <li><i><a href="/docs/linux/man/1-varnishstat/">varnishstat</a>(1)</i></li> <li><i><a href="/docs/linux/man/1-varnishtop/">varnishtop</a>(1)</i></li> <li><i><a href="/docs/linux/man/7-varnish-cli/">varnish-cli</a>(7)</i></li> <li><i><a href="/docs/linux/man/7-vcl/">vcl</a>(7)</i></li>
</ul><h2>HISTORY</h2>
<p>The <i>varnishd</i> daemon was developed by Poul-Henning Kamp in cooperation with Verdens Gang AS and Varnish Software.</p>
<p>This manual page was written by Dag-Erling Smørgrav with updates by Stig Sandbeck Mathisen &lt;&lt;ssm@debian.org&gt;&gt;, Nils Goroll and others.</p> <h2>COPYRIGHT</h2>
<p>This document is licensed under the same licence as Varnish itself. See LICENCE for details.</p> <dl> 
<dt>•</dt> 
<dd>Copyright (c) 2007-2015 Varnish Software AS</dd>
</dl>
