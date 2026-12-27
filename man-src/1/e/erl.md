---
title: "erl(1)"
name: "erl"
section: "1"
letter: "e"
url: "/docs/linux/man/1-erl/"
description: "erl – Start the Erlang runtime system"
---

<p>erl – Start the Erlang runtime system</p> <h2>DESCRIPTION</h2>
<p>The <i>erl</i> program starts an Erlang runtime system. The exact details (for example, whether <i>erl</i> is a script or a program and which other programs it calls) are system-dependent.</p>

<p><b>NOTE: </b>If you are using Erlang/OTP 25 or earlier on Windows and want to start an Erlang system with full shell support, you should use <i>werl.exe</i>. See the Erlang/OTP 25 documentation for details on how to do that.</p>

 <h3>erl &lt;arguments&gt;</h3>
<p>Starts an Erlang runtime system.</p>

<p>The arguments can be divided into <i>emulator flags</i>, <i>flags</i>, and <i>plain arguments</i>:</p>

<p>•Any argument starting with character <i>+</i> is interpreted as an emulator flag.</p>
<p>As indicated by the name, emulator flags control the behavior of the emulator.</p>
 

<p>•Any argument starting with character <i>-</i> (hyphen) is interpreted as a flag, which is to be passed to the Erlang part of the runtime system, more specifically to the <i>init</i> system process, see <i>init</i>.</p>
<p>The <i>init</i> process itself interprets some of these flags, the <i>init flags</i>. It also stores any remaining flags, the <i>user flags</i>. The latter can be retrieved by calling <i>init:get_argument/1</i>.</p>

<p>A small number of &quot;-&quot; flags exist, which now actually are emulator flags, see the description below.</p>
 

<p>•Plain arguments are not interpreted in any way. They are also stored by the <i>init</i> process and can be retrieved by calling <i>init:get_plain_arguments/0</i>. Plain arguments can occur before the first flag, or after a <i>--</i> flag. Also, the <i>-extra</i> flag causes everything that follows to become plain arguments.</p> 
<p><i>Examples:</i></p>

<dl> 
 
<dd> <pre>% erl +W w -sname arnie +S 2 -s my_init -extra +bertie
(arnie@host)1&gt; init:get_argument(sname).
{ok,[[&quot;arnie&quot;]]}
(arnie@host)2&gt; init:get_plain_arguments().
[&quot;+bertie&quot;]
    </pre>  </dd>
</dl>
<p>Here <i>+W w</i> and <i>+S 2</i> are emulator flags. <i>-s my_init</i> is an init flag, interpreted by <i>init</i>. <i>-sname arnie</i> is a user flag, stored by <i>init</i>. It is read by Kernel and causes the Erlang runtime system to become distributed. Finally, everything after <i>-extra</i> (that is, <i>+bertie</i>) is considered as plain arguments.</p>

<dl> 
 
<dd> <pre>% erl -myflag 1
1&gt; init:get_argument(myflag).
{ok,[[&quot;1&quot;]]}
2&gt; init:get_plain_arguments().
[]
    </pre>  </dd>
</dl>
<p>Here the user flag <i>-myflag 1</i> is passed to and stored by the <i>init</i> process. It is a user-defined flag, presumably used by some user-defined application.</p>
 <h3>Flags</h3>
<p>In the following list, init flags are marked &quot;(init flag)&quot;. Unless otherwise specified, all other flags are user flags, for which the values can be retrieved by calling <i>init:get_argument/1</i>. Notice that the list of user flags is not exhaustive, there can be more application-specific flags that instead are described in the corresponding application documentation.</p>
<p>-- (init flag)</p>
<p>Everything following <i>--</i> up to the next flag (<i>-flag</i> or <i>+flag</i>) is considered plain arguments and can be retrieved using <i>init:get_plain_arguments/0</i>.</p> <p>-Application Par Val</p>
<p>Sets the application configuration parameter <i>Par</i> to the value <i>Val</i> for the application <i>Application</i>; see <i>app(4)</i> and <i>application</i>.</p> <p>-args_file FileName</p>
<p>Command-line arguments are read from the file <i>FileName</i>. The arguments read from the file replace flag '<i>-args_file FileName</i>' on the resulting command line.</p><p>The file <i>FileName</i> is to be a plain text file and can contain comments and command-line arguments. A comment begins with a <i>#</i> character and continues until the next end of line character. Backslash (\) is used as quoting character. All command-line arguments accepted by <i>erl</i> are allowed, also flag <i>-args_file FileName</i>. Be careful not to cause circular dependencies between files containing flag <i>-args_file</i>, though.</p>

<p>The flag <i>-extra</i> is treated in special way. Its scope ends at the end of the file. Arguments following an <i>-extra</i> flag are moved on the command line into the <i>-extra</i> section, that is, the end of the command line following after an <i>-extra</i> flag.</p>

 <p>-async_shell_start</p>
<p>The initial Erlang shell does not read user input until the system boot procedure has been completed (Erlang/OTP 5.4 and later). This flag disables the start synchronization feature and lets the shell start in parallel with the rest of the system.</p>
 <p>-boot File</p>
<p>Specifies the name of the boot file, <i>File.boot</i>, which is used to start the system; see <i>init</i>. Unless <i>File</i> contains an absolute path, the system searches for <i>File.boot</i> in the current and <i>$ROOT/bin</i> directories.</p><p>Defaults to <i>$ROOT/bin/start.boot</i>.</p>

 <p>-boot_var Var Dir</p>
<p>If the boot script contains a path variable <i>Var</i> other than <i>$ROOT</i>, this variable is expanded to <i>Dir</i>. Used when applications are installed in another directory than <i>$ROOT/lib</i>; see <i>systools:make_script/1,2</i> in SASL.</p> <p>-code_path_cache</p>
<p>Enables the code path cache of the code server; see <i>code</i>.</p> <p>-compile Mod1 Mod2 ...</p>
<p>Compiles the specified modules and then terminates (with non-zero exit code if the compilation of some file did not succeed). Implies <i>-noinput</i>.</p><p>Not recommended; use <i>erlc</i> instead.</p>

 <p>-config Config [Config ...]</p>
<p>Specifies the name of one or more configuration files, <i>Config.config</i>, which is used to configure applications; see <i>app(4)</i> and <i>application</i>. See the documentation for the configuration file format for a description of the configuration format and the order in which configuration parameters are read.</p> <p>-configfd FD [FD ...]</p>
<p>Specifies the name of one or more file descriptors (called configuration file descriptors from here on) with configuration data for applications; see <i>app(4)</i> and <i>application</i>. See the documentation for the configuration file format for a description of the configuration format and the order in which configuration parameters are read.</p><p>A configuration file descriptor will be read until its end and will then be closed.</p>

<p>The content of a configuration file descriptor is stored so that it can be reused when <i>init:restart/0</i> or <i>init:restart/1</i> is called.</p>

<p>The parameter <i>-configfd 0</i> implies <i>-noinput</i>.</p>

<p><b>NOTE: </b>It is not recommended to use file descriptors 1 (standard output), and 2 (standard error) together with <i>-configfd</i> as these file descriptors are typically used to print information to the console the program is running in.</p>

<p>Examples (Unix shell):</p>

<dl> 
 
<dd> <pre>$ erl \
-noshell \
-configfd 3 \
-eval \
&lt;(echo '[{kernel, [{logger_level, warning}]}].')
{ok,warning}
    </pre>  </dd> 
 
<dd> <pre>$ echo '[{kernel, [{logger_level, warning}]}].' &gt; test1.config
$ echo '[{kernel, [{logger_level, error}]}].' &gt; test2.config
$ erl \
-noshell \
-configfd 3 \
-configfd 4 \
-eval \
3&lt; test1.config 4&lt; test2.config
{ok,error}
    </pre>   </dd>
</dl> <p>-connect_all false</p>
<p>This flag is deprecated and has been replaced by the <i>kernel</i> application parameter <i>connect_all</i>.</p> <p>-cookie Cookie</p>
<p>Obsolete flag without any effect and common misspelling for <i>-setcookie</i>. Use <i>-setcookie</i> instead.</p> <p>-detached</p>
<p>Starts the Erlang runtime system detached from the system console. Useful for running daemons and backgrounds processes. Implies <i>-noinput</i>.</p> <p>-disable-feature feature</p>
<p>Disables the feature <i>feature</i> in the runtime system. The special feature <i>all</i> can be used to disable all non permanent features.</p> <p>-dist_listen true|false</p>
<p>Specifies whether this node should be listening for incoming distribution connections or not. By default a node will listen for incoming connections. Setting this option to <i>false</i> implies <i>-hidden</i>.</p> <p>-emu_args</p>
<p>Useful for debugging. Prints the arguments sent to the emulator.</p>
 <p>-emu_flavor emu|jit|smp</p>
