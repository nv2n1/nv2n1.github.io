---
title: "laurel(8)"
name: "laurel"
section: "8"
letter: "l"
url: "/docs/linux/man/8-laurel/"
description: "laurel(8) – transform, enrich Linux audit logs"
---

<p>laurel(8) – transform, enrich Linux audit logs</p> <h2>SYNOPSIS</h2>
<p>laurel is an <a href="/docs/linux/man/8-auditd/">auditd</a>(8) plug-in that parses Linux audit events, enriches them with local information, and transforms them into a JSON Lines-based output format intended for consumption by log processing and SIEM software.</p><h2>OPTIONS</h2>
<dl> 
<dt><b>-c FILE</b>, <b>--config=FILE</b></dt> 
<dd>path to configuration file (default: unset)</dd> 
<dt><b>-d</b>, <b>--dry-run</b></dt> 
<dd>Only parse configuration and exit</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print short help text and exit</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Print version and exit</dd>
</dl> <h2>DESCRIPTION</h2>
<p>laurel is typically configured to be spawned by <a href="/docs/linux/man/8-auditd/">auditd</a>(8) itself or by <a href="/docs/linux/man/8-audispd/">audispd</a>(8) (for 2.x <i>auditd</i> versions). All audit events are fed to laurel via its standard input channel.</p>
<p>Sample configuration file /etc/audit/plugins.d/laurel.conf:</p>
<dl> 
 
<dd> <pre>active = yes
direction = out
type = always
format = string
path = /usr/sbin/laurel
args = --config /etc/laurel/config.toml
    </pre> </dd>
</dl>
<p>An alternative setup consists of an AF_UNIX socket to which <a href="/docs/linux/man/8-auditd/">auditd</a>(8) writes events. A connection is then established by laurel (see input setting below). In this case, the operator is responsible for starting and restarting laurel.</p>
<p>Example configuration file:</p>
<dl> 
 
<dd> <pre>active = yes
direction = out
path = builtin_af_unix
type = builtin
args = 0600 /var/run/laurel.sock
format = string
    </pre> </dd>
