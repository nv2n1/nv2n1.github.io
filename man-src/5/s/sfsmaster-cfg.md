---
title: "sfsmaster.cfg(5)"
name: "sfsmaster-cfg"
section: "5"
letter: "s"
url: "/docs/linux/man/5-sfsmaster-cfg/"
description: "sfsmaster.cfg – main configuration file for sfsmaster"
---

<p>sfsmaster.cfg – main configuration file for sfsmaster</p> <h2>DESCRIPTION</h2>
<p>The file <b>sfsmaster.cfg</b> contains configuration of SaunaFS metadata server process.</p> <h2>SYNTAX</h2>
<p>Syntax is:</p>
<p><i>OPTION</i> <b>=</b> <i>VALUE</i></p>
<p>Lines starting with <b>#</b> character are ignored.</p> <h2>OPTIONS</h2>
<p>Configuration options:</p>
<p><b>PERSONALITY</b></p>
<p>Current <i>personality</i> of this instance of metadata server. Valid values are <i>master</i>, <i>shadow</i> and <i>ha-cluster-managed</i>. If installation is managed by an HA cluster the only valid value is <i>ha-cluster-managed</i>, otherwise the only valid values are <i>master</i> and <i>shadow</i>, in which case only one metadata server in SaunaFS shall have <i>master</i> personality.
<br/>
<i>master</i> means that this instance of metadata server acts as main metadata server govering all file system metadata modifications.
<br/>
<i>shadow</i> means that this instance of metadata server acts as backup metadata server ready for immediate deployment as new <i>master</i> in case of current <i>master</i> failure.
<br/>
Metadata server personality can be changed at any moment as long as one changes personality from <i>shadow</i> to <i>master</i>, changing personality the other way around is forbidden.
<br/>
<i>ha-cluster-managed</i> means that this instance is managed by HA cluster, server runs in <i>shadow</i> mode as long as its not remotely promoted to <i>master</i>.</p>
<p><b>CLUSTER_ID</b></p>
<p>Uniquely identifies this namespace. Prevents accidental connections to wrong metadata or chunkservers. (default is <i>default</i>)</p>
<p><b>DATA_PATH</b></p>
<p>where to store metadata files and lock file</p>
<p><b>WORKING_USER</b></p>
<p>user to run daemon as</p>
<p><b>WORKING_GROUP</b></p>
<p>group to run daemon as (optional - if empty then default user group will be used)</p>
<p><b>SYSLOG_IDENT</b></p>
<p>name of process to place in syslog messages (default is sfsmaster)</p>
<p><b>LOCK_MEMORY</b></p>
<p>whether to perform mlockall() to avoid swapping out sfsmaster process (default is 0, i.e. no)</p>
<p><b>LIMIT_GLIBC_MALLOC_ARENAS</b></p>
<p>Linux only: limit glibc malloc arenas to given value - prevents from using huge amount of virtual memory. This can influence performance by reducing memory fragmentation and improving cache locality, but it may also lead to contention and reduced parallelism in multi-threaded applications. Use it in constrained memory environments, recommended values are 4 or 8. (default is 0: disabled or let glibc decide)</p>
<p><b>NICE_LEVEL</b></p>
<p>nice level to run daemon with (default is -19 if possible; note: process must be started as root to increase priority)</p>
<p><b>EXPORTS_FILENAME</b></p>
<p>alternative name of <b>sfsexports.cfg</b> file</p>
<p><b>TOPOLOGY_FILENAME</b></p>
<p>alternative name of <b>sfstopology.cfg</b> file</p>
<p><b>CUSTOM_GOALS_FILENAME</b></p>
<p>alternative name of <b>sfsgoals.cfg</b> file</p>
<p><b>PREFER_LOCAL_CHUNKSERVER</b></p>
<p>If a client mountpoint has a local chunkserver, and a given chunk happens to reside locally, then sfsmaster will list the local chunkserver first. However, when the local client mount is issuing many read(s)/write(s), to many local chunks, these requests can overload the local chunkserver and disk subsystem. Setting this to 0(the default is 1) means that remote chunkservers will be considered as equivalent to the local chunkserver.
<br/>
This is useful when the network is faster than the disk, and when there is high-IO load on the client mountpoints.</p>
<p><b>BACK_LOGS</b></p>
<p>number of metadata change log files (default is 50)</p>
<p><b>BACK_META_KEEP_PREVIOUS</b></p>
<p>number of previous metadata files to be kept (default is 1)</p>
<p><b>AUTO_RECOVERY</b></p>
<p>when this option is set (equals 1) master will try to recover metadata from changelog when it is being started after a crash; otherwise it will refuse to start and <i>sfsmetarestore</i> should be used to recover the metadata (default is 0)</p>
<p><b>OPERATIONS_DELAY_INIT</b></p>
<p>initial delay in seconds before starting chunk operations (default is 300)</p>
<p><b>OPERATIONS_DELAY_DISCONNECT</b></p>
<p>chunk operations delay in seconds after chunkserver disconnection (default is 3600)</p>
<p><b>MATOML_LISTEN_HOST</b></p>
<p>IP address to listen on for metalogger connections (<b>*</b> means any)</p>
<p><b>MATOML_LISTEN_PORT</b></p>
<p>port to listen on for metalogger connections (default is 9419)</p>
<p><b>MATOML_LOG_PRESERVE_SECONDS</b></p>
<p>how many seconds of change logs have to be preserved in memory (default is 600; note: logs are stored in blocks of 5k lines, so sometimes real number of seconds may be little bigger; zero disables extra logs storage)</p>
<p><b>MATOCS_LISTEN_HOST</b></p>
<p>IP address to listen on for chunkserver connections (<b>*</b> means any)</p>
<p><b>MATOCS_LISTEN_PORT</b></p>
<p>port to listen on for chunkserver connections (default is 9420)</p>
<p><b>MATOCL_LISTEN_HOST</b></p>
<p>IP address to listen on for client (mount) connections (<b>*</b> means any)</p>
<p><b>MATOCL_LISTEN_PORT</b></p>
<p>port to listen on for client (mount) connections (default is 9421)</p>
<p><b>MATOTS_LISTEN_HOST</b></p>
<p>IP address to listen on for tapeserver connections (<b>*</b> means any)</p>
<p><b>MATOTS_LISTEN_PORT</b></p>
<p>Port to listen on for tapeserver connections (default is 9424)</p>
<p><b>CHUNKS_LOOP_MAX_CPS</b></p>
<p>Chunks loop shouldn’t check more chunks per seconds than given number (default is 100000)</p>
<p><b>CHUNKS_LOOP_MIN_TIME</b></p>
<p>Chunks loop will check all chunks in specified time (default is 300) unless <b>CHUNKS_LOOP_MAX_CPS</b> will force slower execution.</p>
<p><b>CHUNKS_LOOP_PERIOD</b></p>
<p>Time in milliseconds between chunks loop execution (default is 1000).</p>
<p><b>CHUNKS_LOOP_MAX_CPU</b></p>
<p>Hard limit on CPU usage by chunks loop (percentage value, default is 60).</p>
<p><b>CHUNKS_SOFT_DEL_LIMIT</b></p>
<p>Soft maximum number of chunks to delete on one chunkserver (default is 10)</p>
<p><b>CHUNKS_HARD_DEL_LIMIT</b></p>
<p>Hard maximum number of chunks to delete on one chunkserver (default is 25)</p>
<p><b>CHUNKS_WRITE_REP_LIMIT</b></p>
<p>Maximum number of chunks to replicate to one chunkserver (default is 2)</p>
<p><b>CHUNKS_READ_REP_LIMIT</b></p>
<p>Maximum number of chunks to replicate from one chunkserver (default is 10)</p>
<p><b>ENDANGERED_CHUNKS_PRIORITY</b></p>
<p>Percentage of endangered chunks that should be replicated with high priority. Example: when set to 0.2, up to 20% of chunks served in one turn would be extracted from endangered priority queue. When set to 1 (max), no other chunks would be processed as long as there are any endangered chunks in the queue (not advised) (default is 0, i.e. there is no overhead for prioritizing endangered chunks).</p>
<p><b>ENDANGERED_CHUNKS_MAX_CAPACITY</b></p>
<p>Max capacity of endangered chunks queue. This value can limit memory usage of master server if there are lots of endangered chunks in the system. This value is ignored if ENDANGERED_CHUNKS_PRIORITY is set to 0. (default is 1Mi, i.e. no more than 1Mi chunks will be kept in a queue).</p>
<p><b>ACCEPTABLE_DIFFERENCE</b></p>
<p>A maximum difference between disk usage on chunkservers that doesn’t trigger chunk rebalancing (default is 0.1, i.e. 10%).</p>
<p><b>CHUNKS_REBALANCING_BETWEEN_LABELS</b></p>
<p>When balancing disk usage, allow moving chunks between servers with different labels (default is 0, i.e. chunks will be moved only between servers with the same label).</p>
<p><b>GLOBALIOLIMITS_FILENAME</b></p>
<p>Configuration of global I/O limits (default is no I/O limiting)</p>
<p><b>GLOBALIOLIMITS_RENEGOTIATION_PERIOD_SECONDS</b></p>
<p>How often mountpoints will request bandwidth allocations under constant, predictable load (default is 0.1)</p>
<p><b>GLOBALIOLIMITS_ACCUMULATE_MS</b></p>
<p>After inactivity, no waiting is required to transfer the amount of data equivalent to normal data flow over the period of that many milliseconds (default is 250)</p>
<p><b>METADATA_CHECKSUM_INTERVAL</b></p>
<p>how often metadata checksum shall be sent to backup servers (default is: every 50 metadata updates)</p>
<p><b>METADATA_CHECKSUM_RECALCULATION_SPEED</b></p>
<p>how fast should metadata be recalculated in background (default : 100 objects per function call)</p>
<p><b>DISABLE_METADATA_CHECKSUM_VERIFICATION</b></p>
<p>should checksum verification be disabled while applying changelog</p>
<p><b>NO_ATIME</b></p>
<p>when this option is set to 1 inode access time is not updated on every access, otherwise (when set to 0) it is updated (default is 0)</p>
<p><b>METADATA_SAVE_REQUEST_MIN_PERIOD</b></p>
<p>minimal time in seconds between metadata dumps caused by requests from shadow masters (default is 1800)</p>
<p><b>SESSION_SUSTAIN_TIME</b></p>
<p>Time in seconds for which client session data (e.g. list of open files) should be sustained in the master server after connection with the client was lost. Values between 60 and 604800 (one week) are accepted. (default is 86400)</p>
<p><b>USE_BDB_FOR_NAME_STORAGE</b></p>
<p>When this option is set to 1 Berkeley DB is used for storing file/directory names in file (DATA_PATH/name_storage.db). By default all strings are kept in system memory. (default is 0)</p>
<p><b>BDB_NAME_STORAGE_CACHE_SIZE</b></p>
<p>Size of memory cache (in MB) for file/directory names used by Berkeley DB storage. (default is 10)</p>
<p><b>AVOID_SAME_IP_CHUNKSERVERS</b></p>
<p>When this option is set to 1, process of selecting chunkservers for chunks will try to avoid using those that share the same ip. (default is 0)</p>
<p><b>REDUNDANCY_LEVEL</b></p>
<p>minimum number of required redundant chunk parts that can be lost before chunk becomes endangered (default is 0)</p>
<p><b>SNAPSHOT_INITIAL_BATCH_SIZE</b></p>
<p>This option can be used to specify initial number of snapshotted nodes that will be atomically cloned before enqueuing the task for execution in fixed-sized batches. (default is 1000)</p>
<p><b>SNAPSHOT_INITIAL_BATCH_SIZE_LIMIT</b></p>
<p>This option specifies the maximum initial batch size set for snapshot request. (default is 10000)</p>
<p><b>FILE_TEST_LOOP_MIN_TIME</b> Test files loop will try to check all files in specified time in seconds (default is 3600). It’s possible for the loop to take more time if the master server is busy or the machine doesn’t have enough processing power to make all the needed calculations.</p>
<p>Options below are mandatory for all Shadow instances:</p>
<p><b>MASTER_HOST</b></p>
<p>address of the host running SaunaFS metadata server that currently acts as <i>master</i></p>
<p><b>MASTER_PORT</b></p>
<p>port number where SaunaFS metadata server currently running as <i>master</i> listens for connections from 'shadow’s and metaloggers (default is 9420)</p>
<p><b>MASTER_RECONNECTION_DELAY</b></p>
<p>delay in seconds before trying to reconnect to metadata server after disconnection (default is 1)</p>
<p><b>MASTER_TIMEOUT</b></p>
<p>timeout (in seconds) for metadata server connections (default is 60)</p>
<p><b>LOAD_FACTOR_PENALTY</b></p>
<p>When set, percentage of load will be added to chunkserver disk usage to determine most fitting chunkserver. Heavy loaded chunkservers will be picked for operations less frequently. (default is 0, correct values are in range from 0 to 0.5)</p>
<p><b>PRIORITIZE_DATA_PARTS</b></p>
<p>When set, master server will prioritize data parts in EC goals to land in the chunkservers with higher percentage of available space. Could cause parities landing always in the same chunkservers if the cluster is not well balanced. (default: 1)</p>
<p><b>POLL_TIMEOUT_MS</b></p>
<p>Maximum amount of time in milliseconds that the polling operation will wait for events. The value is applied for the polling in the events loop. Smaller values could reduce latency at the cost of CPU usage (default: 50)</p>
<p><b>ENABLE_PROMETHEUS (EXPERIMENTAL)</b></p>
<p>Whether to enable Prometheus support and metric collection. Note that this requires compiling with Prometheus support. Set to either 1 to enable, or 0 to disable (default is 0)</p>
<p><b>PROMETHEUS_HOST (EXPERIMENTAL)</b></p>
<p>Host address where Prometheus metric data can be collected, must be in the format of HOST:PORT (default 0.0.0.0:9499)</p>
<p><b>CREATE_EMPTY_FOLDERS_WHEN_SPACE_DEPLETED (EXPERIMENTAL)</b> When enabled, this option allows the system to create metadata for empty folders when storage space is depleted. This helps preserving the intended file and directory structure. When this option is disabled, no metadata for folders will be created if there is insufficient storage space (default: 1).</p>
<p><b>LOG_LEVEL</b></p>
<p>Setup logging. Uses the environment variable SAUNAFS_LOG_LEVEL or config value LOG_LEVEL to determine logging level. Valid log levels are</p>
<p>•<i>trace</i></p>