<p>Start an emulator of a different flavor. Normally only one flavor is available, more can be added by building specific flavors. The currently available flavors are: <i>emu</i> and <i>jit</i>. The <i>smp</i> flavor is an alias for the current default flavor. You can combine this flag with <i>--emu_type</i>. You can get the current flavor at run-time using <i>erlang:system_info(emu_flavor)</i>. (The emulator with this flavor must be built. You can build a specific flavor by doing <i>make FLAVOR=$FLAVOR</i> in the Erlang/OTP source repository.)</p> <p>-emu_type Type</p>
<p>Start an emulator of a different type. For example, to start the lock-counter emulator, use <i>-emu_type lcnt</i>. You can get the current type at run-time using <i>erlang:system_info(build_type)</i>. (The emulator of this type must already be built. Use the <i>configure</i> option <i>--enable-lock-counter</i> to build the lock-counter emulator.)</p> <p>-enable-feature feature</p>
<p>Enables the feature <i>feature</i> in the runtime system. The special feature <i>all</i> can be used to enable all features.</p> <p>-env Variable Value</p>
<p>Sets the host OS environment variable <i>Variable</i> to the value <i>Value</i> for the Erlang runtime system. Example:</p><dl> 
 
<dd> <pre>% erl -env DISPLAY gin:0
    </pre>  </dd>
</dl>
<p>In this example, an Erlang runtime system is started with environment variable <i>DISPLAY</i> set to <i>gin:0</i>.</p>

 <p>-epmd_module Module</p>
<p>This flag is deprecated and has been replaced by the <i>kernel</i> application parameter <i>epmd_module</i>.</p> <p>-erl_epmd_port Port</p>
<p>This flag is deprecated and has been replaced by the <i>kernel</i> application parameter <i>erl_epmd_node_listen_port</i>.</p> <p>-eval Expr (init flag)</p>
<p>Makes <i>init</i> evaluate the expression <i>Expr</i>; see <i>init</i>.</p> <p>-extra (init flag)</p>
<p>Everything following <i>-extra</i> is considered plain arguments and can be retrieved using <i>init:get_plain_arguments/0</i>.</p> <p>-heart</p>
<p>Starts heartbeat monitoring of the Erlang runtime system; see <i>heart</i>.</p> <p>-hidden</p>
<p>Starts the Erlang runtime system as a hidden node, if it is run as a distributed node. Hidden nodes always establish hidden connections to all other nodes except for nodes in the same global group. Hidden connections are not published on any of the connected nodes, that is, none of the connected nodes are part of the result from <i>nodes/0</i> on the other node. See also hidden global groups; <i>global_group</i>.</p> <p>-hosts Hosts</p>
<p>Specifies the IP addresses for the hosts on which Erlang boot servers are running, see <i>erl_boot_server</i>. This flag is mandatory if flag <i>-loader inet</i> is present.</p><p>The IP addresses must be specified in the standard form (four decimal numbers separated by periods, for example, <i>&quot;150.236.20.74&quot;</i>). Hosts names are not acceptable, but a broadcast address (preferably limited to the local network) is.</p>

 <p>-id Id</p>
<p>Specifies the identity of the Erlang runtime system. If it is run as a distributed node, <i>Id</i> must be identical to the name supplied together with flag <i>-sname</i> or <i>-name</i>.</p> <p>-init_debug</p>
<p>Makes <i>init</i> write some debug information while interpreting the boot script.</p> <p>-instr (emulator flag)</p>
<p>Selects an instrumented Erlang runtime system (virtual machine) to run, instead of the ordinary one. When running an instrumented runtime system, some resource usage data can be obtained and analyzed using the <i>instrument</i> module. Functionally, it behaves exactly like an ordinary Erlang runtime system.</p> <p>-loader Loader</p>
<p>Specifies the method used by <i>erl_prim_loader</i> to load Erlang modules into the system; see <i>erl_prim_loader</i>. Two <i>Loader</i> methods are supported:</p>

<p>•<i>efile</i>, which means use the local file system, this is the default.</p> 

<p>•<i>inet</i>, which means use a boot server on another machine. The flags <i>-id</i>, <i>-hosts</i> and <i>-setcookie</i> must also be specified.</p> 
<p>If <i>Loader</i> is something else, the user-supplied <i>Loader</i> port program is started.</p>

 <p>-make</p>
<p>Makes the Erlang runtime system invoke <i>make:all()</i> in the current working directory and then terminate; see <i>make</i>. Implies <i>-noinput</i>.</p> <p>-man Module</p>
<p>Displays the manual page for the Erlang module <i>Module</i>. Only supported on Unix.</p> <p>-mode interactive | embedded</p>
<p>Modules are auto loaded when they are first referenced if the runtime system runs in <i>interactive</i> mode, which is the default. In <i>embedded</i> mode modules are not auto loaded. The latter is recommended when the boot script preloads all modules, as conventionally happens in OTP releases. See <i>code</i>.</p> <p>-name Name</p>
<p>Makes the Erlang runtime system into a distributed node. This flag invokes all network servers necessary for a node to become distributed; see <i>net_kernel</i>. It also ensures that <i>epmd</i> runs on the current host before Erlang is started (see <i>epmd(1)</i> and the <i>-start_epmd</i> option) and that a magic cookie has been set (see -setcookie).</p><p>The node name will be <i>Name@Host</i>, where <i>Host</i> is the fully qualified host name of the current host. For short names, use flag <i>-sname</i> instead.</p>

<p>If <i>Name</i> is set to <i></i><i>undefined</i> the node will be started in a special mode optimized to be the temporary client of another node. The node will then request a dynamic node name from the first node it connects to. Read more in Dynamic Node Name.</p>

<p><b>WARNING: </b>Starting a distributed node without also specifying <i>-proto_dist inet_tls</i> will expose the node to attacks that may give the attacker complete access to the node and in extension the cluster. When using un-secure distributed nodes, make sure that the network is configured to keep potential attackers out.</p>

 <p>-nocookie</p>
<p>Prevents the node from creating or using the magic cookie.</p>
<p>When this flag is used, the node will not read the <i>~/.erlang.cookie</i> file on startup.</p>

<p>The node's own cookie will remain &quot;undefined&quot; unless explicitly set later via <i>erlang:set_cookie/1</i> or <i>erlang:set_cookie/2</i>.</p>

<p>This effectively prevents the node from participating in a distributed Erlang cluster with nodes that require cookie authentication. It is primarily used for nodes that are intended to be isolated.</p>

 <p>-no_epmd</p>
<p>Specifies that the distributed node does not need epmd at all.</p>
<p>This option ensures that the Erlang runtime system does not start epmd and does not start the <i>erl_epmd</i> process for distribution either.</p>

<p>This option only works if Erlang is started as a distributed node with the -proto_dist option using an alternative protocol for Erlang distribution which does not rely on epmd for node registration and discovery. For more information, see How to implement an Alternative Carrier for the Erlang Distribution.</p>

 <p>-noinput</p>
<p>Ensures that the Erlang runtime system never tries to read any input. Implies <i>-noshell</i>.</p> <p>-noshell</p>
<p>Starts an Erlang runtime system with no shell. This flag makes it possible to have the Erlang runtime system as a component in a series of Unix pipes.</p>
 <p>-nostick</p>
<p>Disables the sticky directory facility of the Erlang code server; see <i>code</i>.</p> <p>-oldshell</p>
<p>Invokes the old Erlang shell from Erlang/OTP 3.3. The old shell can still be used.</p>
 <p>-pa Dir1 Dir2 ...</p>
<p>Adds the specified directories to the beginning of the code path, similar to <i>code:add_pathsa/1</i>. Note that the order of the given directories will be reversed in the resulting path.</p><p>As an alternative to <i>-pa</i>, if several directories are to be prepended to the code path and the directories have a common parent directory, that parent directory can be specified in environment variable <i>ERL_LIBS</i>; see <i>code</i>.</p>

 <p>-pz Dir1 Dir2 ...</p>
<p>Adds the specified directories to the end of the code path, similar to <i>code:add_pathsz/1</i>; see <i>code</i>.</p> <p>-path Dir1 Dir2 ...</p>
<p>Replaces the path specified in the boot script; see <i>script(4)</i>.</p> <p>-proto_dist Proto</p>
<p>Specifies a protocol for Erlang distribution:</p><p>inet_tcp</p>
<p>TCP over IPv4 (the default)</p>
 <p>inet_tls</p>
<p>Distribution over TLS/SSL, See the Using SSL for Erlang Distribution User's Guide for details on how to setup a secure distributed node.</p>
 <p>inet6_tcp</p>
<p>TCP over IPv6</p>
 
<p>For example, to start up IPv6 distributed nodes:</p>

<dl> 
 
<dd> <pre>% erl -name test@ipv6node.example.com -proto_dist inet6_tcp
    </pre>   </dd>
</dl> <p>-remsh Node</p>
<p>Starts Erlang with a remote shell connected to <i>Node</i>.</p><p>If no <i>-name</i> or <i>-sname</i> is given the node will be started using <i>-sname undefined</i>. If <i>Node</i> does not contain a hostname, one is automatically taken from <i>-name</i> or <i>-sname</i></p>

<p><b>NOTE: </b>Before OTP-23 the user <i>needed</i> to supply a valid <i>-sname</i> or <i>-name</i> for <i>-remsh</i> to work. This is still the case if the target node is not running OTP-23 or later.</p>

