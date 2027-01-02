---
title: "gnunet.conf(5)"
name: "gnunet-conf"
section: "5"
letter: "g"
url: "/docs/linux/man/5-gnunet-conf/"
description: "gnunet.conf – GNUnet configuration file"
---

<p><code>gnunet.conf</code> – GNUnet configuration file</p> <h2>DESCRIPTION</h2>
<p>A GNUnet setup typically consists of a set of service processes run by a user &quot;gnunet&quot; and a set of user-interface processes run by a standard account. The default location for the configuration file for the services is ~gnunet/.config/gnunet.conf. However, as normal users also may need read-access to this configuration, you might want to instead put the service process configuration in /etc/gnunet.conf. gnunet-setup(1), part of gnunet-gtk, can be used to edit this configuration. The parts of GNUnet that are run as a normal user may have config options too and they read from $HOME/.config/gnunet.conf. The latter config file can skip any options for the services.</p>
<p>The basic structure of the configuration file is the following.</p>
<ul> <li>The file is split into sections.</li> <li>Every section begins with a token in square brakets. The current section ends when a new section starts or end of file is encountered.</li> <li>A section contains a number of options of the form &quot;OPTION=VALUE&quot;.</li> <li>Whitespace surrounding the &quot;=&quot; token is striped out, in other words &quot;OPTION = VALUE&quot; and &quot;OPTION=VALUE&quot; are treated equal.</li> <li>Empty lines and lines beginning with a &quot;#&quot; are treated as comments.</li> <li>Boolean values are given as &quot;YES&quot; and &quot;NO&quot;.</li>
</ul>
<p>Almost all options are optional. The tools resort to reasonable defaults if an option is not present. Default values for all of the options can be found in the files in the $GNUNET_PREFIX/share/gnunet/config.d/ directory. A typical setup will work out of the box with those. See the examples section below for some common setups on top of that.</p> <h3>Variable naming conventions and data types</h3>
<p>Boolean values for options are set via &quot;YES&quot; or &quot;NO&quot; values, without the double-quotes.</p>
<p>Options which include &quot;PATH&quot; or &quot;path&quot; define a path on the file-system and can take additional variables in the path, such as <code>$GNUNET_TMP</code>.</p>
<p>Section names as listed more in detail below, are small letters only enclosed by square brakets.</p> <h3>GENERAL OPTIONS</h3>
<p>Many options will be common between sections. They can be repeated under each section with different values. The &quot;[PATHS]&quot; section is special. Here, it is possible to specify values for variables like &quot;GNUNET_HOME&quot;. Then, in all filenames that begin with &quot;$GNUNET_HOME&quot; the &quot;$GNUNET_HOME&quot; will be replaced with the respective value at runtime. The main use of this is to redefine &quot;$GNUNET_HOME&quot;, which by default points to $HOME/.config/. By setting this variable, you can change the location where GNUnet stores its internal data. gnunet.conf accepts the variable <code>GNUNET_TMP</code> which we suggest to use in place of the absolute definition of /tmp. So instead of /tmp/foo you would write $GNUNET_TMP/foo. The usage of $GNUNET_TMP/foo, will result in $TMPDIR/gnunet/foo, or $TMP/gnunet/foo and finally, if <code>TMPDIR</code> is undefined, /tmp/gnunet/foo. The following options are generic and shared by all services:</p>
<dl> 
<dt>HOSTNAME</dt> 
<dd>The hostname specifies the machine on which the service is running. This is usually &quot;localhost&quot;.</dd> 
<dt>BINARY</dt> 
<dd>The filename that implements the service. For example &quot;gnunet-service-ats&quot;.</dd> 
<dt>IMMEDIATE_START</dt> 
<dd>Start the service always when the peer starts. Set to YES for services that should always be launched, even if no other service explicitly needs them.</dd> 
<dt>START_ON_DEMAND</dt> 
<dd>Set to YES to automatically start the service when it is requested by another service. YES for most GNUnet services.</dd> 
<dt>NOARMBIND</dt> 
<dd>Set to YES to never have ARM bind to the respective socket. This option is mostly for debugging in situations where ARM cannot pass the pre-bound socket to the child due to interference from PREFIX-commands. This option is only effective in combination with IMMEDIATE_START being YES. NO by default.</dd> 
<dt>PREFIX</dt> 
<dd>PREFIX the given command (with its arguments) to the actual BINARY to be executed. Useful to run certain services under special supervisors like strace, dtrace, or valgrind. Typically used in combination with IMMEDIATE_START and NOARMBIND. Empty by default.</dd> 
<dt>ACCEPT_FROM</dt> 
<dd>A semi-column separated list of IPv4 addresses that are allowed to use the service; usually 127.0.0.1.</dd> 
<dt>ACCEPT_FROM6</dt> 
<dd>A semi-column separated list of IPv6 addresses that are allowed to use the service; usually ::1.</dd> 
<dt>UNIXPATH</dt> 
<dd>Path to use for the UNIX domain socket for inter process communication with the service on POSIX systems.</dd> 
<dt>UNIX_MATCH_UID</dt> 
<dd>If UNIX domain sockets are used, set this to YES if only users with the same UID are allowed to access the service.</dd> 
<dt>UNIX_MATCH_GID</dt> 
<dd>If UNIX domain sockets are used, set this to YES if only users with the same GID are allowed to access the service.</dd> 
<dt>RUN_PER_USER</dt> 
<dd>End-users should never have to change the defaults GNUnet provides for this option. <dl> 
<dt>YES</dt> 
<dd>Set to YES if this service should be run per-user.</dd> 
<dt>NO</dt> 
<dd>Set to NO if this is a system service.</dd> </dl> </dd>
</dl><p>In the following sections the absence of a default value is either expressed as &quot;Default value:&quot; followed by nothing, or the lack of this line.</p><h3>ARM</h3>
<dl> 
<dt>PORT</dt> 
<dd>Default value: 2087</dd> 
<dt>HOSTNAME</dt> 
<dd>Default value: localhost</dd> 
<dt>BINARY</dt> 
<dd>Default value: gnunet-service-arm</dd> 
<dt>ACCEPT_FROM</dt> 
<dd>Default value: 127.0.0.1;</dd> 
<dt>ACCEPT_FROM6</dt> 
<dd>Default value: ::1;</dd> 
<dt>UNIXPATH</dt> 
<dd>Special case, uses user runtime dir even for per-system service. <p>Default value: $GNUNET_USER_RUNTIME_DIR/gnunet-service-arm.sock</p> </dd> 
<dt>UNIX_MATCH_UID</dt> 
<dd>Default value: YES</dd> 
<dt>UNIX_MATCH_GID</dt> 
<dd>Default value: YES</dd> 
<dt>GLOBAL_POSTFIX</dt> 
<dd>In the <code>-l</code> option, format characters from <a href="/docs/linux/man/3-strftime/">strftime</a>(3) are allowed; In the GLOBAL_POSTFIX, &quot;{}&quot; stands for the name of the respective service. Thus the following example for this option would introduce per-service logging with a new log file each day. Note that only the last 3 log files are preserved. Example: <p>-l $GNUNET_CACHE_HOME/{}-%Y-%m-%d.log</p> <p>Default value:</p> </dd> 
<dt>GLOBAL_PREFIX</dt> 
<dd>Default value:</dd> 
<dt>START_SYSTEM_SERVICES</dt> 
<dd>If set to YES, ARM will only start services that are marked as system-level services (and we'll expect a second ARM to be run per-user to run user-level services). Note that in this case you must have manually created a different configuration file with the user where at least this and the START_USER_SERVICES options differ.</dd> 
<dt>START_USER_SERVICES</dt> 
<dd>If set to YES, ARM will only start services that are marked as per-user services (and we'll expect a system user to run ARM to provide system-level services). Per-user services enable better personalization and privilege separation and in particular ensures that personal data is stored under $HOME, which might be important in a multi-user system (or if $HOME is encrypted and /var/ is not). <p>Note that if you have different ARM services for SYSTEM and USER, and you are not on UNIX, you need to change the PORT option for the USER ARM instances to some free port (counting down from 2085 should provide free ports).</p> </dd> 
<dt>RESOURCE_DIAGNOSTICS</dt> 
<dd>File where we should log per-service resource consumption on exit. <p>Default value: resource.log</p> </dd> 
<dt>USERNAME</dt> 
<dd>Name of the user that will be used to provide the service. <p>Default value:</p> </dd> 
<dt>MAXBUF</dt> 
<dd>Default value:</dd> 
<dt>TIMEOUT</dt> 
<dd>Default value:</dd> 
<dt>DISABLEV6</dt> 
<dd>Default value:</dd> 
<dt>BINDTO</dt> 
<dd>Default value:</dd> 
<dt>REJECT_FROM</dt> 
<dd>Default value:</dd> 
<dt>REJECT_FROM6</dt> 
<dd>Default value:</dd> 
<dt>PREFIX</dt> 
<dd>Default value:</dd>
</dl> <h3>ATS</h3>
<dl> 
<dt>PORT</dt> 
<dd>Default value: 2098</dd> 
<dt>HOSTNAME</dt> 
<dd>Default value: localhost</dd> 
<dt>BINARY</dt> 
<dd>Default value: gnunet-service-ats</dd> 
<dt>ACCEPT_FROM</dt> 
<dd>Default value: 127.0.0.1;</dd> 
<dt>ACCEPT_FROM6</dt> 
<dd>Default value: ::1;</dd> 
<dt>UNIXPATH</dt> 
<dd>Default value: $GNUNET_RUNTIME_DIR/gnunet-service-ats.sock</dd> 
<dt>UNIX_MATCH_UID</dt> 
<dd>Default value: NO</dd> 
<dt>UNIX_MATCH_GID</dt> 
<dd>Default value: YES</dd> 
<dt>MODE</dt> 
<dd>Designated assignment mode. Possible values: PROPORTIONAL, MLP, RIL. <p>Default value: proportional</p> </dd> 
<dt>UNSPECIFIED_QUOTA_IN</dt> 
<dd>quotes in KiB or MiB per seconds. Or use the word &quot;unlimited&quot;. Default value: 64 KiB</dd> 
<dt>UNSPECIFIED_QUOTA_OUT</dt> 
<dd>quotes in KiB or MiB per seconds. Or use the word &quot;unlimited&quot;. Default value: 64 KiB</dd> 
<dt>LOOPBACK_QUOTA_IN</dt> 
<dd>quotes in KiB or MiB per seconds. Or use the word &quot;unlimited&quot;. Default value: unlimited</dd> 
<dt>LOOPBACK_QUOTA_OUT</dt> 
<dd>quotes in KiB or MiB per seconds. Or use the word &quot;unlimited&quot;. Default value: unlimited</dd> 
<dt>LAN_QUOTA_IN</dt> 
<dd>quotes in KiB or MiB per seconds. Or use the word &quot;unlimited&quot;. Default value: unlimited</dd> 
<dt>LAN_QUOTA_OUT</dt> 
<dd>quotes in KiB or MiB per seconds. Or use the word &quot;unlimited&quot;. Default value: unlimited</dd> 
<dt>WAN_QUOTA_IN</dt> 
<dd>quotes in KiB or MiB per seconds. Or use the word &quot;unlimited&quot;. Default value: 64 KiB</dd> 
<dt>WAN_QUOTA_OUT</dt> 
<dd>quotes in KiB or MiB per seconds. Or use the word &quot;unlimited&quot;. Default value: 64 KiB</dd> 
<dt>WLAN_QUOTA_IN</dt> 
<dd>quotes in KiB or MiB per seconds. Or use the word &quot;unlimited&quot;. Default value: 1 MiB</dd> 
<dt>WLAN_QUOTA_OUT</dt> 
<dd>quotes in KiB or MiB per seconds. Or use the word &quot;unlimited&quot;. Default value: 1 MiB</dd> 
<dt>BLUETOOTH_QUOTA_IN</dt> 
<dd>Default value: 128 KiB</dd> 
<dt>BLUETOOTH_QUOTA_OUT</dt> 
<dd>Default value: 128 KiB</dd> 
<dt>PROP_PROPORTIONALITY_FACTOR</dt> 
<dd>How proportional to preferences is bandwidth distribution in a network? Default value: 2.00 <dl> 
<dt>1.0</dt> 
<dd>Fair with respect to addresses without preferences.</dd> 
<dt>&gt; 1.0</dt> 
<dd>The bigger, the more respect is paid to preferences.</dd> </dl> </dd> 
<dt>PROP_STABILITY_FACTOR</dt> 
<dd>Should we stick to existing connections are prefer to switch? [1.0...2.0], lower value prefers to switch, bigger value is more tolerant. <p>Default value: 1.25</p> </dd> 
<dt>MLP_MAX_DURATION</dt> 
<dd>Maximum duration for a solution process (both LP and MILP). Default value: 3 s</dd> 
<dt>MLP_MAX_ITERATIONS</dt> 
<dd>Maximum numbero of iterations for a solution process (only LP). Tolerated MIP Gap [0.0 .. 1.0]. <p>Default value: 0.025</p> </dd> 
<dt>MLP_MAX_MIP_GAP</dt> 
<dd>Tolerated LP/MIP Gap [0.0 .. 1.0]. <p>Default value: 0.025</p> </dd> 
<dt>MLP_MAX_LP_MIP_GAP</dt> 
<dd>Default value: 0.025</dd> 
<dt>MLP_MAX_ITERATIONS</dt> 
<dd>Maximum number of iterations for a solution process. <p>Default value: 1024</p> </dd> 
<dt>MLP_COEFFICIENT_D</dt> 
<dd>Default value: 1.0</dd> 
<dt>MLP_COEFFICIENT_U</dt> 
<dd>Default value: 1.0</dd> 
<dt>MLP_COEFFICIENT_R</dt> 
<dd>Default value: 1.0</dd> 
<dt>MLP_MIN_BANDWIDTH</dt> 
<dd>Default value: 1024</dd> 
<dt>MLP_MIN_CONNECTIONS</dt> 
<dd>Default value: 4</dd> 
<dt>MLP_DUMP_PROBLEM_ALL</dt> 
<dd>Dump all problems to disk. <p>Default value: YES</p> </dd> 
<dt>MLP_DUMP_SOLUTION_ALL</dt> 
<dd>Dump all solution to disk. <p>Default value: YES</p> </dd> 
<dt>MLP_GLPK_VERBOSE</dt> 
<dd>Print GLPK output. <p>Default value: YES</p> </dd> 
<dt>MLP_DUMP_PROBLEM_ON_FAIL</dt> 
<dd>Dump all problems to disk. <p>Default value: YES</p> </dd> 
<dt>MLP_DUMP_SOLUTION_ON_FAIL</dt> 
<dd>Dump all solution to disk. <p>Default value: YES</p> </dd> 
<dt>RIL_STEP_TIME_MIN</dt> 
<dd>Default value: 500 ms</dd> 
<dt>RIL_STEP_TIME_MAX</dt> 
<dd>Default value: 1000 ms</dd> 
<dt>RIL_ALGORITHM</dt> 
<dd>Possible values: SARSA or Q-LEARNING. <p>Default value: Q-LEARNING</p> </dd> 
<dt>RIL_DISCOUNT_BETA</dt> 
<dd>Default value: 0.7</dd> 
<dt>RIL_GRADIENT_STEP_SIZE</dt> 
<dd>Default value: 0.3</dd> 
<dt>RIL_TRACE_DECAY</dt> 
<dd>Default value: 0.2</dd> 
<dt>RIL_EXPLORE_RATIO</dt> 
<dd>Default value: 0.1</dd> 
<dt>RIL_GLOBAL_REWARD_SHARE</dt> 
<dd>Default value: 1</dd>
</dl> <h3>AUCTION</h3>
<dl>
</dl> <h3>CADET</h3>
<dl> 
<dt>IMMEDIATE_START</dt> 
<dd>Default value: YES</dd> 
<dt>START_ON_DEMAND</dt> 
<dd>Default value: YES</dd> 
<dt>PORT</dt> 
<dd>Default value: 2096</dd> 
<dt>HOSTNAME</dt> 
<dd>Default value: localhost</dd> 
<dt>BINARY</dt> 
<dd>Default value: gnunet-service-cadet</dd> 
<dt>PREFIX</dt> <dd style="width: auto;"> </dd> 
<dt>ACCEPT_FROM</dt> 
<dd>Default value: 127.0.0.1;</dd> 
<dt>ACCEPT_FROM6</dt> 
<dd>Default value: ::1;</dd> 
<dt>UNIXPATH</dt> 
<dd>Default value: $GNUNET_RUNTIME_DIR/gnunet-service-cadet.sock</dd> 
<dt>UNIX_MATCH_UID</dt> 
<dd>Default value: NO</dd> 
<dt>UNIX_MATCH_GID</dt> 
<dd>Default value: YES</dd> 
<dt>REFRESH_CONNECTION_TIME</dt> 
<dd>How often do we send KEEPALIVE messages on connections to keep them from timing out? <p>Default value: 5 min</p> </dd> 
<dt>DROP_PERCENT</dt> 
<dd>Percentage of packets CADET is artificially dropping. Used for testing only!</dd> 
<dt>ID_ANNOUNCE_TIME</dt> 
<dd>How frequently do we usually announce our presence in the DHT? <p>Default value: 1 h</p> </dd> 
<dt>CONNECT_TIMEOUT</dt> 
<dd>Default value: 30 s</dd> 
<dt>DHT_REPLICATION_LEVEL</dt> 
<dd>What is the replication level we give to the DHT when announcing our existence? Usually there is no need to change this. <p>Default value: 3</p> </dd> 
<dt>MAX_TUNNELS</dt> 
<dd>Not implemented <p>Default value: 1000</p> </dd> 
<dt>MAX_CONNECTIONS</dt> 
<dd>Not implemented, replaced by MAX_ROUTES in NEW CADET! <p>Default value: 1000</p> </dd> 
<dt>MAX_ROUTES</dt> 
<dd>How many routes do we participate in at most? Should be smaller than MAX_MSGS_QUEUE. <p>Default value: 5000</p> </dd> 
<dt>MAX_MSGS_QUEUE</dt> 
<dd>Not implemented <p>Default value: 10000</p> </dd> 
<dt>MAX_PEERS</dt> 
<dd>Not implemented <p>Default value: 1000</p> </dd> 
<dt>RATCHET_TIME</dt> 
<dd>How often do we advance the ratchet even if there is not any traffic? <p>Default value: 1 h</p> </dd> 
<dt>RATCHET_MESSAGES</dt> 
<dd>How often do we advance the ratched if there is traffic? <p>Default value: 64</p> </dd>
</dl> <h3>COMMUNICATOR-UNIX</h3>
<dl> 
<dt>UNIXPATH</dt> 
<dd>Default value: $GNUNET_RUNTIME_DIR/gnunet-communicator-unix.sock</dd>
</dl> <h3>CONSENSUS</h3>
<dl> 
<dt>START_ON_DEMAND</dt> 
<dd>Default value: YES</dd> 
<dt>PORT</dt> 
<dd>Default value: 2103</dd> 
<dt>HOSTNAME</dt> 
<dd>Default value: localhost</dd> 
<dt>BINARY</dt> 
<dd>Default value: gnunet-service-consensus</dd> 
<dt>ACCEPT_FROM</dt> 
<dd>Default value: 127.0.0.1;</dd> 
<dt>ACCEPT_FROM6</dt> 
<dd>Default value: ::1;</dd> 
<dt>UNIXPATH</dt> 
<dd>Default value: $GNUNET_RUNTIME_DIR/gnunet-service-consensus.sock</dd> 
<dt>UNIX_MATCH_UID</dt> 
<dd>Default value: YES</dd> 
<dt>UNIX_MATCH_GID</dt> 
<dd>Default value: YES</dd>
</dl> <h3>CORE</h3>
<dl> 
<dt>START_ON_DEMAND</dt> 
<dd>Default value: YES</dd> 
<dt>PORT</dt> 
<dd>Default value: 2092</dd> 
<dt>HOSTNAME</dt> 
<dd>Default value: localhost</dd> 
<dt>BINARY</dt> 
<dd>Default value: gnunet-service-core</dd> 
<dt>ACCEPT_FROM</dt> 
<dd>Default value: 127.0.0.1;</dd> 
<dt>ACCEPT_FROM6</dt> 
<dd>Default value: ::1;</dd> 
<dt>UNIXPATH</dt> 
<dd>Default value: $GNUNET_RUNTIME_DIR/gnunet-service-core.sock</dd> 
<dt>UNIX_MATCH_UID</dt> 
<dd>Default value: NO</dd> 
<dt>UNIX_MATCH_GID</dt> 
<dd>Default value: YES</dd> 
<dt>DISABLE_SOCKET_FORWARDING</dt> 
<dd>Default value: NO</dd> 
<dt>USERNAME</dt> <dd style="width: auto;"> </dd> 
<dt>MAXBUF</dt> <dd style="width: auto;"> </dd> 
<dt>TIMEOUT</dt> <dd style="width: auto;"> </dd> 
<dt>DISABLEV6</dt> <dd style="width: auto;"> </dd> 
<dt>BINDTO</dt> <dd style="width: auto;"> </dd> 
<dt>REJECT_FROM</dt> <dd style="width: auto;"> </dd> 
<dt>REJECT_FROM6</dt> <dd style="width: auto;"> </dd> 
<dt>PREFIX</dt> <dd style="width: auto;"> </dd> 
<dt>USE_EPHEMERAL_KEYS</dt> 
<dd>Default value: YES <p>This MUST be set to YES in production, only set to NO for testing for performance (testbed/cluster-scale use!).</p> </dd>
</dl> <h3>DATACACHE-POSTGRES</h3>
<dl> 
<dt>CONFIG</dt> 
<dd>Default value: postgres:///gnunet</dd>
</dl> <h3>DATASTORE</h3>
<dl> 
<dt>START_ON_DEMAND</dt> 
<dd>Default value: YES</dd> 
<dt>UNIXPATH</dt> 
<dd>Default value: $GNUNET_RUNTIME_DIR/gnunet-service-datastore.sock</dd> 
<dt>UNIX_MATCH_UID</dt> 
<dd>Default value: NO</dd> 
<dt>UNIX_MATCH_GID</dt> 
<dd>Default value: YES</dd> 
<dt>PORT</dt> 
<dd>Default value: 2093</dd> 
<dt>HOSTNAME</dt> 
<dd>Default value: localhost</dd> 
<dt>BINARY</dt> 
<dd>Default value: gnunet-service-datastore</dd> 
<dt>ACCEPT_FROM</dt> 
<dd>Default value: 127.0.0.1;</dd> 
<dt>ACCEPT_FROM6</dt> 
<dd>Default value: ::1;</dd> 
<dt>QUOTA</dt> 
<dd>Default value: 5 GB</dd> 
<dt>BLOOMFILTER</dt> 
<dd>Default value: $GNUNET_DATA_HOME/datastore/bloomfilter</dd> 
<dt>DATABASE</dt> 
<dd>Default value: sqlite</dd> 
<dt>DISABLE_SOCKET_FORWARDING</dt> 
<dd>Default value: NO</dd>
</dl> <h3>DATASTORE-SQLITE</h3>
<dl> 
<dt>FILENAME</dt> 
<dd>Default value: $GNUNET_DATA_HOME/datastore/sqlite.db</dd>
</dl> <h3>DATASTORE-POSTGRES</h3>
<dl> 
<dt>CONFIG</dt> 
<dd>Default value: postgres:///gnunet</dd>
</dl> <h3>DATASTORE-MYSQL</h3>
<dl> 
<dt>DATABASE</dt> 
<dd>Default value: gnunet</dd> 
<dt>CONFIG</dt> 
<dd>Default value: ~/.my.cnf</dd> 
<dt>USER</dt> 
<dd>Default value: gnunet</dd> 
<dt>PASSWORD</dt> <dd style="width: auto;"> </dd> 
<dt>HOST</dt> 
<dd>Default value: localhost</dd> 
<dt>PORT</dt> 
<dd>Default value: 3306</dd>
</dl> <h3>DATASTORE-HEAP</h3>
<dl> 
<dt>HASHMAPSIZE</dt> 
<dd>Default value: 1024</dd>
</dl> <h3>DHT</h3>
<dl> 
<dt>IMMEDIATE_START <var>boolean</var></dt> 
<dd>Default value: YES</dd> 
<dt>START_ON_DEMAND <var>boolean</var></dt> 
<dd>Default value: YES</dd> 
<dt>PORT <var>integer</var></dt> 
<dd>Default value: 2095</dd> 
<dt>HOSTNAME <var>string</var></dt> 
<dd>Default value: localhost</dd> 
<dt>BINARY <var>string</var></dt> 
<dd>Default value: gnunet-service-dht</dd> 
<dt>ACCEPT_FROM <var>string</var></dt> 
<dd>Default value: 127.0.0.1;</dd> 
<dt>ACCEPT_FROM6 <var>string</var></dt> 
<dd>Default value: ::1;</dd> 
<dt>BUCKET_SIZE <var>integer</var></dt> 
<dd>Default value: 4</dd> 
<dt>UNIXPATH <var>path</var></dt> 
<dd>Default value: $GNUNET_RUNTIME_DIR/gnunet-service-dht.sock</dd> 
<dt>UNIX_MATCH_UID <var>boolean</var></dt> 
<dd>Default value: NO</dd> 
<dt>UNIX_MATCH_GID <var>boolean</var></dt> 
<dd>Default value: YES</dd> 
<dt>DISABLE_SOCKET_FORWARDING <var>boolean</var></dt> 
<dd>Default value: NO</dd> 
<dt>USERNAME =</dt> <dd style="width: auto;"> </dd> 
<dt>MAXBUF =</dt> <dd style="width: auto;"> </dd> 
<dt>TIMEOUT =</dt> <dd style="width: auto;"> </dd> 
<dt>DISABLEV6 =</dt> <dd style="width: auto;"> </dd> 
<dt>BINDTO =</dt> <dd style="width: auto;"> </dd> 
<dt>REJECT_FROM =</dt> <dd style="width: auto;"> </dd> 
<dt>REJECT_FROM6 =</dt> <dd style="width: auto;"> </dd> 
<dt>PREFIX =</dt> <dd style="width: auto;"> </dd> 
 
<dd># Should the DHT cache results that we are routing in the DATACACHE as well? CACHE_RESULTS = YES</dd> 
 
<dd># Special option to disable DHT calling 'try_connect' (for testing) DISABLE_TRY_CONNECT = NO</dd>
</dl> <h3>DHTCACHE</h3>
<dl> 
<dt>DATABASE</dt> 
<dd>Default value: heap</dd> 
<dt>QUOTA</dt> 
<dd>Default value: 50 MB</dd> 
<dt>DISABLE_BF_RC <var>boolean</var></dt> 
<dd>Disable RC-file for Bloom filter? (for benchmarking with limited IO availability) <p>Default value: NO</p> </dd>
</dl> <h3>EXIT</h3>
<dl>
</dl> <h3>FS</h3>
<dl>
</dl> <h3>GNS</h3>
<dl>
</dl> <h3>HOSTLIST</h3>
<dl>
</dl> <h3>IDENTITY</h3>
<dl>
</dl> <h3>NAMECACHE</h3>
<dl>
</dl> <h3>NAMESTORE</h3>
<dl>
</dl> <h3>NAT-AUTO</h3>
<dl>
</dl> <h3>NAT</h3>
<dl>
</dl> <h3>NSE</h3>
<dl>
</dl> <h3>PEERINFO</h3>
<dl>
</dl> <h3>PEERSTORE</h3>
<dl>
</dl> <h3>PT</h3>
<dl>
</dl> <h3>REGEX</h3>
<dl>
</dl> <h3>RESOLVER</h3>
<dl>
</dl> <h3>REST</h3>
<dl> 
<dt>UNIXPATH</dt> 
<dd>Default value: $GNUNET_USER_RUNTIME_DIR/gnunet-service-rest.sock</dd> 
<dt>BINARY</dt> 
<dd>Default value: gnunet-rest-server</dd> 
<dt>BIND_TO</dt> 
<dd>Default value: 127.0.0.1</dd> 
<dt>BIND_TO6</dt> 
<dd>Default value: ::1</dd> 
<dt>REST_PORT</dt> 
<dd>Default value: 7776</dd> 
<dt>REST_ALLOW_HEADERS</dt> 
<dd>Default value: Authorization,Accept,Content-Type</dd> 
<dt>REST_ALLOW_ORIGIN</dt> 
<dd>Default value: *</dd> 
<dt>REST_ALLOW_CREDENTIALS</dt> 
<dd>Default value: true</dd>
</dl> <h3>REVOCATION</h3> <h3>SCALARPRODUCT</h3> <h3>SECRETSHARING</h3> <h3>SET</h3> <h3>STATISTICS</h3> <h3>TEMPLATE</h3> <h3>TESTBED-LOGGER</h3> <h3>TESTBED</h3> <h3>TESTING</h3> <h3>TOPOLOGY</h3>
<dl> 
<dt>IMMEDIATE_START</dt> 
<dd>Default value: YES</dd> 
<dt>NOARMBIND</dt> 
<dd>Default value: YES</dd> 
<dt>MINIMUM-FRIENDS</dt> 
<dd>Default value: 0</dd> 
<dt>FRIENDS-ONLY</dt> 
<dd>Default value: NO</dd> 
<dt>TARGET-CONNECTION-COUNT</dt> 
<dd>Default value: 16</dd> 
<dt>FRIENDS</dt> 
<dd>Default value: $GNUNET_CONFIG_HOME/topology/friends.txt</dd> 
<dt>BINARY</dt> 
<dd>Default value: gnunet-daemon-topology</dd>
</dl> <h3>TRANSPORT</h3> <h3>UTIL</h3> <h3>VPN</h3>
<dl> 
<dt>START_ON_DEMAND</dt> 
<dd>Default value: YES</dd> 
<dt>PORT</dt> 
<dd>Default value: 2105</dd> 
<dt>HOSTNAME</dt> 
<dd>Default value: localhost</dd> 
<dt>BINARY</dt> 
<dd>Default value: gnunet-service-vpn</dd> 
<dt>ACCEPT_FROM</dt> 
<dd>Default value: 127.0.0.1;</dd> 
<dt>ACCEPT_FROM6</dt> 
<dd>Default value: ::1;</dd> 
<dt>UNIXPATH</dt> 
<dd>Default value: $GNUNET_RUNTIME_DIR/gnunet-service-vpn.sock</dd> 
<dt>UNIX_MATCH_UID</dt> 
<dd>Default value: NO</dd> 
<dt>UNIX_MATCH_GID</dt> 
<dd>Default value: YES</dd> 
<dt>IPV6ADDR</dt> 
<dd>Default value: 1234::1</dd> 
<dt>IPV6PREFIX</dt> 
<dd>Default value: 32</dd> 
<dt>IPV4ADDR</dt> 
<dd>Default value: 10.11.10.1</dd> 
<dt>IPV4MASK</dt> 
<dd>Default value: 255.255.0.0</dd> 
<dt>VIRTDNS</dt> 
<dd>Default value: 10.11.10.2</dd> 
<dt>VIRTDNS6</dt> 
<dd>Default value: 1234::17</dd> 
<dt>IFNAME</dt> 
<dd>Default value: vpn-gnunet</dd>
</dl> <h3>ZONEMASTER</h3>
<dl> 
<dt>START_ON_DEMAND</dt> 
<dd>Default value: YES</dd> 
<dt>IMMEDIATE_START</dt> 
<dd>Default value: YES</dd> 
<dt>HOSTNAME</dt> 
<dd>Default value: localhost</dd> 
<dt>BINARY</dt> 
<dd>Default value: gnunet-service-zonemaster</dd> 
<dt>UNIXPATH</dt> 
<dd>Default value: $GNUNET_USER_RUNTIME_DIR/gnunet-service-zonemaster.sock</dd> 
<dt>PORT</dt> 
<dd>Default value: 2123</dd> 
<dt>UNIX_MATCH_UID</dt> 
<dd>Do we require users that want to access GNS to run this process (usually not a good idea)? <p>Default value: NO</p> </dd> 
<dt>UNIX_MATCH_GID</dt> 
<dd>Do we require users that want to access GNS to be in the 'gnunet' group? <p>Default value: NO</p> </dd> 
<dt>MAX_PARALLEL_BACKGROUND_QUERIES</dt> 
<dd>How many queries is GNS allowed to perform in the background at the same time? <p>Default value: 1000</p> </dd> 
<dt>ZONE_PUBLISH_TIME_WINDOW</dt> 
<dd>How frequently do we try to publish our full zone? <p>Default value: 4 h</p> </dd> 
<dt>USE_CACHE</dt> 
<dd>Using caching or always ask DHT? <p>Default value: YES</p> </dd> 
<dt>PREFIX</dt> <dd style="width: auto;"> </dd>
</dl> <h3>ZONEMASTER-MONITOR</h3>
<dl> 
<dt>START_ON_DEMAND</dt> 
<dd>Default value: YES</dd> 
<dt>IMMEDIATE_START</dt> 
<dd>Default value: YES</dd> 
<dt>HOSTNAME</dt> 
<dd>Default value: localhost</dd> 
<dt>BINARY</dt> 
<dd>Default value: gnunet-service-zonemaster-monitor</dd> 
<dt>UNIXPATH</dt> 
<dd>Default value: $GNUNET_USER_RUNTIME_DIR/gnunet-service-zonemaster-monitor.sock</dd> 
<dt>PORT</dt> 
<dd>Default value: 2124</dd> 
<dt>UNIX_MATCH_UID</dt> 
<dd>Do we require users that want to access GNS to run this process (usually not a good idea)? <p>Default value: NO</p> </dd> 
<dt>UNIX_MATCH_GID</dt> 
<dd>Do we require users that want to access GNS to be in the 'gnunet' group? <p>Default value: <code>NO</code></p> </dd>
</dl> <h2>EXAMPLES</h2>
<p>This example is a simple way to get started, using a server that has a known list of peers to get you started. Most users will be behind a firewall on IPv4, as such NAT is enabled. Please remember to change your IP address to the actual external address for your usage.</p> <pre>[hostlist]
OPTIONS = -b -e

[nat]
BEHIND_NAT = YES
ENABLE_UPNP = YES
DISABLEV6 = YES
EXTERNAL_ADDRESS = 157.166.249.10

[arm]
START_SYSTEM_SERVICES = YES
START_USER_SERVICES = NO</pre> <h2>FILES</h2>
<p>~gnunet/.config/gnunet.conf GNUnet system-user configuration file $HOME/.config/gnunet.conf User specific GNUnet configuration file /etc/gnunet.conf Systemwide GNUnet configuration file $GNUNET_PREFIX/share/gnunet/config.d/ GNUnet configuration directory with all default option values</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-env/">env</a>(1), <a href="/docs/linux/man/1-gnunet-arm/">gnunet-arm</a>(1), gnunet-setup(1), <a href="/docs/linux/man/3-strftime/">strftime</a>(3).</p>
<p>The full documentation for gnunet is maintained as a Texinfo manual. If the <a href="/docs/linux/man/1-info/">info</a>(1) and gnunet programs are properly installed at your site, the command</p>

<p><code>info gnunet</code></p>
<p>should give you access to the complete handbook,</p>

<p><code>info gnunet-c-tutorial</code></p>
<p>will give you access to a tutorial for developers.</p>
<p>Depending on your installation, this information is also available in gnunet(7) and gnunet-c-tutorial(7).</p> <h2>BUGS</h2>
<p>Report bugs by using <a href="https://bugs.gnunet.org">https://bugs.gnunet.org</a> or by sending electronic mail to &lt;<a href="mailto:gnunet-developers@gnu.org">gnunet-developers@gnu.org</a>&gt;.</p>