</dl> <h2>CONFIGURATION</h2>
<p>Configuration of laurel itself is done through a single configuration file in TOML format.</p> <h3>main section</h3>
<p>This section contains basic operation parameters.</p>
<ul> <li>user: laurel is started as root by auditd, but it drops to a dedicated user as soon as possible. Default: unset</li> <li>directory: The base directory into which all files are written. Default: . (current directory)</li> <li>statusreport-period: How often stats are written to Syslog, in seconds. Default: unset</li> <li>input: laurel can consume audit events from standard input or connect to a listening socket specified as unix:/path/to/socket at start. Default: stdin</li> <li>marker: A string that is written to the log on startup and whenever laurel writes a status report. Default: none</li>
</ul> <h3>[auditlog] section</h3>
<p>This section describes the main audit log file. laurel performs its own log file rotation, just like <a href="/docs/linux/man/8-auditd/">auditd</a>(8).</p>
<dl> 
<dt>•</dt> 
<dd>file: Filename for the audit log file. Default: audit.log.</dd>
</dl> <p>- causes laurel to write its log to standard output.</p>
<p>A string beginning with a pipe (e.g. | /path/to/program) causes laurel to spawn an external program and write its log to that program’s standard input.</p>
<p>A string beginning with unix: (e.g. unix:/path/to/socket) causes laurel to connect and write its log to a UNIX domain socket. On I/O errors, reconnection attempts will be made.</p> <ul> <li>size: Size in bytes after which the log file is rotated. Default: 10MiB</li> <li>generations: Number of generations to keep after rotation. Default: 5</li> <li>read-users: List of users that are granted read access to the log file using POSIX ACLs. Default: empty</li> <li>read-groups: List of groups that are granted read access to the log file using POSIX ACLs. Default: empty</li> <li>read-other: Whether all users are granted read access to the log file. Default: false</li> <li>line-prefix: A string that is prepended to every line. Default: unset</li>
</ul> <h3>[filterlog] section</h3>
<p>This section describes the log file for filtered-out log events (see below). The file, size, generations, read-users, line-prefix configuration items work just like for the audit log.</p> <h3>[state] section</h3>
<p>This section describes the state file. laurel uses this file on restart to keep track of running processes. The state file contains snapshots of the user database cache, process list, currently used events and a list of event ids that have already been processed.</p>
<ul> <li>file: Filename for the state file. Set to empty string to disable keeping state on disk. Default: state</li> <li>generations: Number of generations of the state file to keep for debugging purposes. Default: 0; it should only be increased for debugging purposes.</li> <li>max-age: Number of seconds after which the state file is considered stale. Default: 60</li> <li>write-state-period: How often the state file is written to the filesystem, in seconds. Default: unset</li>
</ul> <h3>[transform] section</h3>
<ul> <li>execve-argv: The list of EXECVE.a* fields are transformed to an ARGV list or ARGV_STR string. Set to array, string (or both). Default: array</li> <li>execve-argv-limit-bytes: Arguments are cut out of the middle long argument lists in EXECVE.ARGV or EXECVE.ARGV_STR so that this limit is not exceeded. Default: unset</li>
</ul> <h3>[translate] section</h3>
<p>Options that can be configured here correspond to what <a href="/docs/linux/man/8-auditd/">auditd</a>(8) does when configured with log_format=ENRICHED.</p>
<ul> <li>userdb: Add translations for uid and gid fields. Default: false</li> <li>universal: Add translations for everything else: SYSCALL.arch, SYSCALL.syscall, SOCKADDR.saddr</li> <li>drop-raw: Drop raw (numeric) syscall, arch, UID, GID values if they are translated. Default: false</li>
</ul> <h3>[enrich] section</h3>
<p>Options that can be configured here actually add information to events</p>
<ul> <li>execve-env: A list of environment variables to dump for exec events. Prefix matches are used for strings ending with an asterisk (*). Default: [&quot;LD_PRELOAD&quot;, &quot;LD_LIBRARY_PATH&quot;]</li> <li>container: Add container information for processes running within container runtimes as SYSCALL.PID.container. Default: true</li> <li>systemd: Add systemd cgroup information for processes running within systemd services as SYSCALL.PID.systemd_service. Default: true</li> <li>container_info: Add container information as top-level CONTAINER_INFO key. Deprecated; default: false</li> <li>pid: Add context information for process IDs. Default: true</li> <li>ppid-verbose: As part of the SYSCALL.PPID.* enrichment, the first event ID referring to the parent process or its start time is logged. If this option is set, the comm, exe, and ppid fields are added. Deprecated, see spawned-by. Default: false</li> <li>spawned-by: Add SYSCALL.SPAWNED_BY.* enrichments that contains information about the process responsible for spawning the current process. This is a replacement for the SYSCALL.PPID enrichment. For a more detailed discussion, see section “Adding Context: Process Relationships, Labels” in laurel-about(7). Default: true</li> <li>script: If an exec syscall spawns a script (as opposed to a binary), add a SCRIPT entry to the SYSCALL record. A script is assumed if the first PATH entry does not correspond to file mentioned in SYSCALL.exe. Default: true</li> <li>user-groups: Add groups that the user (“uid”) is a member of. Default: true</li> <li>prefix: Add a prefix to enriched fields; this may be useful if logs are consumed by analysis software that doesn’t properly understand uppercase and lowercase JSON object fields as identical. This setting does not affect enriched fields passed in from <a href="/docs/linux/man/8-auditd/">auditd</a>(8). Default: unset</li> <li>exe-hash: Compute SHA256 hash of the executable (SYSCALL.exe) and add it as EXE_HASH to the SYSCALL record. Default: false</li> <li>exe-hash-size-limit: Skip hashing executables larger than this size (in bytes). Recommended to avoid excessive I/O on large binaries. Default: 10_000_000</li> <li>exe-hash-cache-entries: Maximum number of entries in the exe hash LRU cache (keyed by inode + mtime). Set to 0 to disable caching. Default: 1024</li>
</ul> <h3>[label-process] section</h3>
<p>Labels can be attached to processes and are added to any event associated with those processes. These labels can be propagated from parent to child processes.</p>
<ul> <li>label-exe.&lt;regexp&gt; = &lt;label-name&gt;: Regular expressions/label mappings applied to binary executables (SYSCALL.exe) on execve calls. Default: none</li> <li>label-argv.&lt;regexp&gt; = &lt;label-name&gt;: Regular expressions/label mappings applied to the command line (EXECVE.a*) on execve calls. Default: none</li> <li>label-script.&lt;regexp&gt; = &lt;label-name&gt;: Regular expressions/label mappings applied to scripts (SYSCALL.SCRIPT, see enrich.script description above) on exec calls. Default: none</li> <li>label-keys: A list of keys that are applied as a process label, see <a href="/docs/linux/man/8-auditctl/">auditctl</a>(8)’s -k option. Default: none</li> <li>unlabel-exe.&lt;regexp&gt; = &lt;label-name&gt;: Like label-exe, but for removing labels</li> <li>unlabel-argv.&lt;regexp&gt; = &lt;label-name&gt;: Like label-argv, but for removing labels</li> <li>unlabel-script.&lt;regexp&gt; = &lt;label-name&gt;: Like label-script, but for removing labels</li> <li>label-argv-count Number of command line arguments that are considered for label-argv, unlabel-argv. Default: 32</li> <li>label-argv-bytes Number of bytes that are considered for label-argv, unlabel-argv. Default: 4096</li> <li>propagate-labels: List of labels that are propagated to child processes. Default: empty</li>
</ul> <h3>[filter] section</h3>
<p>Filters make laurel drop entire events from the log file while still using them for internal processing such as process tracking.</p>
<ul> <li>filter-keys: A list of strings that are matched against SYSCALL.key to drop the event. Default: empty</li> <li>filter-null-keys: Filter events without specified key. Default: false</li> <li>filter-labels: A list of strings that are matched against process labels. Default: empty</li> <li>filter-sockaddr: Filter events that contain SOCKADDR entries matching CIDR and/or ports. IPv4 and IPv6 addresses with optional bitmask and port numbers or plain port numbers can be specified. Examples:</li>
</ul> <ul> <li>127.0.0.1</li> <li>192.168.0.0/24:22</li> <li>::/64</li> <li>[2a00:1450:4001:82f::200e]:443</li> <li>*:111 Default: empty list</li>
</ul> <ul> <li>filter-raw-lines: A list of regular expression that are matched against individual input lines as written by <a href="/docs/linux/man/8-auditd/">auditd</a>(8). Events that contain such lines are then filtered. Default: empty</li> <li>filter-action: What to do with filtered events? drop or log to the filterlog defined above.</li> <li>keep-first-per-process: Keep the first event observed for any given process even if it would be filtered otherwise. This should only be turned off if reproducible process tracking or process tree reconstruction is not required. Default: true</li>
</ul> <h2>SIGNALS</h2>
<p>SIGHUP causes laurel to process any buffered input and restart. It can be used to reconfigure laurel without having restarting <a href="/docs/linux/man/8-auditd/">auditd</a>(8) which would likely lead to lost audit messages.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-auditd/">auditd</a>(8), <a href="/docs/linux/man/5-auditd-plugins/">auditd-plugins</a>(5), <a href="/docs/linux/man/7-audit-rules/">audit.rules</a>(7), laurel-about(7), laurel-audit-rules(7)</p> <h2>AUTHORS</h2>
<ul> <li>Hilko Bengen &lt;<a href="mailto:bengen@hilluzination.de">bengen@hilluzination.de</a>&gt;</li> <li>Sergej Schmidt &lt;<a href="mailto:sergej@msgpeek.net">sergej@msgpeek.net</a>&gt;</li>
</ul>