<p><b>NOTE: </b>The connecting node needs to have a proper shell with terminal emulation. This means that UNIX users must use an Erlang compiled with terminal capabilities and before Erlang/OTP 25 Windows users must use <i>werl</i>.</p>

 <p>-rsh Program</p>
<p>Specifies an alternative to <i>ssh</i> for starting a slave node on a remote host; see <i>slave</i>.</p> <p>-S Mod [Func [Arg1, Arg2, ...]] (init flag)</p>
<p>Makes <i>init</i> call the specified function. <i>Func</i> defaults to <i>start</i>. The function is assumed to be of arity 1, taking the list <i>[Arg1,Arg2,...]</i> as argument, or an empty list if no arguments are passed. All further arguments occurring after this option are passed to the specified function as strings. Implies <i>-noshell</i>. See <i>init</i>.</p> <p>-run Mod [Func [Arg1, Arg2, ...]] (init flag)</p>
<p>Makes <i>init</i> call the specified function. <i>Func</i> defaults to <i>start</i>. If no arguments are provided, the function is assumed to be of arity 0. Otherwise it is assumed to be of arity 1, taking the list <i>[Arg1,Arg2,...]</i> as argument. All arguments are passed as strings. See <i>init</i>.</p> <p>-s Mod [Func [Arg1, Arg2, ...]] (init flag)</p>
<p>Makes <i>init</i> call the specified function. <i>Func</i> defaults to <i>start</i>. If no arguments are provided, the function is assumed to be of arity 0. Otherwise it is assumed to be of arity 1, taking the list <i>[Arg1,Arg2,...]</i> as argument. All arguments are passed as atoms. See <i>init</i>.</p> <p>-setcookie Cookie</p>
<p>Sets the magic cookie of the node to <i>Cookie</i>; see <i>erlang:set_cookie/1</i>. See see section Distributed Erlang in the Erlang Reference Manual for more details.</p> <p>-setcookie Node Cookie</p>
<p>Sets the magic cookie for <i>Node</i> to <i>Cookie</i>; see <i>erlang:set_cookie/2</i>.</p> <p>-shutdown_time Time</p>
<p>Specifies how long time (in milliseconds) the <i>init</i> process is allowed to spend shutting down Erlang applications in the system. If <i>Time</i> milliseconds have elapsed, all processes still existing are killed. Defaults to <i>infinity</i>.</p> <p>-sname Name</p>
<p>Makes the Erlang runtime system into a distributed node, similar to <i>-name</i>, but the host name portion of the node name <i>Name@Host</i> will be the short name, not fully qualified.</p><p>This is sometimes the only way to run distributed Erlang if the Domain Name System (DNS) is not running. No communication can exist between nodes running with flag <i>-sname</i> and those running with flag <i>-name</i>, as node names must be unique in distributed Erlang systems.</p>

<p>If <i>Name</i> is set to <i></i><i>undefined</i> the node will be started in a special mode optimized to be the temporary client of another node. The node will then request a dynamic node name from the first node it connects to. Read more in Dynamic Node Name.</p>

<p><b>WARNING: </b>Starting a distributed node without also specifying <i>-proto_dist inet_tls</i> will expose the node to attacks that may give the attacker complete access to the node and in extension the cluster. When using un-secure distributed nodes, make sure that the network is configured to keep potential attackers out.</p>

 <p>-start_epmd true | false</p>
<p>Specifies whether Erlang should start epmd on startup. By default this is <i>true</i>, but if you prefer to start epmd manually, set this to <i>false</i>.</p><p>This only applies if Erlang is started as a distributed node, i.e. if <i>-name</i> or <i>-sname</i> is specified. Otherwise, epmd is not started even if <i>-start_epmd true</i> is given.</p>

<p>Note that a distributed node will fail to start if epmd is not running.</p>

 <p>-version (emulator flag)</p>
<p>Makes the emulator print its version number. The same as <i>erl +V</i>.</p>  <h3>Emulator Flags</h3>
<p><i>erl</i> invokes the code for the Erlang emulator (virtual machine), which supports the following flags. The flags are read from left to right and later flags override the behavior of earlier flags.</p>
<p>+a size</p>
<p>Suggested stack size, in kilowords, for threads in the async thread pool. Valid range is 16-8192 kilowords. The default suggested stack size is 16 kilowords, that is, 64 kilobyte on 32-bit architectures. This small default size has been chosen because the number of async threads can be large. The default size is enough for drivers delivered with Erlang/OTP, but might not be large enough for other dynamically linked-in drivers that use the <i>driver_async()</i> functionality. Notice that the value passed is only a suggestion, and it can even be ignored on some platforms.</p> <p>+A size</p>
<p>Sets the number of threads in async thread pool. Valid range is 1-1024. The async thread pool is used by linked-in drivers to handle work that may take a very long time. Since OTP 21, the default Erlang/OTP distribution includes few linked-in drivers that use the async thread pool. Most of them have been migrated to dirty IO schedulers. Defaults to 1.</p>
 <p>+B [c | d | i]</p>
<p>Option <i>c</i> makes <i>Ctrl-C</i> interrupt the current shell instead of invoking the emulator break handler. Option <i>d</i> (same as specifying <i>+B</i> without an extra option) disables the break handler. Option <i>i</i> makes the emulator ignore any break signal.</p><p>If option <i>c</i> is used with <i>oldshell</i> on Unix, <i>Ctrl-C</i> will restart the shell process rather than interrupt it.</p>

 <p>+c true | false</p>
<p>Enables or disables time correction:</p><p>true</p>
<p>Enables time correction. This is the default if time correction is supported on the specific platform.</p>
 <p>false</p>
<p>Disables time correction.</p>
 
<p>For backward compatibility, the boolean value can be omitted. This is interpreted as <i>+c false</i>.</p>

 <p>+C no_time_warp | single_time_warp | multi_time_warp</p>
<p>Sets time warp mode:</p><p>no_time_warp</p>
<p>No time warp mode</p>
 <p>single_time_warp</p>
<p>Single time warp mode</p>
 <p>multi_time_warp</p>
<p>Multi-time warp mode (the default since Erlang/OTP 26.0)</p>
 
 <p>+d</p>
<p>If the emulator detects an internal error (or runs out of memory), it, by default, generates both a crash dump and a core dump. The core dump is, however, not very useful as the content of process heaps is destroyed by the crash dump generation.</p>
<p>Option <i>+d</i> instructs the emulator to produce only a core dump and no crash dump if an internal error is detected.</p>

<p>Calling <i>erlang:halt/1</i> with a string argument still produces a crash dump. On Unix systems, sending an emulator process a <i>SIGUSR1</i> signal also forces a crash dump.</p>

 <p>+dcg DecentralizedCounterGroupsLimit</p>
<p>Limits the number of decentralized counter groups used by decentralized counters optimized for update operations in the Erlang runtime system. By default, the limit is 256.</p>
<p>When the number of schedulers is less than or equal to the limit, each scheduler has its own group. When the number of schedulers is larger than the groups limit, schedulers share groups. Shared groups degrade the performance for updating counters while many reader groups degrade the performance for reading counters. So, the limit is a tradeoff between performance for update operations and performance for read operations. Each group consumes 64 bytes in each counter.</p>

<p>Note that a runtime system using decentralized counter groups benefits from binding schedulers to logical processors, as the groups are distributed better between schedulers with this option.</p>

<p>This option only affects decentralized counters used for the counters that are keeping track of the memory consumption and the number of terms in ETS tables of type ordered_set with the write_concurrency option activated.</p>

 <p>+e Number</p>
<p>Sets the maximum number of ETS tables. This limit is partially obsolete.</p>
 <p>+ec</p>
<p>Forces option <i>compressed</i> on all ETS tables. Only intended for test and evaluation.</p> <p>+fnl</p>
<p>The virtual machine works with filenames as if they are encoded using the ISO Latin-1 encoding, disallowing Unicode characters with code points &gt; 255.</p>
<p>For more information about Unicode filenames, see section Unicode Filenames in the STDLIB User's Guide. Notice that this value also applies to command-line parameters and environment variables (see section Unicode in Environment and Parameters in the STDLIB User's Guide).</p>

 <p>+fnu[{w|i|e}]</p>
<p>The virtual machine works with filenames as if they are encoded using UTF-8 (or some other system-specific Unicode encoding). This is the default on operating systems that enforce Unicode encoding, that is, Windows MacOS X and Android.</p>
<p>The <i>+fnu</i> switch can be followed by <i>w</i>, <i>i</i>, or <i>e</i> to control how wrongly encoded filenames are to be reported:</p>

<p>•<i>w</i> means that a warning is sent to the <i>error_logger</i> whenever a wrongly encoded filename is &quot;skipped&quot; in directory listings. This is the default.</p> 

<p>•<i>i</i> means that those wrongly encoded filenames are silently ignored.</p> 

<p>•<i>e</i> means that the API function returns an error whenever a wrongly encoded filename (or directory name) is encountered.</p> 
<p>Notice that <i>file:read_link/1</i> always returns an error if the link points to an invalid filename.</p>

