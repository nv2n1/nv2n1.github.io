---
title: "ceph(8)"
name: "ceph"
section: "8"
letter: "c"
url: "/docs/linux/man/8-ceph/"
description: "ceph – ceph administration tool"
---

<p>ceph – ceph administration tool</p> <h2>SYNOPSIS</h2>
<pre><code>ceph auth [ add | caps | del | export | get | get-key | get-or-create | get-or-create-key | import | list | print-key | print_key ] ...
ceph compact
ceph config [ dump | ls | help | get | show | show-with-defaults | set | rm | log | reset | assimilate-conf | generate-minimal-conf ] ...
ceph config-key [ rm | exists | get | ls | dump | set ] ...
ceph daemon &lt;name&gt; | &lt;path&gt; &lt;command&gt; ...
ceph daemonperf &lt;name&gt; | &lt;path&gt; [ interval [ count ] ]
ceph df {detail}
ceph fs [ add_data_pool | authorize | dump | feature ls | flag set | get | ls | lsflags | new | rename | reset | required_client_features add | required_client_features rm | rm | rm_data_pool | set | swap ] ...
ceph fsid
ceph health {detail}
ceph injectargs &lt;injectedargs&gt; [ &lt;injectedargs&gt;... ]
ceph log &lt;logtext&gt; [ &lt;logtext&gt;... ]
ceph mds [ compat | fail | rm | rmfailed | set_state | stat | repaired ] ...
ceph mon [ add | dump | enable_stretch_mode | getmap | remove | stat ] ...
ceph osd [ blocklist | blocked-by | create | new | deep-scrub | df | down | dump | erasure-code-profile | find | getcrushmap | getmap | getmaxosd | in | ls | lspools | map | metadata | ok-to-stop | ok-to-upgrade | out | pause | perf | pg-temp | force-create-pg | primary-affinity | primary-temp | repair | reweight | reweight-by-pg | rm | destroy | purge | safe-to-destroy | scrub | set | setcrushmap | setmaxosd  | stat | tree | unpause | unset ] ...
ceph osd crush [ add | add-bucket | create-or-move | dump | get-tunable | link | move | remove | rename-bucket | reweight | reweight-all | reweight-subtree | rm | rule | set | set-tunable | show-tunables | tunables | unlink ] ...
ceph osd pool [ create | delete | get | get-quota | ls | mksnap | rename | rmsnap | set | set-quota | stats ] ...
ceph osd pool application [ disable | enable | get | rm | set ] ...
ceph osd tier [ add | add-cache | cache-mode | remove | remove-overlay | set-overlay ] ...
ceph pg [ debug | deep-scrub | dump | dump_json | dump_pools_json | dump_stuck | getmap | ls | ls-by-osd | ls-by-pool | ls-by-primary | map | repair | scrub | stat ] ...
ceph quorum_status
ceph report { &lt;tags&gt; [ &lt;tags&gt;... ] }
ceph status
ceph sync force {--yes-i-really-mean-it} {--i-know-what-i-am-doing}
ceph tell &lt;name (type.id)&gt; &lt;command&gt; [options...]
ceph tell &lt;pgid&gt; &lt;command&gt; [options...]
ceph version</code></pre><h2>DESCRIPTION</h2>
<p><b>ceph</b> is a control utility which is used for manual deployment and maintenance of a Ceph cluster. It provides a diverse set of commands that allows deployment of monitors, OSDs, placement groups, MDS and overall maintenance, administration of the cluster.</p> <h2>COMMANDS</h2> <h3>auth</h3>
<p>Manage authentication keys. It is used for adding, removing, exporting or updating of authentication keys for a particular entity such as a monitor or OSD. It uses some additional subcommands.</p>
<p>Subcommand <b>add</b> adds authentication info for a particular entity from input file, or random key if no input is given and/or any caps specified in the command.</p>
<p>Usage:</p> 
<pre>ceph auth add [--key-type=&lt;cipher&gt;] &lt;entity&gt; {&lt;caps&gt; [&lt;caps&gt;...]}
</pre>
<p>No key information is output. If <b>--key-type</b> is omitted, the cluster's preferred cipher is used.</p>
<p>Subcommand <b>caps</b> updates caps for <b>name</b> from caps specified in the command.</p>
<p>Usage:</p> 
<pre>ceph auth caps &lt;entity&gt; &lt;caps&gt; [&lt;caps&gt;...]
</pre>
<p>Subcommand <b>del</b> deletes all caps for <b>name</b>.</p>
<p>Usage:</p> 
<pre>ceph auth del &lt;entity&gt;
</pre>
<p>Subcommand <b>export</b> writes keyring for requested entity, or master keyring if none given.</p>
<p>Usage:</p> 
<pre>ceph auth export {&lt;entity&gt;}
</pre>
<p>Subcommand <b>get</b> writes keyring file with requested key.</p>
<p>Usage:</p> 
<pre>ceph auth get &lt;entity&gt;
</pre>
<p>Subcommand <b>get-key</b> displays requested key.</p>
<p>Usage:</p> 
<pre>ceph auth get-key &lt;entity&gt;
</pre>
<p>Subcommand <b>get-or-create</b> adds authentication info for a particular entity from input file, or random key if no input given and/or any caps specified in the command.</p>
<p>Usage:</p> 
<pre>ceph auth get-or-create [--key-type=&lt;cipher&gt;] &lt;entity&gt; {&lt;caps&gt; [&lt;caps&gt;...]}
</pre>
<p>The output is the new key in the <b>.ini</b> file format. If <b>--key-type</b> is omitted, the cluster's preferred cipher is used.</p>
<p>Subcommand <b>get-or-create-key</b> gets or adds key for <b>name</b> from system/caps pairs specified in the command. If key already exists, any given caps must match the existing caps for that key.</p>
<p>Usage:</p> 
<pre>ceph auth get-or-create-key &lt;entity&gt; {&lt;caps&gt; [&lt;caps&gt;...]}
</pre>
<p>The output is the new key in plain text. If <b>--key-type</b> is omitted, the cluster's preferred cipher is used.</p>
<p>Subcommand <b>import</b> reads keyring from input file.</p>
<p>Usage:</p> 
<pre>ceph auth import
</pre>
<p>Subcommand <b>ls</b> lists authentication state.</p>
<p>Usage:</p> 
<pre>ceph auth ls
</pre>
<p>Subcommand <b>print-key</b> displays requested key.</p>
<p>Usage:</p> 
<pre>ceph auth print-key &lt;entity&gt;
</pre>
<p>Subcommand <b>print_key</b> displays requested key.</p>
<p>Usage:</p> 
<pre>ceph auth print_key &lt;entity&gt;
</pre>
<p>Subcommand <b>rotate</b> rotates the key for the given entity.</p>
<p>Usage:</p> 
<pre>ceph auth rotate [--key-type=&lt;cipher&gt;] &lt;entity&gt;
</pre>
<p>The output is the new key in the <b>.ini</b> file format. If <b>--key-type</b> is omitted, the cluster's preferred cipher is used.</p>
<p>Subcommand <b>dump-keys</b> dumps the entire key database including rotating service keys.</p>
<p>Usage:</p> 
<pre>ceph --format=json auth dump-keys
</pre>
<p>The output format must be <b>json</b> or <b>json-pretty</b>.</p>
<p>Subcommand <b>wipe-rotating-service-keys</b> wipes all rotating service keys and forces the Monitors to refresh all keys. <b>Do not</b> run this command without understanding its full effects and purpose. Consult the Ceph documentation for more information.</p>
<p>Usage:</p> 
<pre>ceph auth wipe-rotating-service-keys
</pre>
<h3>compact</h3>
<p>Causes compaction of monitor's RocksDB storage.</p>
<p>Usage:</p> 
<pre>ceph compact
</pre>
<h3>config</h3>
<p>Configure the cluster. By default, Ceph daemons and clients retrieve their configuration options from monitor when they start, and are updated if any of the tracked options is changed at run time. It uses following additional subcommand.</p>
<p>Subcommand <b>dump</b> to dump all options for the cluster</p>
<p>Usage:</p> 
<pre>ceph config dump
</pre>
<p>Subcommand <b>ls</b> to list all option names for the cluster</p>
<p>Usage:</p> 
<pre>ceph config ls
</pre>
<p>Subcommand <b>help</b> to describe the specified configuration option</p>
<p>Usage:</p> 
<pre>ceph config help &lt;option&gt;
</pre>
<p>Subcommand <b>get</b> to dump the option(s) for the specified entity.</p>
<p>Usage:</p> 
<pre>ceph config get &lt;who&gt; {&lt;option&gt;}
</pre>
<p>Subcommand <b>show</b> to display the running configuration of the specified entity. Please note, unlike <b>get</b>, which only shows the options managed by monitor, <b>show</b> displays all the configurations being actively used. These options are pulled from several sources, for instance, the compiled-in default value, the monitor's configuration database, <b>ceph.conf</b> file on the host. The options can even be overridden at runtime. So, there is chance that the configuration options in the output of <b>show</b> could be different from those in the output of <b>get</b>.</p>
<p>Usage:</p> 
<pre>ceph config show {&lt;who&gt;}
</pre>
<p>Subcommand <b>show-with-defaults</b> to display the running configuration along with the compiled-in defaults of the specified entity</p>
<p>Usage:</p> 
<pre>ceph config show {&lt;who&gt;}
</pre>
<p>Subcommand <b>set</b> to set an option for one or more specified entities</p>
<p>Usage:</p> 
<pre>ceph config set &lt;who&gt; &lt;option&gt; &lt;value&gt; {--force}
</pre>
<p>Subcommand <b>rm</b> to clear an option for one or more entities</p>
<p>Usage:</p> 
<pre>ceph config rm &lt;who&gt; &lt;option&gt;
</pre>
<p>Subcommand <b>log</b> to show recent history of config changes. If <i>count</i> option is omitted it defaults to 10.</p>
<p>Usage:</p> 
<pre>ceph config log {&lt;count&gt;}
</pre>
<p>Subcommand <b>reset</b> to revert configuration to the specified historical version</p>
<p>Usage:</p> 
<pre>ceph config reset &lt;version&gt;
</pre>
<p>Subcommand <b>assimilate-conf</b> to assimilate options from stdin, and return a new, minimal conf file</p>
<p>Usage:</p> 
<pre>ceph config assimilate-conf -i &lt;input-config-path&gt; &gt; &lt;output-config-path&gt;
ceph config assimilate-conf &lt; &lt;input-config-path&gt;
</pre>
<p>Subcommand <b>generate-minimal-conf</b> to generate a minimal <b>ceph.conf</b> file, which can be used for bootstrapping a daemon or a client.</p>
<p>Usage:</p> 
<pre>ceph config generate-minimal-conf &gt; &lt;minimal-config-path&gt;
</pre>
<h3>config-key</h3>
<p>Manage configuration key. Config-key is a general purpose key/value service offered by the monitors. This service is mainly used by Ceph tools and daemons for persisting various settings. Among which, ceph-mgr modules uses it for storing their options. It uses some additional subcommands.</p>
<p>Subcommand <b>rm</b> deletes configuration key.</p>
<p>Usage:</p> 
<pre>ceph config-key rm &lt;key&gt;
</pre>
<p>Subcommand <b>exists</b> checks for configuration keys existence.</p>
<p>Usage:</p> 
<pre>ceph config-key exists &lt;key&gt;
</pre>
<p>Subcommand <b>get</b> gets the configuration key.</p>
<p>Usage:</p> 
<pre>ceph config-key get &lt;key&gt;
</pre>
<p>Subcommand <b>ls</b> lists configuration keys.</p>
<p>Usage:</p> 
<pre>ceph config-key ls
</pre>
<p>Subcommand <b>dump</b> dumps configuration keys and values.</p>
<p>Usage:</p> 
<pre>ceph config-key dump
</pre>
<p>Subcommand <b>set</b> puts configuration key and value.</p>
<p>Usage:</p> 
<pre>ceph config-key set &lt;key&gt; {&lt;val&gt;}
</pre>
<h3>daemon</h3>
<p>Submit admin-socket commands.</p>
<p>Usage:</p> 
<pre>ceph daemon {daemon_name|socket_path} {command} ...
</pre>
<p>Example:</p> 
<pre>ceph daemon osd.0 help
</pre>
<h3>daemonperf</h3>
<p>Watch performance counters from a Ceph daemon.</p>
<p>Usage:</p> 
<pre>ceph daemonperf {daemon_name|socket_path} [{interval} [{count}]]
</pre>
<h3>df</h3>
<p>Show cluster's free space status.</p>
<p>Usage:</p> 
<pre>ceph df {detail}
</pre>
<h3>features</h3>
<p>Show the releases and features of all connected daemons and clients connected to the cluster, along with the numbers of them in each bucket grouped by the corresponding features/releases. Each release of Ceph supports a different set of features, expressed by the features bitmask. New cluster features require that clients support the feature, or else they are not allowed to connect to these new features. As new features or capabilities are enabled after an upgrade, older clients are prevented from connecting.</p>
<p>Usage:</p> 
<pre>ceph features
</pre>
<h3>fs</h3>
<p>Manage cephfs file systems. It uses some additional subcommands.</p>
<p>Subcommand <b>add_data_pool</b> adds an new data pool to the FS. Ths pool can be used for file layouts as an alternate location to store the file data.</p>
<p>Usage:</p> 
<pre>ceph fs add_data_pool &lt;fs-name&gt; &lt;pool name/id&gt;
</pre>
<p>Subcommand <b>authorize</b> creates a new client (if the client doesn't exists on the cluster) that will be authorized for the given path in <b>&lt;fs_name&gt;</b>. Pass <b>/</b> to authorize for the entire FS. <b>&lt;perms&gt;</b> below can be <b>r</b>, <b>rw</b> or <b>rwp</b>.</p>
<p>Running it for an existing client can grant the client a new capability (capability for a different CephFS on the same cluster or for a different path on the same CephFS). Or it can also change read/write permission in the capability that client already holds.</p>
<p>Usage:</p> 
<pre>ceph fs authorize [--key-type=&lt;cipher&gt;] &lt;fs_name&gt; client.&lt;client_id&gt; &lt;path&gt; &lt;perms&gt; [&lt;path&gt; &lt;perms&gt;...]
</pre>
<p>The output is the new key in the <b>.ini</b> file format with caps. If <b>--key-type</b> is omitted, the cluster's preferred cipher is used.</p>
<p>Subcommand <b>dump</b> displays the FSMap at the given epoch (default: current). This includes all file system settings, MDS daemons and the ranks they hold and list of standby MDS daemons.</p>
<p>Usage:</p> 
<pre>ceph fs dump [epoch]
</pre>
<p>Subcommand <b>feature ls</b> lists all CephFS features supported by current version of Ceph.</p>
<p>Usage:</p> 
<pre>ceph fs feature ls
</pre>
<p>Subcommand <b>flag set</b> sets a global CephFS flag. Right now the only flag is <b>enable_multiple</b> which allows multiple CephFSs on a Ceph cluster.</p>
<p>Usage:</p> 
<pre>ceph fs flag set &lt;flag-name&gt; &lt;flag-val&gt; --yes-i-really-mean-it
</pre>
<p>Subcommand <b>get</b> displays the information about FS, including settings and ranks. Information printed here in subset of same information from the <b>fs dump</b> command.</p>
<p>Usage:</p> 
<pre>ceph fs get &lt;fs-name&gt;
</pre>
<p>Subcommand <b>ls</b> to list file systems</p>
<p>Usage:</p> 
<pre>ceph fs ls
</pre>
<p>Subcommand <b>lsflags</b> displays all the flags set on the given FS.</p>
<p>Usage:</p> 
<pre>ceph fs lsflags &lt;fs-name&gt;
</pre>
<p>Subcommand <b>new</b> to make a new file system using named pools &lt;metadata&gt; and &lt;data&gt;</p>
<p>Usage:</p> 
<pre>ceph fs new &lt;fs_name&gt; &lt;metadata&gt; &lt;data&gt;
</pre>
<p>Subcommand <b>rename</b> assigns a new name to CephFS and also updates application tags on the pools of this CephFS.</p>
<p>Usage:</p> 
<pre>ceph fs rename &lt;fs-name&gt; &lt;new-fs-name&gt; {--yes-i-really-mean-it}
</pre>
<p>Subcommand <b>required_client_features</b> disables a client that doesn't possess a certain feature from connecting. This subcommand has two subcommands, one to add a requirement and other to remove the requirement.</p>
<p>Usage:</p> 
<pre>ceph fs required_client_features &lt;fs name&gt; add &lt;feature-name&gt;
ceph fs required_client_features &lt;fs name&gt; rm &lt;feature-name&gt;
</pre>
<p>Subcommand <b>reset</b> is used for disaster recovery only: reset to a single-MDS map</p>
<p>Usage:</p> 
<pre>ceph fs reset &lt;fs_name&gt; {--yes-i-really-mean-it}
</pre>
<p>Subcommand <b>rm</b> to disable the named file system</p>
<p>Usage:</p> 
<pre>ceph fs rm &lt;fs_name&gt; {--yes-i-really-mean-it}
</pre>
<p>Subcommand <b>rm_data_pool</b> removes the specified pool from FS's list of data pools. File data on this pool will become unavailable. Default data pool cannot be removed.</p>
<p>Usage:</p> 
<pre>ceph fs rm_data_pool &lt;fs-name&gt; &lt;pool name/id&gt;
</pre>
<p>Subcommand <b>set</b> sets or updates a FS setting value for given FS name.</p>
<p>Usage:</p> 
<pre>ceph fs set &lt;fs-name&gt; &lt;fs-setting&gt; &lt;value&gt;
</pre>
<p>Subcommand <b>swap</b> swaps the names of two Ceph file system and updates application tags on the pool of the file systems accordingly. Optionally, FSIDs of the filesystems can also be swapped along with names by passing <b>--swap-fscids</b>.</p>
<p>Usage:</p> 
<pre>ceph fs swap &lt;fs1-name&gt; &lt;fs1-id&gt; &lt;fs2-name&gt; &lt;fs2-id&gt; [--swap-fscids] {--yes-i-really-meant-it}
</pre>
<h3>fsid</h3>
<p>Show cluster's FSID/UUID.</p>
<p>Usage:</p> 
<pre>ceph fsid
</pre>
<h3>health</h3>
<p>Show cluster's health.</p>
<p>Usage:</p> 
<pre>ceph health {detail}
</pre>
<h3>heap</h3>
<p>Show heap usage info (available only if compiled with tcmalloc)</p>
<p>Usage:</p> 
<pre>ceph tell &lt;name (type.id)&gt; heap dump|start_profiler|stop_profiler|stats
</pre>
<p>Subcommand <b>release</b> to make TCMalloc to releases no-longer-used memory back to the kernel at once.</p>
<p>Usage:</p> 
<pre>ceph tell &lt;name (type.id)&gt; heap release
</pre>
<p>Subcommand <b>(get|set)_release_rate</b> get or set the TCMalloc memory release rate. TCMalloc releases no-longer-used memory back to the kernel gradually. the rate controls how quickly this happens. Increase this setting to make TCMalloc to return unused memory more frequently. 0 means never return memory to system, 1 means wait for 1000 pages after releasing a page to system. It is <b>1.0</b> by default..</p>
<p>Usage:</p> 
<pre>ceph tell &lt;name (type.id)&gt; heap get_release_rate|set_release_rate {&lt;val&gt;}
</pre>
<h3>injectargs</h3>
<p>Inject configuration arguments into monitor.</p>
<p>Usage:</p> 
<pre>ceph injectargs &lt;injected_args&gt; [&lt;injected_args&gt;...]
</pre>
<h3>log</h3>
<p>Log supplied text to the monitor log.</p>
<p>Usage:</p> 
<pre>ceph log &lt;logtext&gt; [&lt;logtext&gt;...]
</pre>
<h3>mds</h3>
<p>Manage metadata server configuration and administration. It uses some additional subcommands.</p>
<p>Subcommand <b>compat</b> manages compatible features. It uses some additional subcommands.</p>
<p>Subcommand <b>rm_compat</b> removes compatible feature.</p>
<p>Usage:</p> 
<pre>ceph mds compat rm_compat &lt;int[0-]&gt;
</pre>
<p>Subcommand <b>rm_incompat</b> removes incompatible feature.</p>
<p>Usage:</p> 
<pre>ceph mds compat rm_incompat &lt;int[0-]&gt;
</pre>
<p>Subcommand <b>show</b> shows mds compatibility settings.</p>
<p>Usage:</p> 
<pre>ceph mds compat show
</pre>
<p>Subcommand <b>fail</b> forces mds to status fail.</p>
<p>Usage:</p> 
<pre>ceph mds fail &lt;role|gid&gt;
</pre>
<p>Subcommand <b>rm</b> removes inactive mds.</p>
<p>Usage:</p> 
<pre>ceph mds rm &lt;int[0-]&gt; &lt;name&gt; (type.id)&gt;
</pre>
<p>Subcommand <b>rmfailed</b> removes failed mds.</p>
<p>Usage:</p> 
<pre>ceph mds rmfailed &lt;int[0-]&gt;
</pre>
<p>Subcommand <b>set_state</b> sets mds state of &lt;gid&gt; to &lt;numeric-state&gt;.</p>
<p>Usage:</p> 
<pre>ceph mds set_state &lt;int[0-]&gt; &lt;int[0-20]&gt;
</pre>
<p>Subcommand <b>stat</b> shows MDS status.</p>
<p>Usage:</p> 
<pre>ceph mds stat
</pre>
<p>Subcommand <b>repaired</b> mark a damaged MDS rank as no longer damaged.</p>
<p>Usage:</p> 
<pre>ceph mds repaired &lt;role&gt;
</pre>
<h3>mon</h3>
<p>Manage monitor configuration and administration. It uses some additional subcommands.</p>
<p>Subcommand <b>add</b> adds new monitor named &lt;name&gt; at &lt;addr&gt;.</p>
<p>Usage:</p> 
<pre>ceph mon add &lt;name&gt; &lt;IPaddr[:port]&gt;
</pre>
<p>Subcommand <b>dump</b> dumps formatted monmap (optionally from epoch)</p>
<p>Usage:</p> 
<pre>ceph mon dump {&lt;int[0-]&gt;}
</pre>
<p>Subcommand <b>getmap</b> gets monmap.</p>
<p>Usage:</p> 
<pre>ceph mon getmap {&lt;int[0-]&gt;}
</pre>
<p>Subcommand <b>enable_stretch_mode</b> enables stretch mode, changing the peering rules and failure handling on all pools. For a given PG to successfully peer and be marked active, <b>min_size</b> replicas will now need to be active under all (currently two) CRUSH buckets of type &lt;dividing_bucket&gt;.</p>
<p>&lt;tiebreaker_mon&gt; is the tiebreaker mon to use if a network split happens.</p>
<p>&lt;dividing_bucket&gt; is the bucket type across which to stretch. This will typically be <b>datacenter</b> or other CRUSH hierarchy bucket type that denotes physically or logically distant subdivisions.</p>
<p>&lt;new_crush_rule&gt; will be set as CRUSH rule for all pools.</p>
<p>Usage:</p> 
<pre>ceph mon enable_stretch_mode &lt;tiebreaker_mon&gt; &lt;new_crush_rule&gt; &lt;dividing_bucket&gt;
</pre>
<p>Subcommand <b>remove</b> removes monitor named &lt;name&gt;.</p>
<p>Usage:</p> 
<pre>ceph mon remove &lt;name&gt;
</pre>
<p>Subcommand <b>stat</b> summarizes monitor status.</p>
<p>Usage:</p> 
<pre>ceph mon stat
</pre>
<p>Subcommand <b>set</b> sets various Monitor map settings.</p>
<p>Usage:</p> 
<pre>ceph mon set &lt;name&gt; &lt;value&gt;
</pre>
<p>Valid names include <b>auth_service_cipher</b>, <b>auth_allowed_ciphers</b>, and <b>auth_preferred_cipher</b>. The meaning of these settings and the valid values are as described in <b>monmaptool(8)</b>.</p> <h3>mgr</h3>
<p>Ceph manager daemon configuration and management.</p>
<p>Subcommand <b>dump</b> dumps the latest MgrMap, which describes the active and standby manager daemons.</p>
<p>Usage:</p> 
<pre>ceph mgr dump
</pre>
<p>Subcommand <b>fail</b> will mark a manager daemon as failed, removing it from the manager map. If it is the active manager daemon a standby will take its place.</p>
<p>Usage:</p> 
<pre>ceph mgr fail &lt;name&gt;
</pre>
<p>Subcommand <b>module ls</b> will list currently enabled manager modules (plugins).</p>
<p>Usage:</p> 
<pre>ceph mgr module ls
</pre>
<p>Subcommand <b>module enable</b> will enable a manager module. Available modules are included in MgrMap and visible via <b>mgr dump</b>.</p>
<p>Usage:</p> 
<pre>ceph mgr module enable &lt;module&gt;
</pre>
<p>Subcommand <b>module disable</b> will disable an active manager module.</p>
<p>Usage:</p> 
<pre>ceph mgr module disable &lt;module&gt;
</pre>
<p>Subcommand <b>metadata</b> will report metadata about all manager daemons or, if the name is specified, a single manager daemon.</p>
<p>Usage:</p> 
<pre>ceph mgr metadata [name]
</pre>
<p>Subcommand <b>versions</b> will report a count of running daemon versions.</p>
<p>Usage:</p> 
<pre>ceph mgr versions
</pre>
<p>Subcommand <b>count-metadata</b> will report a count of any daemon metadata field.</p>
<p>Usage:</p> 
<pre>ceph mgr count-metadata &lt;field&gt;
</pre>
<h3>osd</h3>
<p>Manage OSD configuration and administration. It uses some additional subcommands.</p>
<p>Subcommand <b>blocklist</b> manage blocklisted clients. It uses some additional subcommands.</p>
<p>Subcommand <b>add</b> add &lt;addr&gt; to blocklist (optionally until &lt;expire&gt; seconds from now)</p>
<p>Usage:</p> 
<pre>ceph osd blocklist add &lt;EntityAddr&gt; {&lt;float[0.0-]&gt;}
</pre>
<p>Subcommand <b>ls</b> show blocklisted clients</p>
<p>Usage:</p> 
<pre>ceph osd blocklist ls
</pre>
<p>Subcommand <b>rm</b> remove &lt;addr&gt; from blocklist</p>
<p>Usage:</p> 
<pre>ceph osd blocklist rm &lt;EntityAddr&gt;
</pre>
<p>Subcommand <b>blocked-by</b> prints a histogram of which OSDs are blocking their peers</p>
<p>Usage:</p> 
<pre>ceph osd blocked-by
</pre>
<p>Subcommand <b>create</b> creates new osd (with optional UUID and ID).</p>
<p>This command is DEPRECATED as of the Luminous release, and will be removed in a future release.</p>
<p>Subcommand <b>new</b> should instead be used.</p>
<p>Usage:</p> 
<pre>ceph osd create {&lt;uuid&gt;} {&lt;id&gt;}
</pre>
<p>Subcommand <b>new</b> can be used to create a new OSD or to recreate a previously destroyed OSD with a specific <i>id</i>. The new OSD will have the specified <i>uuid</i>, and the command expects a JSON file containing the base64 CephX key for auth entity <i>client.osd.&lt;id&gt;</i>, as well as optional base64 CephX key for dm-crypt lockbox access and a dm-crypt key. Specifying a dm-crypt requires specifying the accompanying lockbox CephX key.</p>
<p>Usage:</p> 
<pre>ceph osd new {&lt;uuid&gt;} {&lt;id&gt;} -i {&lt;params.json&gt;}
</pre>
<p>The parameters JSON file is optional but if provided, is expected to maintain a form of the following format:</p> 
<pre>{
    &quot;cephx_secret&quot;: &quot;AQBWtwhZdBO5ExAAIDyjK2Bh16ZXylmzgYYEjg==&quot;,
    &quot;crush_device_class&quot;: &quot;myclass&quot;
}
</pre>
<p>Or:</p> 
<pre>{
    &quot;cephx_secret&quot;: &quot;AQBWtwhZdBO5ExAAIDyjK2Bh16ZXylmzgYYEjg==&quot;,
    &quot;cephx_lockbox_secret&quot;: &quot;AQDNCglZuaeVCRAAYr76PzR1Anh7A0jswkODIQ==&quot;,
    &quot;dmcrypt_key&quot;: &quot;&lt;dm-crypt key&gt;&quot;,
    &quot;crush_device_class&quot;: &quot;myclass&quot;
}
</pre>
<p>Or:</p> 
<pre>{
    &quot;crush_device_class&quot;: &quot;myclass&quot;
}
</pre>
<p>The &quot;crush_device_class&quot; property is optional. If specified, it will set the initial CRUSH device class for the new OSD.</p>
<p>Subcommand <b>crush</b> is used for CRUSH management. It uses some additional subcommands.</p>
<p>Subcommand <b>add</b> adds or updates crushmap position and weight for &lt;name&gt; with &lt;weight&gt; and location &lt;args&gt;.</p>
<p>Usage:</p> 
<pre>ceph osd crush add &lt;osdname (id|osd.id)&gt; &lt;float[0.0-]&gt; &lt;args&gt; [&lt;args&gt;...]
</pre>
<p>Subcommand <b>add-bucket</b> adds no-parent (probably root) crush bucket &lt;name&gt; of type &lt;type&gt;.</p>
<p>Usage:</p> 
<pre>ceph osd crush add-bucket &lt;name&gt; &lt;type&gt;
</pre>
<p>Subcommand <b>create-or-move</b> creates entry or moves existing entry for &lt;name&gt; &lt;weight&gt; at/to location &lt;args&gt;.</p>
<p>Usage:</p> 
<pre>ceph osd crush create-or-move &lt;osdname (id|osd.id)&gt; &lt;float[0.0-]&gt; &lt;args&gt;
[&lt;args&gt;...]
</pre>
<p>Subcommand <b>dump</b> dumps crush map.</p>
<p>Usage:</p> 
<pre>ceph osd crush dump
</pre>
<p>Subcommand <b>get-tunable</b> get crush tunable straw_calc_version</p>
<p>Usage:</p> 
<pre>ceph osd crush get-tunable straw_calc_version
</pre>
<p>Subcommand <b>link</b> links existing entry for &lt;name&gt; under location &lt;args&gt;.</p>
<p>Usage:</p> 
<pre>ceph osd crush link &lt;name&gt; &lt;args&gt; [&lt;args&gt;...]
</pre>
<p>Subcommand <b>move</b> moves existing entry for &lt;name&gt; to location &lt;args&gt;.</p>
<p>Usage:</p> 
<pre>ceph osd crush move &lt;name&gt; &lt;args&gt; [&lt;args&gt;...]
</pre>
<p>Subcommand <b>remove</b> removes &lt;name&gt; from crush map (everywhere, or just at &lt;ancestor&gt;).</p>
<p>Usage:</p> 
<pre>ceph osd crush remove &lt;name&gt; {&lt;ancestor&gt;}
</pre>
<p>Subcommand <b>rename-bucket</b> renames bucket &lt;srcname&gt; to &lt;dstname&gt;</p>
<p>Usage:</p> 
<pre>ceph osd crush rename-bucket &lt;srcname&gt; &lt;dstname&gt;
</pre>
<p>Subcommand <b>reweight</b> change &lt;name&gt;'s weight to &lt;weight&gt; in crush map.</p>
<p>Usage:</p> 
<pre>ceph osd crush reweight &lt;name&gt; &lt;float[0.0-]&gt;
</pre>
<p>Subcommand <b>reweight-all</b> recalculate the weights for the tree to ensure they sum correctly</p>
<p>Usage:</p> 
<pre>ceph osd crush reweight-all
</pre>
<p>Subcommand <b>reweight-subtree</b> changes all leaf items beneath &lt;name&gt; to &lt;weight&gt; in crush map</p>
<p>Usage:</p> 
<pre>ceph osd crush reweight-subtree &lt;name&gt; &lt;weight&gt;
</pre>
<p>Subcommand <b>rm</b> removes &lt;name&gt; from crush map (everywhere, or just at &lt;ancestor&gt;).</p>
<p>Usage:</p> 
<pre>ceph osd crush rm &lt;name&gt; {&lt;ancestor&gt;}
</pre>
<p>Subcommand <b>rule</b> is used for creating crush rules. It uses some additional subcommands.</p>
<p>Subcommand <b>create-erasure</b> creates crush rule &lt;name&gt; for erasure coded pool created with &lt;profile&gt; (default default).</p>
<p>Usage:</p> 
<pre>ceph osd crush rule create-erasure &lt;name&gt; {&lt;profile&gt;}
</pre>
<p>Subcommand <b>create-simple</b> creates crush rule &lt;name&gt; to start from &lt;root&gt;, replicate across buckets of type &lt;type&gt;, using a choose mode of &lt;firstn|indep&gt; (default firstn; indep best for erasure pools).</p>
<p>Usage:</p> 
<pre>ceph osd crush rule create-simple &lt;name&gt; &lt;root&gt; &lt;type&gt; {firstn|indep}
</pre>
<p>Subcommand <b>dump</b> dumps crush rule &lt;name&gt; (default all).</p>
<p>Usage:</p> 
<pre>ceph osd crush rule dump {&lt;name&gt;}
</pre>
<p>Subcommand <b>ls</b> lists crush rules.</p>
<p>Usage:</p> 
<pre>ceph osd crush rule ls
</pre>
<p>Subcommand <b>rm</b> removes crush rule &lt;name&gt;.</p>
<p>Usage:</p> 
<pre>ceph osd crush rule rm &lt;name&gt;
</pre>
<p>Subcommand <b>set</b> used alone, sets crush map from input file.</p>
<p>Usage:</p> 
<pre>ceph osd crush set
</pre>
<p>Subcommand <b>set</b> with osdname/osd.id update crushmap position and weight for &lt;name&gt; to &lt;weight&gt; with location &lt;args&gt;.</p>
<p>Usage:</p> 
<pre>ceph osd crush set &lt;osdname (id|osd.id)&gt; &lt;float[0.0-]&gt; &lt;args&gt; [&lt;args&gt;...]
</pre>
<p>Subcommand <b>set-tunable</b> set crush tunable &lt;tunable&gt; to &lt;value&gt;. The only tunable that can be set is straw_calc_version.</p>
<p>Usage:</p> 
<pre>ceph osd crush set-tunable straw_calc_version &lt;value&gt;
</pre>
<p>Subcommand <b>show-tunables</b> shows current crush tunables.</p>
<p>Usage:</p> 
<pre>ceph osd crush show-tunables
</pre>
<p>Subcommand <b>tree</b> shows the crush buckets and items in a tree view.</p>
<p>Usage:</p> 
<pre>ceph osd crush tree
</pre>
<p>Subcommand <b>tunables</b> sets crush tunables values to &lt;profile&gt;.</p>
<p>Usage:</p> 
<pre>ceph osd crush tunables legacy|argonaut|bobtail|firefly|hammer|optimal|default
</pre>
<p>Subcommand <b>unlink</b> unlinks &lt;name&gt; from crush map (everywhere, or just at &lt;ancestor&gt;).</p>
<p>Usage:</p> 
<pre>ceph osd crush unlink &lt;name&gt; {&lt;ancestor&gt;}
</pre>
<p>Subcommand <b>df</b> shows OSD utilization</p>
<p>Usage:</p> 
<pre>ceph osd df {plain|tree}
</pre>
<p>Subcommand <b>deep-scrub</b> initiates deep scrub on specified osd.</p>
<p>Usage:</p> 
<pre>ceph osd deep-scrub &lt;who&gt;
</pre>
<p>Subcommand <b>down</b> sets osd(s) &lt;id&gt; [&lt;id&gt;...] down.</p>
<p>Usage:</p> 
<pre>ceph osd down &lt;ids&gt; [&lt;ids&gt;...]
</pre>
<p>Subcommand <b>dump</b> prints summary of OSD map.</p>
<p>Usage:</p> 
<pre>ceph osd dump {&lt;int[0-]&gt;}
</pre>
<p>Subcommand <b>erasure-code-profile</b> is used for managing the erasure code profiles. It uses some additional subcommands.</p>
<p>Subcommand <b>get</b> gets erasure code profile &lt;name&gt;.</p>
<p>Usage:</p> 
<pre>ceph osd erasure-code-profile get &lt;name&gt;
</pre>
<p>Subcommand <b>ls</b> lists all erasure code profiles.</p>
<p>Usage:</p> 
<pre>ceph osd erasure-code-profile ls
</pre>
<p>Subcommand <b>rm</b> removes erasure code profile &lt;name&gt;.</p>
<p>Usage:</p> 
<pre>ceph osd erasure-code-profile rm &lt;name&gt;
</pre>
<p>Subcommand <b>set</b> creates erasure code profile &lt;name&gt; with [&lt;key[=value]&gt; ...] pairs. Add a --force at the end to override an existing profile (IT IS RISKY).</p>
<p>Usage:</p> 
<pre>ceph osd erasure-code-profile set &lt;name&gt; {&lt;profile&gt; [&lt;profile&gt;...]}
</pre>
<p>Subcommand <b>find</b> find osd &lt;id&gt; in the CRUSH map and shows its location.</p>
<p>Usage:</p> 
<pre>ceph osd find &lt;int[0-]&gt;
</pre>
<p>Subcommand <b>getcrushmap</b> gets CRUSH map.</p>
<p>Usage:</p> 
<pre>ceph osd getcrushmap {&lt;int[0-]&gt;}
</pre>
<p>Subcommand <b>getmap</b> gets OSD map.</p>
<p>Usage:</p> 
<pre>ceph osd getmap {&lt;int[0-]&gt;}
</pre>
<p>Subcommand <b>getmaxosd</b> shows largest OSD id.</p>
<p>Usage:</p> 
<pre>ceph osd getmaxosd
</pre>
<p>Subcommand <b>in</b> sets osd(s) &lt;id&gt; [&lt;id&gt;...] in.</p>
<p>Usage:</p> 
<pre>ceph osd in &lt;ids&gt; [&lt;ids&gt;...]
</pre>
<p>Subcommand <b>lost</b> marks osd as permanently lost. THIS DESTROYS DATA IF NO MORE REPLICAS EXIST, BE CAREFUL.</p>
<p>Usage:</p> 
<pre>ceph osd lost &lt;int[0-]&gt; {--yes-i-really-mean-it}
</pre>
<p>Subcommand <b>ls</b> shows all OSD ids.</p>
<p>Usage:</p> 
<pre>ceph osd ls {&lt;int[0-]&gt;}
</pre>
<p>Subcommand <b>lspools</b> lists pools.</p>
<p>Usage:</p> 
<pre>ceph osd lspools {&lt;int&gt;}
</pre>
<p>Subcommand <b>map</b> finds pg for &lt;object&gt; in &lt;pool&gt;.</p>
<p>Usage:</p> 
<pre>ceph osd map &lt;poolname&gt; &lt;objectname&gt;
</pre>
<p>Subcommand <b>metadata</b> fetches metadata for osd &lt;id&gt;.</p>
<p>Usage:</p> 
<pre>ceph osd metadata {int[0-]} (default all)
</pre>
<p>Subcommand <b>out</b> sets osd(s) &lt;id&gt; [&lt;id&gt;...] out.</p>
<p>Usage:</p> 
<pre>ceph osd out &lt;ids&gt; [&lt;ids&gt;...]
</pre>
<p>Subcommand <b>ok-to-stop</b> checks whether the list of OSD(s) can be stopped without immediately making data unavailable. That is, all data should remain readable and writeable, although data redundancy may be reduced as some PGs may end up in a degraded (but active) state. It will return a success code if it is okay to stop the OSD(s), or an error code and informative message if it is not or if no conclusion can be drawn at the current time. When <b>--max &lt;num&gt;</b> is provided, up to &lt;num&gt; OSDs IDs will return (including the provided OSDs) that can all be stopped simultaneously. This allows larger sets of stoppable OSDs to be generated easily by providing a single starting OSD and a max. Additional OSDs are drawn from adjacent locations in the CRUSH hierarchy.</p>
<p>Usage:</p> 
<pre>ceph osd ok-to-stop &lt;id&gt; [&lt;ids&gt;...] [--max &lt;num&gt;]
</pre>
<p>Subcommand <b>ok-to-upgrade</b> determines a safe set of OSDs found within the specified CRUSH bucket to upgrade simultaneously without impacting cluster data availability and with all data remaining readable and writeable. Data redundancy may be reduced with some PGs in degraded (but active) state. The command checks the Ceph version running on the OSDs against the specified version and filters those still needing upgrade. The command returns a success code if it finds a safe set of OSD(s) to upgrade and shows the list of OSD(s) in the response, or an error code and informative message otherwise or if no conclusion can be drawn.</p>
<p>The CRUSH bucket types passed to the command can be one of 'rack', 'chassis', 'host' or 'osd'. This restriction is to avoid performance issues with larger failure domains where the number of OSDs to check could be very high and to help manage failures if any during upgrades.</p>
<p>The expected format of the option <b>&lt;new_ceph_version_short&gt;</b> is the short form of the Ceph version string. The version string format is similar to the value of <b>ceph_version_short</b> key seen in the output of the <b>ceph osd metadata &lt;id&gt;</b> command where <b>id</b> is the OSD number.</p>
<p>When <b>--max &lt;num&gt;</b> is provided, the command returns up to <b>&lt;num&gt;</b> OSD IDs from the specified CRUSH bucket that can be safely stopped for simultaneous upgrade. This is useful when only a subset of OSDs within the bucket needs to be upgraded for performance or other reasons.</p>
<p>The command automatically determines a safe set of OSDs to upgrade found in the provided CRUSH bucket. If not all OSDs in the CRUSH bucket can be upgraded simultaneously, the command uses the config option <b>mgr_osd_upgrade_check_convergence_factor</b> to progressively reduce the set of OSDs to check until a safe set is found. Note that the default value is on the higher side to help determine an optimal set of OSDs to upgrade. A higher convergence factor will help maximize the number of OSDs to upgrade at the cost of more iterations and time to find the set. The converse is true if a lower convergence factor is used. A lower value should be used only if the command is sluggish to respond.</p>
<p>Note that this command leverages the underlying logic of the <b>ok-to-stop</b> command. The key difference is that the <b>ok-to-upgrade</b> command operates strictly on the OSDs within the CRUSH bucket and, if possible, meets the <b>--max</b> criteria when specified.</p>
<p>Usage:</p> 
<pre>ceph osd ok-to-upgrade &lt;crush_bucket_name&gt; &lt;new_ceph_version_short&gt; [--max &lt;num&gt;]
</pre>
<p>Subcommand <b>pause</b> pauses osd.</p>
<p>Usage:</p> 
<pre>ceph osd pause
</pre>
<p>Subcommand <b>perf</b> prints dump of OSD perf summary stats.</p>
<p>Usage:</p> 
<pre>ceph osd perf
</pre>
<p>Subcommand <b>pg-temp</b> set pg_temp mapping pgid:[&lt;id&gt; [&lt;id&gt;...]] (developers only).</p>
<p>Usage:</p> 
<pre>ceph osd pg-temp &lt;pgid&gt; {&lt;id&gt; [&lt;id&gt;...]}
</pre>
<p>Subcommand <b>force-create-pg</b> forces creation of pg &lt;pgid&gt;.</p>
<p>Usage:</p> 
<pre>ceph osd force-create-pg &lt;pgid&gt;
</pre>
<p>Subcommand <b>pool</b> is used for managing data pools. It uses some additional subcommands.</p>
<p>Subcommand <b>create</b> creates pool.</p>
<p>Usage:</p> 
<pre>ceph osd pool create &lt;poolname&gt; {&lt;int[0-]&gt;} {&lt;int[0-]&gt;} {replicated|erasure}
{&lt;erasure_code_profile&gt;} {&lt;rule&gt;} {&lt;int&gt;} {--autoscale-mode=&lt;on,off,warn&gt;}
</pre>
<p>Subcommand <b>delete</b> deletes pool.</p>
<p>Usage:</p> 
<pre>ceph osd pool delete &lt;poolname&gt; {&lt;poolname&gt;} {--yes-i-really-really-mean-it}
</pre>
<p>Subcommand <b>get</b> gets pool parameter &lt;var&gt;.</p>
<p>Usage:</p> 
<pre>ceph osd pool get &lt;poolname&gt; size|min_size|pg_num|pgp_num|crush_rule|write_fadvise_dontneed
</pre>
<p>Only for tiered pools:</p> 
<pre>ceph osd pool get &lt;poolname&gt; hit_set_type|hit_set_period|hit_set_count|hit_set_fpp|
target_max_objects|target_max_bytes|cache_target_dirty_ratio|cache_target_dirty_high_ratio|
cache_target_full_ratio|cache_min_flush_age|cache_min_evict_age|
min_read_recency_for_promote|hit_set_grade_decay_rate|hit_set_search_last_n
</pre>
<p>Only for erasure coded pools:</p> 
<pre>ceph osd pool get &lt;poolname&gt; erasure_code_profile
</pre>
<p>Use <b>all</b> to get all pool parameters that apply to the pool's type:</p> 
<pre>ceph osd pool get &lt;poolname&gt; all
</pre>
<p>Subcommand <b>get-quota</b> obtains object or byte limits for pool.</p>
<p>Usage:</p> 
<pre>ceph osd pool get-quota &lt;poolname&gt;
</pre>
<p>Subcommand <b>ls</b> list pools</p>
<p>Usage:</p> 
<pre>ceph osd pool ls {detail}
</pre>
<p>Subcommand <b>mksnap</b> makes snapshot &lt;snap&gt; in &lt;pool&gt;.</p>
<p>Usage:</p> 
<pre>ceph osd pool mksnap &lt;poolname&gt; &lt;snap&gt;
</pre>
<p>Subcommand <b>rename</b> renames &lt;srcpool&gt; to &lt;destpool&gt;.</p>
<p>Usage:</p> 
<pre>ceph osd pool rename &lt;poolname&gt; &lt;poolname&gt;
</pre>
<p>Subcommand <b>rmsnap</b> removes snapshot &lt;snap&gt; from &lt;pool&gt;.</p>
<p>Usage:</p> 
<pre>ceph osd pool rmsnap &lt;poolname&gt; &lt;snap&gt;
</pre>
<p>Subcommand <b>set</b> sets pool parameter &lt;var&gt; to &lt;val&gt;.</p>
<p>Usage:</p> 
<pre>ceph osd pool set &lt;poolname&gt; size|min_size|pg_num|
pgp_num|crush_rule|hashpspool|nodelete|nopgchange|nosizechange|
hit_set_type|hit_set_period|hit_set_count|hit_set_fpp|debug_fake_ec_pool|
target_max_bytes|target_max_objects|cache_target_dirty_ratio|
cache_target_dirty_high_ratio|
cache_target_full_ratio|cache_min_flush_age|cache_min_evict_age|
min_read_recency_for_promote|write_fadvise_dontneed|hit_set_grade_decay_rate|
hit_set_search_last_n
&lt;val&gt; {--yes-i-really-mean-it}
</pre>
<p>Subcommand <b>set-quota</b> sets object or byte limit on pool.</p>
<p>Usage:</p> 
<pre>ceph osd pool set-quota &lt;poolname&gt; max_objects|max_bytes &lt;val&gt;
</pre>
<p>Subcommand <b>stats</b> obtain stats from all pools, or from specified pool.</p>
<p>Usage:</p> 
<pre>ceph osd pool stats {&lt;name&gt;}
</pre>
<p>Subcommand <b>application</b> is used for adding an annotation to the given pool. By default, the possible applications are object, block, and file storage (corresponding app-names are &quot;rgw&quot;, &quot;rbd&quot;, and &quot;cephfs&quot;). However, there might be other applications as well. Based on the application, there may or may not be some processing conducted.</p>
<p>Subcommand <b>disable</b> disables the given application on the given pool.</p>
<p>Usage:</p> 
<pre>ceph osd pool application disable &lt;pool-name&gt; &lt;app&gt; {--yes-i-really-mean-it}
</pre>
<p>Subcommand <b>enable</b> adds an annotation to the given pool for the mentioned application.</p>
<p>Usage:</p> 
<pre>ceph osd pool application enable &lt;pool-name&gt; &lt;app&gt; {--yes-i-really-mean-it}
</pre>
<p>Subcommand <b>get</b> displays the value for the given key that is associated with the given application of the given pool. Not passing the optional arguments would display all key-value pairs for all applications for all pools.</p>
<p>Usage:</p> 
<pre>ceph osd pool application get {&lt;pool-name&gt;} {&lt;app&gt;} {&lt;key&gt;}
</pre>
<p>Subcommand <b>rm</b> removes the key-value pair for the given key in the given application of the given pool.</p>
<p>Usage:</p> 
<pre>ceph osd pool application rm &lt;pool-name&gt; &lt;app&gt; &lt;key&gt;
</pre>
<p>Subcommand <b>set</b> associates or updates, if it already exists, a key-value pair with the given application for the given pool.</p>
<p>Usage:</p> 
<pre>ceph osd pool application set &lt;pool-name&gt; &lt;app&gt; &lt;key&gt; &lt;value&gt;
</pre>
<p>Subcommand <b>primary-affinity</b> adjust osd primary-affinity from 0.0 &lt;=&lt;weight&gt; &lt;= 1.0</p>
<p>Usage:</p> 
<pre>ceph osd primary-affinity &lt;osdname (id|osd.id)&gt; &lt;float[0.0-1.0]&gt;
</pre>
<p>Subcommand <b>primary-temp</b> sets primary_temp mapping pgid:&lt;id&gt;|-1 (developers only).</p>
<p>Usage:</p> 
<pre>ceph osd primary-temp &lt;pgid&gt; &lt;id&gt;
</pre>
<p>Subcommand <b>repair</b> initiates repair on a specified osd.</p>
<p>Usage:</p> 
<pre>ceph osd repair &lt;who&gt;
</pre>
<p>Subcommand <b>reweight</b> reweights osd to 0.0 &lt; &lt;weight&gt; &lt; 1.0.</p>
<p>Usage:</p> 
<pre>osd reweight &lt;int[0-]&gt; &lt;float[0.0-1.0]&gt;
</pre>
<p>Subcommand <b>reweight-by-pg</b> reweight OSDs by PG distribution [overload-percentage-for-consideration, default 120].</p>
<p>Usage:</p> 
<pre>ceph osd reweight-by-pg {&lt;int[100-]&gt;} {&lt;poolname&gt; [&lt;poolname...]}
{--no-increasing}
</pre>
<p>Subcommand <b>reweight-by-utilization</b> reweights OSDs by utilization. It only reweights outlier OSDs whose utilization exceeds the average, eg. the default 120% limits reweight to those OSDs that are more than 20% over the average. [overload-threshold, default 120 [max_weight_change, default 0.05 [max_osds_to_adjust, default 4]]]</p>
<p>Usage:</p> 
<pre>ceph osd reweight-by-utilization {&lt;int[100-]&gt; {&lt;float[0.0-]&gt; {&lt;int[0-]&gt;}}}
{--no-increasing}
</pre>
<p>Subcommand <b>rm</b> removes osd(s) &lt;id&gt; [&lt;id&gt;...] from the OSD map.</p>
<p>Usage:</p> 
<pre>ceph osd rm &lt;ids&gt; [&lt;ids&gt;...]
</pre>
<p>Subcommand <b>destroy</b> marks OSD <i>id</i> as <i>destroyed</i>, removing its CephX entity's keys and all of its dm-crypt and daemon-private config key entries.</p>
<p>This command will not remove the OSD from crush, nor will it remove the OSD from the OSD map. Instead, once the command successfully completes, the OSD will show marked as <i>destroyed</i>.</p>
<p>In order to mark an OSD as destroyed, the OSD must first be marked as <b>lost</b>.</p>
<p>Usage:</p> 
<pre>ceph osd destroy &lt;id&gt; {--yes-i-really-mean-it}
</pre>
<p>Subcommand <b>purge</b> performs a combination of <b>osd destroy</b>, <b>osd rm</b> and <b>osd crush remove</b>.</p>
<p>Usage:</p> 
<pre>ceph osd purge &lt;id&gt; {--yes-i-really-mean-it}
</pre>
<p>Subcommand <b>safe-to-destroy</b> checks whether it is safe to remove or destroy an OSD without reducing overall data redundancy or durability. It will return a success code if it is definitely safe, or an error code and informative message if it is not or if no conclusion can be drawn at the current time.</p>
<p>Usage:</p> 
<pre>ceph osd safe-to-destroy &lt;id&gt; [&lt;ids&gt;...]
</pre>
<p>Subcommand <b>scrub</b> initiates scrub on specified osd.</p>
<p>Usage:</p> 
<pre>ceph osd scrub &lt;who&gt;
</pre>
<p>Subcommand <b>set</b> sets cluster-wide &lt;flag&gt; by updating OSD map. The <b>full</b> flag is not honored anymore since the Mimic release, and <b>ceph osd set full</b> is not supported in the Octopus release.</p>
<p>Usage:</p> 
<pre>ceph osd set pause|noup|nodown|noout|noin|nobackfill|
norebalance|norecover|noscrub|nodeep-scrub|notieragent
</pre>
<p>Subcommand <b>setcrushmap</b> sets crush map from input file.</p>
<p>Usage:</p> 
<pre>ceph osd setcrushmap
</pre>
<p>Subcommand <b>setmaxosd</b> sets new maximum osd value.</p>
<p>Usage:</p> 
<pre>ceph osd setmaxosd &lt;int[0-]&gt;
</pre>
<p>Subcommand <b>set-require-min-compat-client</b> enforces the cluster to be backward compatible with the specified client version. This subcommand prevents you from making any changes (e.g., crush tunables, or using new features) that would violate the current setting. Please note, This subcommand will fail if any connected daemon or client is not compatible with the features offered by the given &lt;version&gt;. To see the features and releases of all clients connected to cluster, please see ceph features.</p>
<p>Usage:</p> 
<pre>ceph osd set-require-min-compat-client &lt;version&gt;
</pre>
<p>Subcommand <b>stat</b> prints summary of OSD map.</p>
<p>Usage:</p> 
<pre>ceph osd stat
</pre>
<p>Subcommand <b>tier</b> is used for managing tiers. It uses some additional subcommands.</p>
<p>Subcommand <b>add</b> adds the tier &lt;tierpool&gt; (the second one) to base pool &lt;pool&gt; (the first one).</p>
<p>Usage:</p> 
<pre>ceph osd tier add &lt;poolname&gt; &lt;poolname&gt; {--force-nonempty}
</pre>
<p>Subcommand <b>add-cache</b> adds a cache &lt;tierpool&gt; (the second one) of size &lt;size&gt; to existing pool &lt;pool&gt; (the first one).</p>
<p>Usage:</p> 
<pre>ceph osd tier add-cache &lt;poolname&gt; &lt;poolname&gt; &lt;int[0-]&gt;
</pre>
<p>Subcommand <b>cache-mode</b> specifies the caching mode for cache tier &lt;pool&gt;.</p>
<p>Usage:</p> 
<pre>ceph osd tier cache-mode &lt;poolname&gt; writeback|proxy|readproxy|readonly|none
</pre>
<p>Subcommand <b>remove</b> removes the tier &lt;tierpool&gt; (the second one) from base pool &lt;pool&gt; (the first one).</p>
<p>Usage:</p> 
<pre>ceph osd tier remove &lt;poolname&gt; &lt;poolname&gt;
</pre>
<p>Subcommand <b>remove-overlay</b> removes the overlay pool for base pool &lt;pool&gt;.</p>
<p>Usage:</p> 
<pre>ceph osd tier remove-overlay &lt;poolname&gt;
</pre>
<p>Subcommand <b>set-overlay</b> set the overlay pool for base pool &lt;pool&gt; to be &lt;overlaypool&gt;.</p>
<p>Usage:</p> 
<pre>ceph osd tier set-overlay &lt;poolname&gt; &lt;poolname&gt;
</pre>
<p>Subcommand <b>tree</b> prints OSD tree.</p>
<p>Usage:</p> 
<pre>ceph osd tree {&lt;int[0-]&gt;}
</pre>
<p>Subcommand <b>unpause</b> unpauses osd.</p>
<p>Usage:</p> 
<pre>ceph osd unpause
</pre>
<p>Subcommand <b>unset</b> unsets cluster-wide &lt;flag&gt; by updating OSD map.</p>
<p>Usage:</p> 
<pre>ceph osd unset pause|noup|nodown|noout|noin|nobackfill|
norebalance|norecover|noscrub|nodeep-scrub|notieragent
</pre>
<h3>pg</h3>
<p>It is used for managing the placement groups in OSDs. It uses some additional subcommands.</p>
<p>Subcommand <b>debug</b> shows debug info about pgs.</p>
<p>Usage:</p> 
<pre>ceph pg debug unfound_objects_exist|degraded_pgs_exist
</pre>
<p>Subcommand <b>deep-scrub</b> starts deep-scrub on &lt;pgid&gt;.</p>
<p>Usage:</p> 
<pre>ceph pg deep-scrub &lt;pgid&gt;
</pre>
<p>Subcommand <b>dump</b> shows human-readable versions of pg map (only 'all' valid with plain).</p>
<p>Usage:</p> 
<pre>ceph pg dump {all|summary|sum|delta|pools|osds|pgs|pgs_brief} [{all|summary|sum|delta|pools|osds|pgs|pgs_brief...]}
</pre>
<p>Subcommand <b>dump_json</b> shows human-readable version of pg map in json only.</p>
<p>Usage:</p> 
<pre>ceph pg dump_json {all|summary|sum|delta|pools|osds|pgs|pgs_brief} [{all|summary|sum|delta|pools|osds|pgs|pgs_brief...]}
</pre>
<p>Subcommand <b>dump_pools_json</b> shows pg pools info in json only.</p>
<p>Usage:</p> 
<pre>ceph pg dump_pools_json
</pre>
<p>Subcommand <b>dump_stuck</b> shows information about stuck pgs.</p>
<p>Usage:</p> 
<pre>ceph pg dump_stuck {inactive|unclean|stale|undersized|degraded [inactive|unclean|stale|undersized|degraded...]}
{&lt;int&gt;}
</pre>
<p>Subcommand <b>getmap</b> gets binary pg map to -o/stdout.</p>
<p>Usage:</p> 
<pre>ceph pg getmap
</pre>
<p>Subcommand <b>ls</b> lists pg with specific pool, osd, state</p>
<p>Usage:</p> 
<pre>ceph pg ls {&lt;int&gt;} {&lt;pg-state&gt; [&lt;pg-state&gt;...]}
</pre>
<p>Subcommand <b>ls-by-osd</b> lists pg on osd [osd]</p>
<p>Usage:</p> 
<pre>ceph pg ls-by-osd &lt;osdname (id|osd.id)&gt; {&lt;int&gt;}
{&lt;pg-state&gt; [&lt;pg-state&gt;...]}
</pre>
<p>Subcommand <b>ls-by-pool</b> lists pg with pool = [poolname]</p>
<p>Usage:</p> 
<pre>ceph pg ls-by-pool &lt;poolstr&gt; {&lt;int&gt;} {&lt;pg-state&gt; [&lt;pg-state&gt;...]}
</pre>
<p>Subcommand <b>ls-by-primary</b> lists pg with primary = [osd]</p>
<p>Usage:</p> 
<pre>ceph pg ls-by-primary &lt;osdname (id|osd.id)&gt; {&lt;int&gt;}
{&lt;pg-state&gt; [&lt;pg-state&gt;...]}
</pre>
<p>Subcommand <b>map</b> shows mapping of pg to osds.</p>
<p>Usage:</p> 
<pre>ceph pg map &lt;pgid&gt;
</pre>
<p>Subcommand <b>repair</b> starts repair on &lt;pgid&gt;.</p>
<p>Usage:</p> 
<pre>ceph pg repair &lt;pgid&gt;
</pre>
<p>Subcommand <b>scrub</b> starts scrub on &lt;pgid&gt;.</p>
<p>Usage:</p> 
<pre>ceph pg scrub &lt;pgid&gt;
</pre>
<p>Subcommand <b>stat</b> shows placement group status.</p>
<p>Usage:</p> 
<pre>ceph pg stat
</pre>
<p>A second format for PG-directed commands is the following:</p>
<p>Using the <b>tell</b> command with a PG identifier. This sends a command to the OSD that is currently acting as the primary for the specified PG.</p>
<p>Subcommand <b>scrub</b> starts a scrub of &lt;pgid&gt;, similar to <b>ceph pg scrub &lt;pgid&gt;</b>.</p>
<p>Usage:</p> 
<pre>ceph tell &lt;pgid&gt; scrub
</pre>
<p>Subcommand <b>deep-scrub</b> starts a deep-scrub of &lt;pgid&gt;, similar to <b>ceph pg deep-scrub &lt;pgid&gt;</b>.</p>
<p>Usage:</p> 
<pre>ceph tell &lt;pgid&gt; deep-scrub
</pre>
<p>Subcommand <b>scrub-abort</b> aborts any ongoing scrub of &lt;pgid&gt;, and removes any previous scrub or deep scrub operator request for the PG.</p>
<p>Usage:</p> 
<pre>ceph tell &lt;pgid&gt; scrub-abort
</pre>
<h3>quorum</h3>
<p>Cause a specific MON to enter or exit quorum.</p>
<p>Usage:</p> 
<pre>ceph tell mon.&lt;id&gt; quorum enter|exit
</pre>
<h3>quorum_status</h3>
<p>Reports status of monitor quorum.</p>
<p>Usage:</p> 
<pre>ceph quorum_status
</pre>
<h3>report</h3>
<p>Reports full status of cluster, optional title tag strings.</p>
<p>Usage:</p> 
<pre>ceph report {&lt;tags&gt; [&lt;tags&gt;...]}
</pre>
<h3>status</h3>
<p>Shows cluster status.</p>
<p>Usage:</p> 
<pre>ceph status
</pre>
<h3>tell</h3>
<p>Sends a command to a specific daemon.</p>
<p>Usage:</p> 
<pre>ceph tell &lt;name (type.id)&gt; &lt;command&gt; [options...]
</pre>
<p>List all available commands.</p>
<p>Usage:</p> 
<pre>ceph tell &lt;name (type.id)&gt; help
</pre>
<h3>version</h3>
<p>Show mon daemon version</p>
<p>Usage:</p> 
<pre>ceph version
</pre>
<h2>OPTIONS</h2> <dl> 
<dt><b>-i infile, --in-file=infile</b></dt> 
<dd>will specify an input file to be passed along as a payload with the command to the monitor cluster. This is only used for specific monitor commands.</dd>
</dl><dl> 
<dt><b>-o outfile, --out-file=outfile</b></dt> 
<dd>will write any payload returned by the monitor cluster with its reply to outfile. Only specific monitor commands (e.g. osd getmap) return a payload.</dd>
</dl><dl> 
<dt><b>--setuser user</b></dt> 
<dd>will apply the appropriate user ownership to the file specified by the option '-o'.</dd>
</dl><dl> 
<dt><b>--setgroup group</b></dt> 
<dd>will apply the appropriate group ownership to the file specified by the option '-o'.</dd>
</dl><dl> 
<dt><b>-c ceph.conf, --conf=ceph.conf</b></dt> 
<dd>Use ceph.conf configuration file instead of the default <b>/etc/ceph/ceph.conf</b> to determine monitor addresses during startup.</dd>
</dl><dl> 
<dt><b>--id CLIENT_ID, --user CLIENT_ID</b></dt> 
<dd>Client id for authentication.</dd>
</dl><dl> 
<dt><b>--name CLIENT_NAME, -n CLIENT_NAME</b></dt> 
<dd>Client name for authentication.</dd>
</dl><dl> 
<dt><b>--cluster CLUSTER</b></dt> 
<dd>Name of the Ceph cluster.</dd>
</dl><dl> 
<dt><b>--admin-daemon ADMIN_SOCKET, daemon DAEMON_NAME</b></dt> 
<dd>Submit admin-socket commands via admin sockets in /var/run/ceph.</dd>
</dl><dl> 
<dt><b>--admin-socket ADMIN_SOCKET_NOPE</b></dt> 
<dd>You probably mean --admin-daemon</dd>
</dl><dl> 
<dt><b>-s, --status</b></dt> 
<dd>Show cluster status.</dd>
</dl><dl> 
<dt><b>-w, --watch</b></dt> 
<dd>Watch live cluster changes on the default 'cluster' channel</dd>
</dl><dl> 
<dt><b>-W, --watch-channel</b></dt> 
<dd>Watch live cluster changes on any channel (cluster, audit, cephadm, or * for all)</dd>
</dl><dl> 
<dt><b>--watch-debug</b></dt> 
<dd>Watch debug events.</dd>
</dl><dl> 
<dt><b>--watch-info</b></dt> 
<dd>Watch info events.</dd>
</dl><dl> 
<dt><b>--watch-sec</b></dt> 
<dd>Watch security events.</dd>
</dl><dl> 
<dt><b>--watch-warn</b></dt> 
<dd>Watch warning events.</dd>
</dl><dl> 
<dt><b>--watch-error</b></dt> 
<dd>Watch error events.</dd>
</dl><dl> 
<dt><b>--version, -v</b></dt> 
<dd>Display version.</dd>
</dl><dl> 
<dt><b>--verbose</b></dt> 
<dd>Make verbose.</dd>
</dl><dl> 
<dt><b>--concise</b></dt> 
<dd>Make less verbose.</dd>
</dl><dl> 
<dt><b>-f {json,json-pretty,xml,xml-pretty,plain,yaml}, --format</b></dt> 

</dl> <p>Format of output.</p><p>Note: yaml is only valid for orch commands.</p><dl> 
<dt><b>--daemon-output-file OUTPUT_FILE</b></dt> 
<dd>When using --format=json|json-pretty, you may specify a file name on the host running the daemon to stream output to. Be mindful this is probably not the same machine running the ceph command. So to analyze the output, it will be necessary to fetch the file once the command completes. <p>OUTPUT_FILE may also be <b>:tmp:</b>, indicating that the daemon should create a temporary file (subject to configurations tmp_dir and tmp_file_template).</p> <p>The <b>tell</b> command will output json with the path to the output file written to, the size of the file, the result code of the command, and any output produced by the command.</p> <p>Note: this option is only used for <b>ceph tell</b> commands.</p> </dd>
</dl><dl> 
<dt><b>--connect-timeout CLUSTER_TIMEOUT</b></dt> 
<dd>Set a timeout for connecting to the cluster.</dd>
</dl><dl> 
<dt><b>--no-increasing</b></dt> 
<dd><b>--no-increasing</b> is off by default. So increasing the osd weight is allowed using the <b>reweight-by-utilization</b> or <b>test-reweight-by-utilization</b> commands. If this option is used with these commands, it will help not to increase osd weight even the osd is under utilized.</dd>
</dl><dl> 
<dt><b>--block</b></dt> 
<dd>block until completion (scrub and deep-scrub only)</dd>
</dl><h2>AVAILABILITY</h2>
<p><b>ceph</b> is part of Ceph, a massively scalable, open-source, distributed storage system. Please refer to the Ceph documentation at &lt;https://docs.ceph.com&gt; for more information.</p> <h2>SEE ALSO</h2>
<p>ceph-mon &lt;&gt;(8), ceph-osd &lt;&gt;(8), ceph-mds &lt;&gt;(8)</p> <h2>Copyright</h2>
<p>2010-2014, Inktank Storage, Inc. and contributors. Licensed under Creative Commons Attribution Share Alike 3.0 (CC-BY-SA-3.0)</p>