<p>•<i>debug</i></p>

<p>•<i>info</i></p>

<p>•<i>warn</i> or <i>warning</i></p>

<p>•<i>err</i> or <i>error</i></p>

<p>•<i>crit</i> or <i>critical</i></p>

<p>•<i>off</i></p> <p><b>TLS_CERT_FILE (EXPERIMENTAL)</b></p>
<p>Path to the TLS certificate file the master/shadow server will use for TLS connections (there is no default value).</p>
<p><b>TLS_KEY_FILE (EXPERIMENTAL)</b></p>
<p>Path to the TLS private key file the master/shadow server will use for TLS connections (there is no default value).</p>
<p><b>TLS_CA_CERT_FILE (EXPERIMENTAL)</b></p>
<p>Path to the trusted CA certificate which is used to authenticate the TLS connection (there is no default value).</p>
<p><b>USE_CHUNKSERVER_SIDE_CHUNK_LOCK (EXPERIMENTAL)</b></p>
<p>When set to 1, enables sending chunk part lock messages to the chunkservers. This can be useful to track down which chunk parts are currently being written. Reloadable (default: 0).</p>
<p><b>EMPTY_RESERVED_FILES_PERIOD_MSECONDS (EXPERIMENTAL)</b></p>
<p>Interval for periodic cleaning of reserved files, in milliseconds. If set to 0, the reserved files deletion is disabled. (Default: 0)</p>