<p>For more information about Unicode filenames, see section Unicode Filenames in the STDLIB User's Guide. Notice that this value also applies to command-line parameters and environment variables (see section Unicode in Environment and Parameters in the STDLIB User's Guide).</p>

 <p>+fna[{w|i|e}]</p>
<p>Selection between <i>+fnl</i> and <i>+fnu</i> is done based on the current locale settings in the OS. This means that if you have set your terminal for UTF-8 encoding, the filesystem is expected to use the same encoding for filenames. This is the default on all operating systems, except Android, MacOS X and Windows.</p><p>The <i>+fna</i> switch can be followed by <i>w</i>, <i>i</i>, or <i>e</i>. This has effect if the locale settings cause the behavior of <i>+fnu</i> to be selected; see the description of <i>+fnu</i> above. If the locale settings cause the behavior of <i>+fnl</i> to be selected, then <i>w</i>, <i>i</i>, or <i>e</i> have no effect.</p>

<p>For more information about Unicode filenames, see section Unicode Filenames in the STDLIB User's Guide. Notice that this value also applies to command-line parameters and environment variables (see section Unicode in Environment and Parameters in the STDLIB User's Guide).</p>

 <p>+hms Size</p>
<p>Sets the default heap size of processes to the size <i>Size</i> words.</p> <p>+hmbs Size</p>
<p>Sets the default binary virtual heap size of processes to the size <i>Size</i> words.</p> <p>+hmax Size</p>
<p>Sets the default maximum heap size of processes to the size <i>Size</i> words. Defaults to <i>0</i>, which means that no maximum heap size is used. For more information, see <i>process_flag(max_heap_size, MaxHeapSize)</i>.</p> <p>+hmaxel true|false</p>
<p>Sets whether to send an error logger message or not for processes reaching the maximum heap size. Defaults to <i>true</i>. For more information, see <i>process_flag(max_heap_size, MaxHeapSize)</i>.</p> <p>+hmaxib true|false</p>
<p>Sets whether to include the size of shared off-heap binaries in the sum compared against the maximum heap size. Defaults to <i>false</i>. For more information, see <i>process_flag(max_heap_size, MaxHeapSize)</i>.</p> <p>+hmaxk true|false</p>
<p>Sets whether to kill processes reaching the maximum heap size or not. Default to <i>true</i>. For more information, see <i>process_flag(max_heap_size, MaxHeapSize)</i>.</p> <p>+hpds Size</p>
<p>Sets the initial process dictionary size of processes to the size <i>Size</i>.</p> <p>+hmqd off_heap|on_heap</p>
<p>Sets the default value of the <i>message_queue_data</i> process flag. Defaults to <i>on_heap</i>. If <i>+hmqd</i> is not passed, <i>on_heap</i> will be the default. For more information, see <i>process_flag(message_queue_data, MQD)</i>.</p> <p>+IOp PollSets</p>
<p>Sets the number of IO pollsets to use when polling for I/O. This option is only used on platforms that support concurrent updates of a pollset, otherwise the same number of pollsets are used as IO poll threads. The default is 1.</p>
 <p>+IOt PollThreads</p>
<p>Sets the number of IO poll threads to use when polling for I/O. The maximum number of poll threads allowed is 1024. The default is 1.</p>
<p>A good way to check if more IO poll threads are needed is to use microstate accounting and see what the load of the IO poll thread is. If it is high it could be a good idea to add more threads.</p>

 <p>+IOPp PollSetsPercentage</p>
<p>Similar to <i>+IOp</i> but uses percentages to set the number of IO pollsets to create, based on the number of poll threads configured. If both <i>+IOPp</i> and <i>+IOp</i> are used, <i>+IOPp</i> is ignored.</p> <p>+IOPt PollThreadsPercentage</p>
<p>Similar to <i>+IOt</i> but uses percentages to set the number of IO poll threads to create, based on the number of schedulers configured. If both <i>+IOPt</i> and <i>+IOt</i> are used, <i>+IOPt</i> is ignored.</p> <p>+IOs true|false</p>
<p>Enable or disable scheduler thread poll optimization. Default is <i>true</i>.</p><p>If enabled, file descriptors that are frequently read may be moved to a special pollset used by scheduler threads. The objective is to reduce the number of system calls and thereby CPU load, but it can in some cases increase scheduling latency for individual file descriptor input events.</p>

 

<p>•<b></b><i>+JPcover true|false|function|function_counters|line|line_counters</i></p>
<p>Enables or disables support for coverage when running with the JIT. Defaults to false.</p>
<p>function</p>
<p>All modules that are loaded will be instrumented to keep track of which functions are executed. Information about which functions that have been executed can be retrieved by calling <i>code:get_coverage(function, Module)</i>.</p> <p>function_counters</p>
<p>All modules that are loaded will be instrumented to count how many times each function is executed. Information about how many times each function has been executed can be retrieved by calling <i>code:get_coverage(function, Module)</i>.</p> <p>line</p>
<p>When modules that have been compiled with the <i>line_coverage</i> option are loaded, they will be instrumented to keep track of which lines have been executed. Information about which lines have been executed can be retrieved by calling <i>code:get_coverage(line, Module)</i>, and information about which functions that have been executed can be retrieved by calling <i>code:get_coverage(function, Module)</i>.</p> <p>line_counters</p>
<p>When modules that have been compiled with the <i>line_coverage</i> option are loaded, they will be instrumented to count the number of times each line is executed. Information about how many times each line has been executed can be retrieved by calling <i>code:get_coverage(line, Module)</i>, and information about which functions that have been executed can be retrieved by calling <i>code:get_coverage(function, Module)</i> (note that in this mode, counters for the number of times each function has been executed <b>cannot</b> be retrieved).</p> <p>true</p>
<p>Same as <i>line_counters</i>.</p> <p>false</p>
<p>Disables coverage.</p>
 
<p>Since: OTP 27.0</p>
 <p>+JPperf true|false|dump|map|fp|no_fp</p>
<p>Enables or disables support for the <i>perf</i> profiler when running with the JIT on Linux. Defaults to false.</p><p>This option can be combined multiple times to enable several options:</p>
<p>dump</p>
<p>Gives <i>perf</i> detailed line information, so that the <i>perf annotate</i> feature works.</p> <p>map</p>
<p>Gives <i>perf</i> a map over all module code, letting it translate machine code addresses to Erlang source code locations. This also enables frame pointers for Erlang code so that <i>perf</i> can walk the call stacks of Erlang processes, which costs one extra word per stack frame.</p> <p>fp</p>
<p>Enables frame pointers independently of the <i>map</i> option.</p> <p>no_fp</p>
<p>Disables the frame pointers added by the <i>map</i> option.</p> <p>true</p>
<p>Enables <i>map</i> and <i>dump</i>.</p> <p>false</p>
<p>Disables all other options.</p>
 
<p>For more details about how to run perf see the perf support section in the BeamAsm internal documentation.</p>

 <p>+JPperfdirectory &lt;directory&gt;</p>
<p>Set the directory used to store <i>perf</i> dump and map files when running with the JIT on Linux. Defaults to <i>/tmp</i>.</p> <p>+JMsingle true|false</p>
<p>Enables or disables the use of single-mapped RWX memory for JIT code.</p>
<p>The default is to map JIT:ed machine code into two regions sharing the same physical pages, where one region is executable but not writable, and the other writable but not executable. As some tools, such as QEMU user mode emulation, cannot deal with the dual mapping, this flags allows it to be disabled. This flag is automatically enabled by the <i>+JPperf</i> flag.</p>

<p>Since: OTP 26.0</p>

 <p>+L</p>
<p>Prevents loading information about source filenames and line numbers. This saves some memory, but exceptions do not contain information about the filenames and line numbers.</p>
 <p>+MFlag Value</p>
<p>Memory allocator-specific flags. For more information, see <i>erts_alloc(3)</i>.</p> <p>+pad true|false</p>
<p>The boolean value used with the <i>+pad</i> parameter determines the default value of the <i>async_dist</i> process flag of newly spawned processes.</p><p>By default, if no <i>+pad</i> command line option is passed, the <i>async_dist</i> flag will be set to <i>false</i>.</p>

<p>The value used in runtime can be inspected by calling <i>erlang:system_info(async_dist)</i>.</p>

<p>Since: OTP 25.3</p>

 <p> <br/> +pc Range</p>
<p>Sets the range of characters that the system considers printable in heuristic detection of strings. This typically affects the shell, debugger, and <i>io:format</i> functions (when <i>~tp</i> is used in the format string).</p><p>Two values are supported for <i>Range</i>:</p>
<p>latin1</p>
<p>The default. Only characters in the ISO Latin-1 range can be considered printable. This means that a character with a code point &gt; 255 is never considered printable and that lists containing such characters are displayed as lists of integers rather than text strings by tools.</p>
 <p>unicode</p>
<p>All printable Unicode characters are considered when determining if a list of integers is to be displayed in string syntax. This can give unexpected results if, for example, your font does not cover all Unicode characters.</p>
 
<p>See also <i>io:printable_range/0</i> in STDLIB.</p>

 <p> <br/> +P Number</p>
<p>Sets the maximum number of simultaneously existing processes for this system if a <i>Number</i> is passed as value. Valid range for <i>Number</i> is <i>[1024-134217727]</i>.</p><p><b>NOTE: </b>The actual maximum chosen may be much larger than the <i>Number</i> passed. Currently the runtime system often, but not always, chooses a value that is a power of 2. This might, however, be changed in the future. The actual value chosen can be checked by calling erlang:system_info(process_limit).</p>

<p>The default value is <i>1048576</i></p>

 <p> <br/> +Q Number</p>
<p>Sets the maximum number of simultaneously existing ports for this system if a Number is passed as value. Valid range for <i>Number</i> is <i>[1024-134217727]</i>.</p><p><b>NOTE: </b>The actual maximum chosen may be much larger than the actual <i>Number</i> passed. Currently the runtime system often, but not always, chooses a value that is a power of 2. This might, however, be changed in the future. The actual value chosen can be checked by calling <i>erlang:system_info(port_limit)</i>.</p>

<p>The default value used is normally <i>65536</i>. However, if the runtime system is able to determine maximum amount of file descriptors that it is allowed to open and this value is larger than <i>65536</i>, the chosen value will increased to a value larger or equal to the maximum amount of file descriptors that can be opened.</p>

<p>On Windows the default value is set to <i>8196</i> because the normal OS limitations are set higher than most machines can handle.</p>

 <p>+r</p>
<p>Forces ETS memory blocks to be moved on reallocation.</p>
 <p>+rg ReaderGroupsLimit</p>
<p>Limits the number of reader groups used by read/write locks optimized for read operations in the Erlang runtime system. By default the reader groups limit is 64.</p>
<p>When the number of schedulers is less than or equal to the reader groups limit, each scheduler has its own reader group. When the number of schedulers is larger than the reader groups limit, schedulers share reader groups. Shared reader groups degrade read lock and read unlock performance while many reader groups degrade write lock performance. So, the limit is a tradeoff between performance for read operations and performance for write operations. Each reader group consumes 64 byte in each read/write lock.</p>

<p>Notice that a runtime system using shared reader groups benefits from binding schedulers to logical processors, as the reader groups are distributed better between schedulers.</p>

 <p>+S Schedulers:SchedulerOnline</p>
<p>Sets the number of scheduler threads to create and scheduler threads to set online. The maximum for both values is 1024. If the Erlang runtime system is able to determine the number of logical processors configured and logical processors available, <i>Schedulers</i> defaults to logical processors configured, and <i>SchedulersOnline</i> defaults to logical processors available; otherwise the default values are 1. If the emulator detects that it is subject to a CPU quota, the default value for <i>SchedulersOnline</i> will be limited accordingly.</p><p><i>Schedulers</i> can be omitted if <i>:SchedulerOnline</i> is not and conversely. The number of schedulers online can be changed at runtime through <i>erlang:system_flag(schedulers_online, SchedulersOnline)</i>.</p>

<p>If <i>Schedulers</i> or <i>SchedulersOnline</i> is specified as a negative number, the value is subtracted from the default number of logical processors configured or logical processors available, respectively.</p>

<p>Specifying value <i>0</i> for <i>Schedulers</i> or <i>SchedulersOnline</i> resets the number of scheduler threads or scheduler threads online, respectively, to its default value.</p>

 <p>+SP SchedulersPercentage:SchedulersOnlinePercentage</p>
<p>Similar to <i>+S</i> but uses percentages to set the number of scheduler threads to create, based on logical processors configured, and scheduler threads to set online, based on logical processors available. Specified values must be &gt; 0. For example, <i>+SP 50:25</i> sets the number of scheduler threads to 50% of the logical processors configured, and the number of scheduler threads online to 25% of the logical processors available. <i>SchedulersPercentage</i> can be omitted if <i>:SchedulersOnlinePercentage</i> is not and conversely. The number of schedulers online can be changed at runtime through <i>erlang:system_flag(schedulers_online, SchedulersOnline)</i>.</p><p>This option interacts with <i>+S</i> settings. For example, on a system with 8 logical cores configured and 8 logical cores available, the combination of the options <i>+S 4:4 +SP 50:25</i> (in either order) results in 2 scheduler threads (50% of 4) and 1 scheduler thread online (25% of 4).</p>

 <p>+SDcpu DirtyCPUSchedulers:DirtyCPUSchedulersOnline</p>
<p>Sets the number of dirty CPU scheduler threads to create and dirty CPU scheduler threads to set online. The maximum for both values is 1024, and each value is further limited by the settings for normal schedulers:</p>

<p>•The number of dirty CPU scheduler threads created cannot exceed the number of normal scheduler threads created.</p> 

<p>•The number of dirty CPU scheduler threads online cannot exceed the number of normal scheduler threads online.</p> 
<p>For details, see <i>+S</i> and <i>+SP</i>. By default, the number of dirty CPU scheduler threads created equals the number of normal scheduler threads created, and the number of dirty CPU scheduler threads online equals the number of normal scheduler threads online. <i>DirtyCPUSchedulers</i> can be omitted if <i>:DirtyCPUSchedulersOnline</i> is not and conversely. The number of dirty CPU schedulers online can be changed at runtime through <i>erlang:system_flag(dirty_cpu_schedulers_online, DirtyCPUSchedulersOnline)</i>.</p>

<p>The amount of dirty CPU schedulers is limited by the amount of normal schedulers in order to limit the effect on processes executing on ordinary schedulers. If the amount of dirty CPU schedulers was allowed to be unlimited, dirty CPU bound jobs would potentially starve normal jobs.</p>

<p>Typical users of the dirty CPU schedulers are large garbage collections, json protocol encode/decoders written as nifs and matrix manipulation libraries.</p>

<p>You can use <i>msacc</i> in order to see the current load of the dirty CPU schedulers threads and adjust the number used accordingly.</p>

 <p>+SDPcpu DirtyCPUSchedulersPercentage:DirtyCPUSchedulersOnlinePercentage</p>
<p>Similar to <i>+SDcpu</i> but uses percentages to set the number of dirty CPU scheduler threads to create and the number of dirty CPU scheduler threads to set online. Specified values must be &gt; 0. For example, <i>+SDPcpu 50:25</i> sets the number of dirty CPU scheduler threads to 50% of the logical processors configured and the number of dirty CPU scheduler threads online to 25% of the logical processors available. <i>DirtyCPUSchedulersPercentage</i> can be omitted if <i>:DirtyCPUSchedulersOnlinePercentage</i> is not and conversely. The number of dirty CPU schedulers online can be changed at runtime through <i>erlang:system_flag(dirty_cpu_schedulers_online, DirtyCPUSchedulersOnline)</i>.</p><p>This option interacts with <i>+SDcpu</i> settings. For example, on a system with 8 logical cores configured and 8 logical cores available, the combination of the options <i>+SDcpu 4:4 +SDPcpu 50:25</i> (in either order) results in 2 dirty CPU scheduler threads (50% of 4) and 1 dirty CPU scheduler thread online (25% of 4).</p>

 <p>+SDio DirtyIOSchedulers</p>
<p>Sets the number of dirty I/O scheduler threads to create. Valid range is 1-1024. By default, the number of dirty I/O scheduler threads created is 10.</p>
<p>The amount of dirty IO schedulers is not limited by the amount of normal schedulers like the amount of dirty CPU schedulers. This since only I/O bound work is expected to execute on dirty I/O schedulers. If the user should schedule CPU bound jobs on dirty I/O schedulers, these jobs might starve ordinary jobs executing on ordinary schedulers.</p>

<p>Typical users of the dirty IO schedulers are reading and writing to files.</p>

<p>You can use <i>msacc</i> in order to see the current load of the dirty IO schedulers threads and adjust the number used accordingly.</p>

 <p>+sFlag Value</p>
<p>Scheduling specific flags.</p><p>+sbt BindType</p>
<p>Sets scheduler bind type.</p>
<p>Schedulers can also be bound using flag <i>+stbt</i>. The only difference between these two flags is how the following errors are handled:</p>

<p>•Binding of schedulers is not supported on the specific platform.</p> 

<p>•No available CPU topology. That is, the runtime system was not able to detect the CPU topology automatically, and no user-defined CPU topology was set.</p> 
<p>If any of these errors occur when <i>+sbt</i> has been passed, the runtime system prints an error message, and refuses to start. If any of these errors occur when <i>+stbt</i> has been passed, the runtime system silently ignores the error, and start up using unbound schedulers.</p>