<p><br/>
<b>Warning</b></p><p>Administrator-only option. Enabling periodic deletion may remove master-side <br/> references to reserved files that are still held by other applications or client instances that have not released them yet. This can disrupt ongoing operations and lead to unexpected errors.</p>
<p>Recommended approach: Do not enable automatic deletion unless you fully understand the impact on running workloads. Prefer manually freeing reserved files by locating each reference or process using them and stopping it before releasing the reservation.</p>
 <h2>NOTES</h2>
<p>Chunks in master are tested in loop. Speed (or frequency) is regulated by two options <b>CHUNKS_LOOP_MIN_TIME</b> and <b>CHUNKS_LOOP_MAX_CPS</b>. First defines minimal time of the loop and second maximal number of chunk tests per second. Typically at the beginning, when number of chunks is small, time is constant, regulated by <b>CHUNK_LOOP_MIN_TIME</b>, but when number of chunks became bigger then time of loop can increase according to <b>CHUNKS_LOOP_MAX_CPS</b>.</p>
<p>Deletion limits are defined as <i>soft</i> and <i>hard</i> limit. When number of chunks to delete increases from loop to loop then current limit can be temporary increased above soft limit, but never above hard limit.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to the GitHub repository <i></i> &lt;https://github.com/leil-io/saunafs&gt; as an issue.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2008-2009 Gemius SA</p>
<p>Copyright 2013-2019 Skytechnology sp. z o.o.</p>
<p>Copyright 2023-2024 Leil Storage OÜ</p>
<p>SaunaFS is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, version 3.</p>
<p>SaunaFS is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with SaunaFS. If not, see <i></i> &lt;http://www.gnu.org/licenses/&gt;.</p> <h2>SEE ALSO</h2>
<p>sfsmaster(8), sfsexports.cfg(5), sfstopology.cfg(5)</p>