<p>Valid <i>BindType</i>s:</p>
<p>u</p> <p><i>unbound</i> - Schedulers are not bound to logical processors, that is, the operating system decides where the scheduler threads execute, and when to migrate them. This is the default.</p>
 <p>ns</p> <p><i>no_spread</i> - Schedulers with close scheduler identifiers are bound as close as possible in hardware.</p>
 <p>ts</p> <p><i>thread_spread</i> - Thread refers to hardware threads (such as Intel's hyper-threads). Schedulers with low scheduler identifiers, are bound to the first hardware thread of each core, then schedulers with higher scheduler identifiers are bound to the second hardware thread of each core,and so on.</p>
 <p>ps</p> <p><i>processor_spread</i> - Schedulers are spread like <i>thread_spread</i>, but also over physical processor chips.</p>
 <p>s</p> <p><i>spread</i> - Schedulers are spread as much as possible.</p>
 <p>nnts</p> <p><i>no_node_thread_spread</i> - Like <i>thread_spread</i>, but if multiple Non-Uniform Memory Access (NUMA) nodes exist, schedulers are spread over one NUMA node at a time, that is, all logical processors of one NUMA node are bound to schedulers in sequence.</p>
 <p>nnps</p> <p><i>no_node_processor_spread</i> - Like <i>processor_spread</i>, but if multiple NUMA nodes exist, schedulers are spread over one NUMA node at a time, that is, all logical processors of one NUMA node are bound to schedulers in sequence.</p>
 <p>tnnps</p> <p><i>thread_no_node_processor_spread</i> - A combination of <i>thread_spread</i>, and <i>no_node_processor_spread</i>. Schedulers are spread over hardware threads across NUMA nodes, but schedulers are only spread over processors internally in one NUMA node at a time.</p>
 <p>db</p> <p><i>default_bind</i> - Binds schedulers the default way. Defaults to <i>thread_no_node_processor_spread</i> (which can change in the future).</p>
 
<p>Binding of schedulers is only supported on newer Linux, Solaris, FreeBSD, and Windows systems.</p>

<p>If no CPU topology is available when flag <i>+sbt</i> is processed and <i>BindType</i> is any other type than <i>u</i>, the runtime system fails to start. CPU topology can be defined using flag <i>+sct</i>. Notice that flag <i>+sct</i> can have to be passed before flag <i>+sbt</i> on the command line (if no CPU topology has been automatically detected).</p>

<p>The runtime system does by default <i>not</i> bind schedulers to logical processors.</p>

<p><b>NOTE: </b>If the Erlang runtime system is the only operating system process that binds threads to logical processors, this improves the performance of the runtime system. However, if other operating system processes (for example another Erlang runtime system) also bind threads to logical processors, there can be a performance penalty instead. This performance penalty can sometimes be severe. If so, you are advised not to bind the schedulers.</p>

<p>How schedulers are bound matters. For example, in situations when there are fewer running processes than schedulers online, the runtime system tries to migrate processes to schedulers with low scheduler identifiers. The more the schedulers are spread over the hardware, the more resources are available to the runtime system in such situations.</p>

<p><b>NOTE: </b>If a scheduler fails to bind, this is often silently ignored, as it is not always possible to verify valid logical processor identifiers. If an error is reported, it is reported to the <i>error_logger</i>. If you want to verify that the schedulers have bound as requested, call <i>erlang:system_info(scheduler_bindings)</i>.</p>

 <p>+sbwt none|very_short|short|medium|long|very_long</p>
<p>Sets scheduler busy wait threshold. Defaults to <i>medium</i>. The threshold determines how long schedulers are to busy wait when running out of work before going to sleep.</p><p><b>NOTE: </b>This flag can be removed or changed at any time without prior notice.</p>

 <p>+sbwtdcpu none|very_short|short|medium|long|very_long</p>
<p>As <i>+sbwt</i> but affects dirty CPU schedulers. Defaults to <i>short</i>.</p><p><b>NOTE: </b>This flag can be removed or changed at any time without prior notice.</p>

 <p>+sbwtdio none|very_short|short|medium|long|very_long</p>
<p>As <i>+sbwt</i> but affects dirty IO schedulers. Defaults to <i>short</i>.</p><p><b>NOTE: </b>This flag can be removed or changed at any time without prior notice.</p>

 <p>+scl true|false</p>
<p>Enables or disables scheduler compaction of load. By default scheduler compaction of load is enabled. When enabled, load balancing strives for a load distribution, which causes as many scheduler threads as possible to be fully loaded (that is, not run out of work). This is accomplished by migrating load (for example, runnable processes) into a smaller set of schedulers when schedulers frequently run out of work. When disabled, the frequency with which schedulers run out of work is not taken into account by the load balancing logic.</p>
<p><i>+scl false</i> is similar to <i>+sub true</i>, but <i>+sub true</i> also balances scheduler utilization between schedulers.</p>

 <p>+sct CpuTopology</p>
<p>Sets a user-defined CPU topology. The user-defined CPU topology overrides any automatically detected CPU topology. The CPU topology is used when binding schedulers to logical processors. This option must be before <i>+sbt</i> on the command-line.</p><dl> 
 
<dd> <pre>&lt;Id&gt; = integer(); when 0 =&lt; &lt;Id&gt; =&lt; 65535
&lt;IdRange&gt; = &lt;Id&gt;-&lt;Id&gt;
&lt;IdOrIdRange&gt; = &lt;Id&gt; | &lt;IdRange&gt;
&lt;IdList&gt; = &lt;IdOrIdRange&gt;,&lt;IdOrIdRange&gt; | &lt;IdOrIdRange&gt;
&lt;LogicalIds&gt; = L&lt;IdList&gt;
&lt;ThreadIds&gt; = T&lt;IdList&gt; | t&lt;IdList&gt;
&lt;CoreIds&gt; = C&lt;IdList&gt; | c&lt;IdList&gt;
&lt;ProcessorIds&gt; = P&lt;IdList&gt; | p&lt;IdList&gt;
&lt;NodeIds&gt; = N&lt;IdList&gt; | n&lt;IdList&gt;
&lt;IdDefs&gt; = &lt;LogicalIds&gt;&lt;ThreadIds&gt;&lt;CoreIds&gt;&lt;ProcessorIds&gt;&lt;NodeIds&gt; |
           &lt;LogicalIds&gt;&lt;ThreadIds&gt;&lt;CoreIds&gt;&lt;NodeIds&gt;&lt;ProcessorIds&gt;
CpuTopology = &lt;IdDefs&gt;:&lt;IdDefs&gt; | &lt;IdDefs&gt;
    </pre>  </dd>
</dl>
<p>Uppercase letters signify real identifiers and lowercase letters signify fake identifiers only used for description of the topology. Identifiers passed as real identifiers can be used by the runtime system when trying to access specific hardware; if they are incorrect the behavior is undefined. Faked logical CPU identifiers are not accepted, as there is no point in defining the CPU topology without real logical CPU identifiers. Thread, core, processor, and node identifiers can be omitted. If omitted, the thread ID defaults to <i>t0</i>, the core ID defaults to <i>c0</i>, the processor ID defaults to <i>p0</i>, and the node ID is left undefined. Either each logical processor must belong to only one NUMA node, or no logical processors must belong to any NUMA nodes.</p>

<p>Both increasing and decreasing <i>&lt;IdRange&gt;</i>s are allowed.</p>

<p>NUMA node identifiers are system wide. That is, each NUMA node on the system must have a unique identifier. Processor identifiers are also system wide. Core identifiers are processor wide. Thread identifiers are core wide.</p>

<p>The order of the identifier types implies the hierarchy of the CPU topology. The valid orders are as follows:</p>

<p>•<i>&lt;LogicalIds&gt;&lt;ThreadIds&gt;&lt;CoreIds&gt;&lt;ProcessorIds&gt;&lt;NodeIds&gt;</i>, that is, thread is part of a core that is part of a processor, which is part of a NUMA node.</p> 

<p>•<i>&lt;LogicalIds&gt;&lt;ThreadIds&gt;&lt;CoreIds&gt;&lt;NodeIds&gt;&lt;ProcessorIds&gt;</i>, that is, thread is part of a core that is part of a NUMA node, which is part of a processor.</p> 
<p>A CPU topology can consist of both processor external, and processor internal NUMA nodes as long as each logical processor belongs to only one NUMA node. If <i>&lt;ProcessorIds&gt;</i> is omitted, its default position is before <i>&lt;NodeIds&gt;</i>. That is, the default is processor external NUMA nodes.</p>

<p>If a list of identifiers is used in an <i>&lt;IdDefs&gt;</i>:</p>

<p>•<i>&lt;LogicalIds&gt;</i> must be a list of identifiers.</p> 

<p>•At least one other identifier type besides <i>&lt;LogicalIds&gt;</i> must also have a list of identifiers.</p> 

<p>•All lists of identifiers must produce the same number of identifiers.</p> 
<p>A simple example. A single quad core processor can be described as follows:</p>

<dl> 
 
<dd> <pre>% erl +sct L0-3c0-3
1&gt; erlang:system_info(cpu_topology).
[{processor,[{core,{logical,0}},
             {core,{logical,1}},
             {core,{logical,2}},
             {core,{logical,3}}]}]
    </pre>  </dd>
</dl>
<p>A more complicated example with two quad core processors, each processor in its own NUMA node. The ordering of logical processors is a bit weird. This to give a better example of identifier lists:</p>

<dl> 
 
<dd> <pre>% erl +sct L0-1,3-2c0-3p0N0:L7,4,6-5c0-3p1N1
1&gt; erlang:system_info(cpu_topology).
[{node,[{processor,[{core,{logical,0}},
                    {core,{logical,1}},
                    {core,{logical,3}},
                    {core,{logical,2}}]}]},
 {node,[{processor,[{core,{logical,7}},
                    {core,{logical,4}},
                    {core,{logical,6}},
                    {core,{logical,5}}]}]}]
    </pre>  </dd>
</dl>
<p>As long as real identifiers are correct, it is OK to pass a CPU topology that is not a correct description of the CPU topology. When used with care this can be very useful. This to trick the emulator to bind its schedulers as you want. For example, if you want to run multiple Erlang runtime systems on the same machine, you want to reduce the number of schedulers used and manipulate the CPU topology so that they bind to different logical CPUs. An example, with two Erlang runtime systems on a quad core machine:</p>

<dl> 
 
<dd> <pre>% erl +sct L0-3c0-3 +sbt db +S3:2 -detached -noinput -noshell -sname one
% erl +sct L3-0c0-3 +sbt db +S3:2 -detached -noinput -noshell -sname two
    </pre>  </dd>
</dl>
<p>In this example, each runtime system have two schedulers each online, and all schedulers online will run on different cores. If we change to one scheduler online on one runtime system, and three schedulers online on the other, all schedulers online will still run on different cores.</p>

<p>Notice that a faked CPU topology that does not reflect how the real CPU topology looks like is likely to decrease the performance of the runtime system.</p>

<p>For more information, see <i>erlang:system_info(cpu_topology)</i>.</p>

 <p>+ssrct</p>
<p>Skips reading CPU topology.</p>
<p><b>NOTE: </b>Reading CPU topology slows down startup when starting many parallel instances of ERTS on systems with large amount of cores; using this flag might speed up execution in such scenarios.</p>

 <p>+sfwi Interval</p>
<p>Sets scheduler-forced wakeup interval. All run queues are scanned each <i>Interval</i> milliseconds. While there are sleeping schedulers in the system, one scheduler is woken for each non-empty run queue found. <i>Interval</i> default to <i>0</i>, meaning this feature is disabled.</p><p><b>NOTE: </b>This feature has been introduced as a temporary workaround for long-executing native code, and native code that does not bump reductions properly in OTP. When these bugs have been fixed, this flag will be removed.</p>

 <p>+spp Bool</p>
<p>Sets default scheduler hint for port parallelism. If set to <i>true</i>, the virtual machine schedules port tasks when it improves parallelism in the system. If set to <i>false</i>, the virtual machine tries to perform port tasks immediately, improving latency at the expense of parallelism. Default to <i>false</i>. The default used can be inspected in runtime by calling <i>erlang:system_info(port_parallelism)</i>. The default can be overridden on port creation by passing option <i>parallelism</i> to <i>erlang:open_port/2</i>.</p> <p>+sss size</p>
<p>Suggested stack size, in kilowords, for scheduler threads. Valid range is 20-8192 kilowords. The default suggested stack size is 128 kilowords.</p>
 <p>+sssdcpu size</p>
<p>Suggested stack size, in kilowords, for dirty CPU scheduler threads. Valid range is 20-8192 kilowords. The default suggested stack size is 40 kilowords.</p>
 <p>+sssdio size</p>
<p>Suggested stack size, in kilowords, for dirty IO scheduler threads. Valid range is 20-8192 kilowords. The default suggested stack size is 40 kilowords.</p>
 <p>+stbt BindType</p>
<p>Tries to set the scheduler bind type. The same as flag <i>+sbt</i> except how some errors are handled. For more information, see <i>+sbt</i>.</p> <p>+sub true|false</p>
<p>Enables or disables scheduler utilization balancing of load. By default scheduler utilization balancing is disabled and instead scheduler compaction of load is enabled, which strives for a load distribution that causes as many scheduler threads as possible to be fully loaded (that is, not run out of work). When scheduler utilization balancing is enabled, the system instead tries to balance scheduler utilization between schedulers. That is, strive for equal scheduler utilization on all schedulers.</p>
<p><i>+sub true</i> is only supported on systems where the runtime system detects and uses a monotonically increasing high-resolution clock. On other systems, the runtime system fails to start.</p>

<p><i>+sub true</i> implies <i>+scl false</i>. The difference between <i>+sub true</i> and <i>+scl false</i> is that <i>+scl false</i> does not try to balance the scheduler utilization.</p>

 <p>+swct very_eager|eager|medium|lazy|very_lazy</p>
<p>Sets scheduler wake cleanup threshold. Defaults to <i>medium</i>. Controls how eager schedulers are to be requesting wakeup because of certain cleanup operations. When a lazy setting is used, more outstanding cleanup operations can be left undone while a scheduler is idling. When an eager setting is used, schedulers are more frequently woken, potentially increasing CPU-utilization.</p><p><b>NOTE: </b>This flag can be removed or changed at any time without prior notice.</p>

 <p>+sws default|legacy</p>
<p>Sets scheduler wakeup strategy. Default strategy changed in ERTS 5.10 (Erlang/OTP R16A). This strategy was known as <i>proposal</i> in Erlang/OTP R15. The <i>legacy</i> strategy was used as default from R13 up to and including R15.</p><p><b>NOTE: </b>This flag can be removed or changed at any time without prior notice.</p>

 <p>+swt very_low|low|medium|high|very_high</p>
<p>Sets scheduler wakeup threshold. Defaults to <i>medium</i>. The threshold determines when to wake up sleeping schedulers when more work than can be handled by currently awake schedulers exists. A low threshold causes earlier wakeups, and a high threshold causes later wakeups. Early wakeups distribute work over multiple schedulers faster, but work does more easily bounce between schedulers.</p><p><b>NOTE: </b>This flag can be removed or changed at any time without prior notice.</p>

 <p>+swtdcpu very_low|low|medium|high|very_high</p>
<p>As <i>+swt</i> but affects dirty CPU schedulers. Defaults to <i>medium</i>.</p><p><b>NOTE: </b>This flag can be removed or changed at any time without prior notice.</p>

 <p>+swtdio very_low|low|medium|high|very_high</p>
<p>As <i>+swt</i> but affects dirty IO schedulers. Defaults to <i>medium</i>.</p><p><b>NOTE: </b>This flag can be removed or changed at any time without prior notice.</p>

 
 <p>+t size</p>
<p>Sets the maximum number of atoms the virtual machine can handle. Defaults to 1,048,576.</p>
 <p>+T Level</p>
<p>Enables modified timing and sets the modified timing level. Valid range is 0-9. The timing of the runtime system is changed. A high level usually means a greater change than a low level. Changing the timing can be very useful for finding timing-related bugs.</p>
<p>Modified timing affects the following:</p>
<p>Process spawning</p>
<p>A process calling <i>spawn</i>, <i>spawn_link</i>, <i>spawn_monitor</i>, or <i>spawn_opt</i> is scheduled out immediately after completing the call. When higher modified timing levels are used, the caller also sleeps for a while after it is scheduled out.</p> <p>Context reductions</p>
<p>The number of reductions a process is allowed to use before it is scheduled out is increased or reduced.</p>
 <p>Input reductions</p>
<p>The number of reductions performed before checking I/O is increased or reduced.</p>
 
<p><b>NOTE: </b>Performance suffers when modified timing is enabled. This flag is <i>only</i> intended for testing and debugging. <i>return_to</i> and <i>return_from</i> trace messages are lost when tracing on the spawn BIFs. This flag can be removed or changed at any time without prior notice.</p>

 <p>+v</p>
<p>Verbose logging. Only works if Erlang is compiled with debug enabled. Can optionally take an additional character to specify the types of debugging messages logged:</p><p>+vs</p> <p><i>DEBUG_SYSTEM</i>, same as <i>+v</i></p>

<p>+vg</p>
<p><i>DEBUG_PRIVATE_GC</i></p>

<p>+vM</p>
<p><i>DEBUG_MEMORY</i></p>

<p>+va</p>
<p><i>DEBUG_ALLOCATION</i></p>

<p>+vt</p>
<p><i>DEBUG_THREADS</i></p>

<p>+vp</p>
<p><i>DEBUG_PROCESSES</i></p>

<p>+vm</p>
<p><i>DEBUG_MESSAGES</i></p>

<p>+vc</p>
<p><i>DEBUG_SHCOPY</i></p>
 
<p>This is erts debugging functionality and can change at any time without prior notice.</p>

 <p>+V</p>
<p>Makes the emulator print its version number.</p>
 <p>+W w | i | e</p>
<p>Sets the mapping of warning messages for <i>error_logger</i>. Messages sent to the error logger using one of the warning routines can be mapped to errors (<i>+W e</i>), warnings (<i>+W w</i>), or information reports (<i>+W i</i>). Defaults to warnings. The current mapping can be retrieved using <i>error_logger:warning_map/0</i>. For more information, see <i>error_logger:warning_map/0</i> in Kernel.</p> <p>+zFlag Value</p>
<p>Miscellaneous flags:</p><p>+zdbbl size</p>
<p>Sets the distribution buffer busy limit ( <i>dist_buf_busy_limit</i>) in kilobytes. Valid range is 1-2097151. Defaults to 1024.</p><p>A larger buffer limit allows processes to buffer more outgoing messages over the distribution. When the buffer limit has been reached, sending processes will be suspended until the buffer size has shrunk. The buffer limit is per distribution channel. A higher limit gives lower latency and higher throughput at the expense of higher memory use.</p>

<p>This limit only affects processes that have disabled <i>fully asynchronous distributed signaling</i>.</p>

 <p>+zdntgc time</p>
<p>Sets the delayed node table garbage collection time ( <i>delayed_node_table_gc</i>) in seconds. Valid values are either <i>infinity</i> or an integer in the range 0-100000000. Defaults to 60.</p><p>Node table entries that are not referred linger in the table for at least the amount of time that this parameter determines. The lingering prevents repeated deletions and insertions in the tables from occurring.</p>

 <p>+zosrl limit</p>
<p>Sets a limit on the amount of outstanding requests made by a system process orchestrating system wide changes. Valid range of this limit is <i>[1, 134217727]</i>. See <i>erlang:system_flag(outstanding_system_requests_limit, Limit)</i> for more information.</p> <p>+zhft limit</p>
<p>Sets a limit on how long the runtime system is allowed to perform flush operations while halting. Valid <i>&lt;timeout&gt;</i> values are integers in the range <i>0..2147483647</i> or the word <i>infinity</i>. <i>&lt;timeout&gt;</i> is in milliseconds and is by default <i>infinity</i>.</p><p>If flushing during a halt operation has been ongoing for <i>&lt;timeout&gt;</i> milliseconds, the flushing will be interrupted and the runtime system will be immediately terminated with exit code <i>255</i>. If halting without flushing, the <i>&lt;timeout&gt;</i> will have no effect on the system.</p>

<p>The value set by this flag can be read by Erlang code by calling <i>erlang:system_info(halt_flush_timeout)</i>.</p>

<p>See also the <i>flush_timeout</i> option of the <i>erlang:halt/2</i> BIF. Note that the shortest timeout of this command line argument and the <i>flush_timeout</i> option will be the actual timeout value in effect.</p>

<p>Since: OTP 27.0</p>

 
  <h3>Environment Variables</h3>
<p>ERL_CRASH_DUMP</p>
<p>If the emulator needs to write a crash dump, the value of this variable is the filename of the crash dump file. If the variable is not set, the name of the crash dump file is <i>erl_crash.dump</i> in the current directory.</p> <p>ERL_CRASH_DUMP_NICE</p> <p><i>Unix systems</i>: If the emulator needs to write a crash dump, it uses the value of this variable to set the nice value for the process, thus lowering its priority. Valid range is 1-39 (higher values are replaced with 39). The highest value, 39, gives the process the lowest priority.</p>
 <p>ERL_CRASH_DUMP_SECONDS</p> <p><i>Unix systems</i>: This variable gives the number of seconds that the emulator is allowed to spend writing a crash dump. When the given number of seconds have elapsed, the emulator is terminated. ERL_CRASH_DUMP_SECONDS=0</p>
<p>If the variable is set to <i>0</i> seconds, the runtime system does not even attempt to write the crash dump file. It only terminates. This is the default if option <i>-heart</i> is passed to <i>erl</i> and <i>ERL_CRASH_DUMP_SECONDS</i> is not set.</p> <p>ERL_CRASH_DUMP_SECONDS=S</p>
<p>If the variable is set to a positive value <i>S</i>, wait for <i>S</i> seconds to complete the crash dump file and then terminates the runtime system with a <i>SIGALRM</i> signal.</p> <p>ERL_CRASH_DUMP_SECONDS=-1</p>
<p>A negative value causes the termination of the runtime system to wait indefinitely until the crash dump file has been completely written. This is the default if option <i>-heart</i> is <i>not</i> passed to <i>erl</i> and <i>ERL_CRASH_DUMP_SECONDS</i> is not set.</p> 
<p>See also <i>heart</i>.</p>

 <p>ERL_CRASH_DUMP_BYTES</p>
<p>This variable sets the maximum size of a crash dump file in bytes. The crash dump will be truncated if this limit is exceeded. If the variable is not set, no size limit is enforced by default. If the variable is set to <i>0</i>, the runtime system does not even attempt to write a crash dump file.</p><p>Introduced in ERTS 8.1.2 (Erlang/OTP 19.2).</p>

 <p>ERL_CRASH_DUMP_PUBLIC_KEY</p>
<p>If the emulator has been built to emit encrypted crash dumps, this variable <b>must</b> be set to a file containing the public key to be used for encryption (in x509 format, usually known as &quot;.pem&quot; files).</p><p>When built to emit encrypted crash dumps, the emulator will refuse to start if this is not properly configured, as it would be too late to handle any potential issues when the emulator is crashing.</p>

<p>Under this encryption scheme, the emulator only knows how to <i>encrypt</i> the crash dump. To decrypt a crash dump, the <i>crashdump</i> module should be used with the <i>private key</i>, and care should be taken not to store the <i>private key</i> on the target system.</p>

<p>Supported key types are RSA of 2048 bits or higher, as well as ML-KEM if your OpenSSL installation supports it.</p>

<p>Introduced in ERTS 16.3 (Erlang/OTP 29).</p>

 <p>ERL_AFLAGS</p>
<p>The content of this variable is added to the beginning of the command line for <i>erl</i>.</p><p>Flag <i>-extra</i> is treated in a special way. Its scope ends at the end of the environment variable content. Arguments following an <i>-extra</i> flag are moved on the command line into section <i>-extra</i>, that is, the end of the command line following an <i>-extra</i> flag.</p>

 <p>ERL_ZFLAGS and ERL_FLAGS</p>
<p>The content of these variables are added to the end of the command line for <i>erl</i>.</p><p>Flag <i>-extra</i> is treated in a special way. Its scope ends at the end of the environment variable content. Arguments following an <i>-extra</i> flag are moved on the command line into section <i>-extra</i>, that is, the end of the command line following an <i>-extra</i> flag.</p>

 <p>ERL_LIBS</p>
<p>Contains a list of additional library directories that the code server searches for applications and adds to the code path; see <i>code</i>.</p> <p>ERL_EPMD_ADDRESS</p>
<p>Can be set to a comma-separated list of IP addresses, in which case the <i>epmd</i> daemon listens only on the specified address(es) and on the loopback address (which is implicitly added to the list if it has not been specified).</p> <p>ERL_EPMD_PORT</p>
<p>Can contain the port number to use when communicating with <i>epmd</i>. The default port works fine in most cases. A different port can be specified to allow nodes of independent clusters to co-exist on the same host. All nodes in a cluster must use the same <i>epmd</i> port number.</p>  <h3>Signals</h3>
<p>On Unix systems, the Erlang runtime will interpret two types of signals.</p>
<p>SIGUSR1</p>
<p>A <i>SIGUSR1</i> signal forces a crash dump.</p> <p>SIGTERM</p>
<p>A <i>SIGTERM</i> will produce a <i>stop</i> message to the <i>init</i> process. This is equivalent to a <i>init:stop/0</i> call.</p><p>Introduced in ERTS 8.3 (Erlang/OTP 19.3)</p>

 
<p>The signal <i>SIGUSR2</i> is reserved for internal usage. No other signals are handled.</p>
 <h3>Configuration</h3>
<p>The standard Erlang/OTP system can be reconfigured to change the default behavior on startup.</p>
<p>The .erlang startup file</p>
<p>When Erlang/OTP is started, the system searches for a file named <i>.erlang</i> in the user's home directory and then <i>filename:basedir(user_config, &quot;erlang&quot;)</i>.</p><p>If an <i>.erlang</i> file is found, it is assumed to contain valid Erlang expressions. These expressions are evaluated as if they were input to the shell.</p>

<p>A typical <i>.erlang</i> file contains a set of search paths, for example:</p>

<dl> 
 
<dd> <pre>io:format(&quot;executing user profile in $HOME/.erlang\n&quot;,[]).
code:add_path(&quot;/home/calvin/test/ebin&quot;).
code:add_path(&quot;/home/hobbes/bigappl-1.2/ebin&quot;).
io:format(&quot;.erlang rc finished\n&quot;,[]).
    </pre>   </dd>
</dl> 

<p>•<b>user_default</b> and <b>shell_default</b> - Functions in the shell that are not prefixed by a module name are assumed to be functional objects (funs), built-in functions (BIFs), or belong to the module <i>user_default</i> or <i>shell_default</i>.</p>
<p>To include private shell commands, define them in a module <i>user_default</i> and add the following argument as the first line in the <i>.erlang</i> file:</p>

<dl> 
 
<dd> <pre>code:load_abs(&quot;..../user_default&quot;).
    </pre>  </dd>
</dl> <p>erl</p>
<p>If the contents of <i>.erlang</i> are changed and a private version of <i>user_default</i> is defined, the Erlang/OTP environment can be customized. More powerful changes can be made by supplying command-line arguments in the startup script <i>erl</i>. For more information, see <i>init</i>.</p>  <h3>See Also</h3>
<p><i>epmd(1)</i>, <i>erl_prim_loader</i>, <i>erts_alloc(3)</i>, <i>init</i>, <i>application</i>, <i>auth</i>, <i>code</i>, <i>erl_boot_server</i>, <i>heart</i>, <i>net_kernel</i>, <i>make</i></p>
