---

title: "systemd-analyze(1)"
name: "systemd-analyze"
section: "1"
letter: "s"
url: "/docs/linux/man/1-systemd-analyze/"
description: "systemd-analyze – Analyze and debug system manager"
---

<p>systemd-analyze – Analyze and debug system manager</p> <h2>SYNOPSIS</h2>
<p>systemd-analyze [OPTIONS...] [time]</p><p>systemd-analyze [OPTIONS...] blame</p><p>systemd-analyze [OPTIONS...] critical-chain [UNIT...]</p><p>systemd-analyze [OPTIONS...] dump [PATTERN...]</p><p>systemd-analyze [OPTIONS...] plot [&gt;file.svg]</p><p>systemd-analyze [OPTIONS...] dot [PATTERN...] [&gt;file.dot]</p><p>systemd-analyze [OPTIONS...] unit-files</p><p>systemd-analyze [OPTIONS...] unit-gdb SERVICE</p><p>systemd-analyze [OPTIONS...] unit-paths</p><p>systemd-analyze [OPTIONS...] unit-shell SERVICE [COMMAND...]</p><p>systemd-analyze [OPTIONS...] exit-status [STATUS...]</p><p>systemd-analyze [OPTIONS...] capability [CAPABILITY... | {-m | --mask} MASK]</p><p>systemd-analyze [OPTIONS...] condition CONDITION...</p><p>systemd-analyze [OPTIONS...] syscall-filter [SET...]</p><p>systemd-analyze [OPTIONS...] filesystems [SET...]</p><p>systemd-analyze [OPTIONS...] calendar SPEC...</p><p>systemd-analyze [OPTIONS...] timestamp TIMESTAMP...</p><p>systemd-analyze [OPTIONS...] timespan SPAN...</p><p>systemd-analyze [OPTIONS...] cat-config NAME|PATH...</p><p>systemd-analyze [OPTIONS...] compare-versions VERSION1 [OP] VERSION2</p><p>systemd-analyze [OPTIONS...] verify FILE...</p><p>systemd-analyze [OPTIONS...] security [UNIT...]</p><p>systemd-analyze [OPTIONS...] inspect-elf FILE...</p><p>systemd-analyze [OPTIONS...] malloc [D-BUS SERVICE...]</p><p>systemd-analyze [OPTIONS...] fdstore UNIT...</p><p>systemd-analyze [OPTIONS...] image-policy POLICY...</p><p>systemd-analyze [OPTIONS...] has-tpm2</p><p>systemd-analyze [OPTIONS...] identify-tpm2</p><p>systemd-analyze [OPTIONS...] pcrs [PCR...]</p><p>systemd-analyze [OPTIONS...] nvpcrs [NVPCR...]</p><p>systemd-analyze [OPTIONS...] srk [&gt;FILE]</p><p>systemd-analyze [OPTIONS...] architectures [NAME...]</p><p>systemd-analyze [OPTIONS...] smbios11</p><p>systemd-analyze [OPTIONS...] chid</p><p>systemd-analyze [OPTIONS...] transient-settings TYPE...</p><h2>DESCRIPTION</h2>
<p><b>systemd-analyze</b> may be used to determine system boot-up performance statistics and retrieve other state and tracing information from the system and service manager, and to verify the correctness of unit files. It is also used to access special functions useful for advanced system manager debugging.</p>
<p>If no command is passed, <b>systemd-analyze time</b> is implied.</p> <h3>systemd-analyze time</h3>
<p>This command prints the time spent in the kernel before userspace has been reached, the time spent in the initrd before normal system userspace has been reached, and the time normal system userspace took to initialize. Note that these measurements simply measure the time passed up to the point where all system services have been spawned, but not necessarily until they fully finished initialization or the disk is idle.</p>
<p><b>Example 1. Show how long the boot took</b></p>
 <pre># in a container
$ systemd-analyze time
Startup finished in 296ms (userspace)
multi-user.target reached after 275ms in userspace
# on a real machine
$ systemd-analyze time
Startup finished in 2.584s (kernel) + 19.176s (initrd) + 47.847s (userspace) = 1min 9.608s
multi-user.target reached after 47.820s in userspace</pre> <h3>systemd-analyze blame</h3>
<p>This command prints a list of all running units, ordered by the time they took to initialize. This information may be used to optimize boot-up times. Note that the output might be misleading as the initialization of one service might be slow simply because it waits for the initialization of another service to complete. Also note: <b>systemd-analyze blame</b> does not display results for services with <i>Type=simple</i>, because systemd considers such services to be started immediately, hence no measurement of the initialization delays can be done. Also note that this command only shows the time units took for starting up, it does not show how long unit jobs spent in the execution queue. In particular it shows the time units spent in &quot;activating&quot; state, which is not defined for units such as device units that transition directly from &quot;inactive&quot; to &quot;active&quot;. This command hence gives an impression of the performance of program code, but cannot accurately reflect latency introduced by waiting for hardware and similar events.</p>
<p><b>Example 2. Show which units took the most time during boot</b></p>
 <pre>$ systemd-analyze blame
         32.875s pmlogger.service
         20.905s systemd-networkd-wait-online.service
         13.299s dev-vda1.device
         ...
            23ms sysroot.mount
            11ms initrd-udevadm-cleanup-db.service
             3ms sys-kernel-config.mount</pre> <h3>systemd-analyze critical-chain [<i>UNIT</i>...]</h3>
<p>This command prints a tree of the time-critical chain of units (for each of the specified <i>UNIT</i>s or for the default target otherwise). The time after the unit is active or started is printed after the &quot;@&quot; character. The time the unit takes to start is printed after the &quot;+&quot; character. Note that the output might be misleading as the initialization of services might depend on socket activation and because of the parallel execution of units. Also, similarly to the <b>blame</b> command, this only takes into account the time units spent in &quot;activating&quot; state, and hence does not cover units that never went through an &quot;activating&quot; state (such as device units that transition directly from &quot;inactive&quot; to &quot;active&quot;). Moreover, it does not show information on jobs (and in particular not jobs that timed out).</p>
<p><b>Example 3. systemd-analyze critical-chain</b></p>
 <pre>$ systemd-analyze critical-chain
multi-user.target @47.820s
└─pmie.service @35.968s +548ms
  └─pmcd.service @33.715s +2.247s
    └─network-online.target @33.712s
      └─systemd-networkd-wait-online.service @12.804s +20.905s
        └─systemd-networkd.service @11.109s +1.690s
          └─systemd-udevd.service @9.201s +1.904s
            └─systemd-tmpfiles-setup-dev.service @7.306s +1.776s
              └─kmod-static-nodes.service @6.976s +177ms
                └─systemd-journald.socket
                  └─system.slice
                    └─-.slice</pre> <h3>systemd-analyze dump [<i>pattern</i>...]</h3>
<p>Without any parameter, this command outputs a (usually very long) human-readable serialization of the complete service manager state. Optional glob pattern may be specified, causing the output to be limited to units whose names match one of the patterns. The output format is subject to change without notice and should not be parsed by applications. This command is rate limited for unprivileged users.</p>
<p><b>Example 4. Show the internal state of user manager</b></p>
 <pre>$ systemd-analyze --user dump
Timestamp userspace: Thu 2019-03-14 23:28:07 CET
Timestamp finish: Thu 2019-03-14 23:28:07 CET
Timestamp generators-start: Thu 2019-03-14 23:28:07 CET
Timestamp generators-finish: Thu 2019-03-14 23:28:07 CET
Timestamp units-load-start: Thu 2019-03-14 23:28:07 CET
Timestamp units-load-finish: Thu 2019-03-14 23:28:07 CET
-&gt; Unit proc-timer_list.mount:
        Description: /proc/timer_list
        ...
-&gt; Unit default.target:
        Description: Main user target
...</pre> <h3>systemd-analyze malloc [<i>D-Bus service</i>...]</h3>
<p>This command can be used to request the output of the internal memory state (as returned by <b><a href="/docs/linux/man/3-malloc_info/">malloc_info</a></b>(3)) of a D-Bus service. If no service is specified, the query will be sent to org.freedesktop.systemd1 (the system or user service manager). The output format is not guaranteed to be stable and should not be parsed by applications.</p>
<p>The service must implement the org.freedesktop.MemoryAllocation1 interface. In the systemd suite, it is currently only implemented by the manager.</p> <h3>systemd-analyze plot</h3>
<p>This command prints either an SVG graphic, detailing which system services have been started at what time, highlighting the time they spent on initialization, or the raw time data in JSON or table format.</p>
<p><b>Example 5. Plot a bootchart</b></p>
 <pre>$ systemd-analyze plot &gt;bootup.svg
$ eog bootup.svg&amp;</pre> <p>Note that this plot is based on the most recent per-unit timing data of loaded units. This means that if a unit gets started, then stopped and then started again the information shown will cover the most recent start cycle, not the first one. Thus it is recommended to consult this information only shortly after boot, so that this distinction does not matter. Moreover, units that are not referenced by any other unit through a dependency might be unloaded by the service manager once they terminate (and did not fail). Such units will not show up in the plot.</p> <h3>systemd-analyze dot [<i>pattern</i>...]</h3>
<p>This command generates textual dependency graph description in dot format for further processing with the GraphViz <b><a href="/docs/linux/man/1-dot/">dot</a></b>(1) tool. Use a command line like <b>systemd-analyze dot | dot -Tsvg &gt;systemd.svg</b> to generate a graphical dependency tree. Unless <b>--order</b> or <b>--require</b> is passed, the generated graph will show both ordering and requirement dependencies. Optional pattern globbing style specifications (e.g. *.target) may be given at the end. A unit dependency is included in the graph if any of these patterns match either the origin or destination node.</p>
<p><b>Example 6. Plot all dependencies of any unit whose name starts with &quot;avahi-daemon&quot;</b></p>
 <pre>$ systemd-analyze dot 'avahi-daemon.*' | dot -Tsvg &gt;avahi.svg
$ eog avahi.svg</pre> <p><b>Example 7. Plot the dependencies between all known target units</b></p>
 <pre>$ systemd-analyze dot --to-pattern='*.target' --from-pattern='*.target' \
      | dot -Tsvg &gt;targets.svg
$ eog targets.svg</pre> <h3>systemd-analyze unit-paths</h3>
<p>This command outputs a list of all directories from which unit files, .d overrides, and .wants, .requires symlinks may be loaded. Combine with <b>--user</b> to retrieve the list for the user manager instance, and <b>--global</b> for the global configuration of user manager instances.</p>
<p><b>Example 8. Show all paths for generated units</b></p>
 <pre>$ systemd-analyze unit-paths | grep '^/run'
/run/systemd/system.control
/run/systemd/transient
/run/systemd/generator.early
/run/systemd/system
/run/systemd/system.attached
/run/systemd/generator
/run/systemd/generator.late</pre> <p>Note that this verb prints the list that is compiled into <b>systemd-analyze</b> itself, and does not communicate with the running manager. Use</p>
 <pre>systemctl [--user] [--global] show -p UnitPath --value</pre> <p>to retrieve the actual list that the manager uses, with any empty directories omitted.</p> <h3>systemd-analyze exit-status [<i>STATUS</i>...]</h3>
<p>This command prints a list of exit statuses along with their &quot;class&quot;, i.e. the source of the definition (one of &quot;libc&quot;, &quot;systemd&quot;, &quot;LSB&quot;, or &quot;BSD&quot;), see the Process Exit Codes section in <b>systemd.exec</b>(5). If no additional arguments are specified, all known statuses are shown. Otherwise, only the definitions for the specified codes are shown.</p>
<p><b>Example 9. Show some example exit status names</b></p>
 <pre>$ systemd-analyze exit-status 0 1 {63..65}
NAME    STATUS CLASS
SUCCESS 0      libc
FAILURE 1      libc
-       63     -
USAGE   64     BSD
DATAERR 65     BSD</pre> <h3>systemd-analyze capability [<i>CAPABILITY</i>... | {-m | --mask} <i>MASK</i>]</h3>
<p>This command prints a list of Linux capabilities along with their numeric IDs. See <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7) for details. If no argument is specified the full list of capabilities known to the service manager and the kernel is shown. Capabilities defined by the kernel but not known to the service manager are shown as &quot;cap_???&quot;. Optionally, if arguments are specified they may refer to specific cabilities by name or numeric ID, in which case only the indicated capabilities are shown in the table.</p>
<p>Alternatively, if <b>--mask</b> is passed, a single numeric argument must be specified, which is interpreted as a hexadecimal capability mask. In this case, only the capabilities present in the mask are shown in the table. This mode is intended to aid in decoding capability sets available via various debugging interfaces (e.g. &quot;/proc/PID/status&quot;).</p>
<p><b>Example 10. Show some example capability names</b></p>
 <pre>$ systemd-analyze capability 0 1 {30..32}
NAME              NUMBER
cap_chown              0
cap_dac_override       1
cap_audit_control     30
cap_setfcap           31
cap_mac_override      32</pre> <p><b>Example 11. Decode a capability mask extracted from /proc</b></p>
 <pre>$ systemd-analyze capability -m 0000000000003c00
NAME                 NUMBER
cap_net_bind_service     10
cap_net_broadcast        11
cap_net_admin            12
cap_net_raw              13</pre> <h3>systemd-analyze condition <i>CONDITION</i>...</h3>
<p>This command will evaluate <i>Condition*=...</i> and <i>Assert*=...</i> assignments, and print their values, and the resulting value of the combined condition set. See <b>systemd.unit</b>(5) for a list of available conditions and asserts.</p>
<p><b>Example 12. Evaluate conditions that check kernel versions</b></p>
 <pre>$ systemd-analyze condition 'ConditionVersion = ! &lt;4.0' \
        'ConditionVersion = &gt;=5.1' \
        'ConditionACPower=|false' \
        'ConditionArchitecture=|!arm' \
        'AssertPathExists=/etc/os-release'
test.service: AssertPathExists=/etc/os-release succeeded.
Asserts succeeded.
test.service: ConditionArchitecture=|!arm succeeded.
test.service: ConditionACPower=|false failed.
test.service: ConditionVersion=&gt;=5.1 succeeded.
test.service: ConditionVersion=!&lt;4.0 succeeded.
Conditions succeeded.</pre> <h3>systemd-analyze syscall-filter [<i>SET</i>...]</h3>
<p>This command will list system calls contained in the specified system call set <i>SET</i>, or all known sets if no sets are specified. Argument <i>SET</i> must include the &quot;@&quot; prefix.</p> <h3>systemd-analyze filesystems [<i>SET</i>...]</h3>
<p>This command will list filesystems in the specified filesystem set <i>SET</i>, or all known sets if no sets are specified. Argument <i>SET</i> must include the &quot;@&quot; prefix.</p> <h3>systemd-analyze calendar <i>EXPRESSION</i>...</h3>
<p>This command will parse and normalize repetitive calendar time events, and will calculate when they elapse next. This takes the same input as the <i>OnCalendar=</i> setting in <b>systemd.timer</b>(5), following the syntax described in <b>systemd.time</b>(7). By default, only the next time the calendar expression will elapse is shown; use <b>--iterations=</b> to show the specified number of next times the expression elapses. Each time the expression elapses forms a timestamp, see the <b>timestamp</b> verb below.</p>
<p><b>Example 13. Show leap days in the near future</b></p>
 <pre>$ systemd-analyze calendar --iterations=5 '*-2-29 0:0:0'
  Original form: *-2-29 0:0:0
Normalized form: *-02-29 00:00:00
    Next elapse: Sat 2020-02-29 00:00:00 UTC
       From now: 11 months 15 days left
       Iter. #2: Thu 2024-02-29 00:00:00 UTC
       From now: 4 years 11 months left
       Iter. #3: Tue 2028-02-29 00:00:00 UTC
       From now: 8 years 11 months left
       Iter. #4: Sun 2032-02-29 00:00:00 UTC
       From now: 12 years 11 months left
       Iter. #5: Fri 2036-02-29 00:00:00 UTC
       From now: 16 years 11 months left</pre> <h3>systemd-analyze timestamp <i>TIMESTAMP</i>...</h3>
<p>This command parses a timestamp (i.e. a single point in time) and outputs the normalized form and the difference between this timestamp and now. The timestamp should adhere to the syntax documented in <b>systemd.time</b>(7), section &quot;PARSING TIMESTAMPS&quot;.</p>
<p><b>Example 14. Show parsing of timestamps</b></p>
 <pre>$ systemd-analyze timestamp yesterday now tomorrow
  Original form: yesterday
Normalized form: Mon 2019-05-20 00:00:00 CEST
       (in UTC): Sun 2019-05-19 22:00:00 UTC
   UNIX seconds: @15583032000
       From now: 1 day 9h ago
  Original form: now
Normalized form: Tue 2019-05-21 09:48:39 CEST
       (in UTC): Tue 2019-05-21 07:48:39 UTC
   UNIX seconds: @1558424919.659757
       From now: 43us ago
  Original form: tomorrow
Normalized form: Wed 2019-05-22 00:00:00 CEST
       (in UTC): Tue 2019-05-21 22:00:00 UTC
   UNIX seconds: @15584760000
       From now: 14h left</pre> <h3>systemd-analyze timespan <i>EXPRESSION</i>...</h3>
<p>This command parses a time span (i.e. a difference between two timestamps) and outputs the normalized form and the equivalent value in microseconds. The time span should adhere to the syntax documented in <b>systemd.time</b>(7), section &quot;PARSING TIME SPANS&quot;. Values without units are parsed as seconds.</p>
<p><b>Example 15. Show parsing of timespans</b></p>
 <pre>$ systemd-analyze timespan 1s 300s '1year 0.000001s'
Original: 1s
      μs: 1000000
   Human: 1s
Original: 300s
      μs: 300000000
   Human: 5min
Original: 1year 0.000001s
      μs: 31557600000001
   Human: 1y 1us</pre> <h3>systemd-analyze cat-config <i>NAME</i>|<i>PATH</i>...</h3>
<p>This command is similar to <b>systemctl cat</b>, but operates on config files. It will copy the contents of a config file and any drop-ins to standard output, using the usual systemd set of directories and rules for precedence. Each argument must be either an absolute path including the prefix (such as /etc/systemd/logind.conf or /usr/lib/systemd/logind.conf), or a name relative to the prefix (such as systemd/logind.conf).</p>
<p><b>Example 16. Showing logind configuration</b></p>
 <pre>$ systemd-analyze cat-config systemd/logind.conf
# /etc/systemd/logind.conf
...
[Login]
NAutoVTs=8
...
# /usr/lib/systemd/logind.conf.d/20-test.conf
... some override from another package
# /etc/systemd/logind.conf.d/50-override.conf
... some administrator override</pre> <h3>systemd-analyze compare-versions <i>VERSION1</i> [<i>OP</i>] <i>VERSION2</i></h3>
<p>This command has two distinct modes of operation, depending on whether the operator <i>OP</i> is specified.</p>
<p>In the first mode — when <i>OP</i> is not specified —, it will compare the two version strings and print either &quot;<i>VERSION1</i> &lt; <i>VERSION2</i>&quot;, or &quot;<i>VERSION1</i> == <i>VERSION2</i>&quot;, or &quot;<i>VERSION1</i> &gt; <i>VERSION2</i>&quot; as appropriate.</p>
<p>The exit status is <b>0</b> if the versions are equal, <b>11</b> if the version of the right is smaller, and <b>12</b> if the version of the left is smaller. (This matches the convention used by <b>rpmdev-vercmp</b>.)</p>
<p>In the second mode — when <i>OP</i> is specified — it will compare the two version strings using the operation <i>OP</i> and return <b>0</b> (success) if they condition is satisfied, and <b>1</b> (failure) otherwise. <b>OP</b> may be <b>lt</b>, <b>le</b>, <b>eq</b>, <b>ne</b>, <b>ge</b>, <b>gt</b>. In this mode, no output is printed. (This matches the convention used by <b><a href="/docs/linux/man/1-dpkg/">dpkg</a></b>(1) <b>--compare-versions</b>.)</p>
<p><b>Example 17. Compare versions of a package</b></p>
 <pre>$ systemd-analyze compare-versions systemd-250~rc1.fc36.aarch64 systemd-251.fc36.aarch64
systemd-250~rc1.fc36.aarch64 &lt; systemd-251.fc36.aarch64
$ echo $?
12
$ systemd-analyze compare-versions 1 lt 2; echo $?
0
$ systemd-analyze compare-versions 1 ge 2; echo $?
1</pre> <h3>systemd-analyze verify <i>FILE</i>...</h3>
<p>This command will load unit files and print warnings if any errors are detected. Files specified on the command line will be loaded, but also any other units referenced by them. A unit's name on disk can be overridden by specifying an alias after a colon; see below for an example. The full unit search path is formed by combining the directories for all command line arguments, and the usual unit load paths. The variable <i>$SYSTEMD_UNIT_PATH</i> is supported, and may be used to replace or augment the compiled in set of unit load paths; see <b>systemd.unit</b>(5). All units files present in the directories containing the command line arguments will be used in preference to the other paths. If a template unit without an instance name is specified (e.g. foo@.service), &quot;test_instance&quot; will be used as the instance name, which can be controlled by <b>--instance=</b> option.</p>
<p>The following errors are currently detected:</p>

<p>•unknown sections and directives,</p>

<p>•missing dependencies which are required to start the given unit,</p>

<p>•man pages listed in <i>Documentation=</i> which are not found in the system,</p>

<p>•commands listed in <i>ExecStart=</i> and similar which are not found in the system or not executable.</p>
<p><b>Example 18. Misspelt directives</b></p>
 <pre>$ cat ./user.slice
[Unit]
WhatIsThis=11
Documentation=man:nosuchfile(1)
Requires=different.service
[Service]
Description=x
$ systemd-analyze verify ./user.slice
[./user.slice:9] Unknown lvalue 'WhatIsThis' in section 'Unit'
[./user.slice:13] Unknown section 'Service'. Ignoring.
Error: org.freedesktop.systemd1.LoadFailed:
   Unit different.service failed to load:
   No such file or directory.
Failed to create user.slice/start: Invalid argument
user.slice: man nosuchfile(1) command failed with code 16</pre> <p><b>Example 19. Missing service units</b></p>
 <pre>$ tail ./a.socket ./b.socket
==&gt; ./a.socket &lt;==
[Socket]
ListenStream=100
==&gt; ./b.socket &lt;==
[Socket]
ListenStream=100
Accept=yes
$ systemd-analyze verify ./a.socket ./b.socket
Service a.service not loaded, a.socket cannot be started.
Service b@0.service not loaded, b.socket cannot be started.</pre> <p><b>Example 20. Aliasing a unit</b></p>
 <pre>$ cat /tmp/source
[Unit]
Description=Hostname printer
[Service]
Type=simple
ExecStart=/usr/bin/echo %H
MysteryKey=true
$ systemd-analyze verify /tmp/source
Failed to prepare filename /tmp/source: Invalid argument
$ systemd-analyze verify /tmp/source:alias.service
alias.service:7: Unknown key name 'MysteryKey' in section 'Service', ignoring.</pre> <h3>systemd-analyze security [<i>UNIT</i>...]</h3>
<p>This command analyzes the security and sandboxing settings of one or more specified service units. If at least one unit name is specified the security settings of the specified service units are inspected and a detailed analysis is shown. If no unit name is specified, all currently loaded, long-running service units are inspected and a terse table with results shown. The command checks for various security-related service settings, assigning each a numeric &quot;exposure level&quot; value, depending on how important a setting is. It then calculates an overall exposure level for the whole unit, which is an estimation in the range 0.0...10.0 indicating how exposed a service is security-wise. High exposure levels indicate very little applied sandboxing. Low exposure levels indicate tight sandboxing and strongest security restrictions. Note that this only analyzes the per-service security features systemd itself implements. This means that any additional security mechanisms applied by the service code itself are not accounted for. The exposure level determined this way should not be misunderstood: a high exposure level neither means that there is no effective sandboxing applied by the service code itself, nor that the service is actually vulnerable to remote or local attacks. High exposure levels do indicate however that most likely the service might benefit from additional settings applied to them.</p>
<p>Please note that many of the security and sandboxing settings individually can be circumvented — unless combined with others. For example, if a service retains the privilege to establish or undo mount points many of the sandboxing options can be undone by the service code itself. Due to that is essential that each service uses the most comprehensive and strict sandboxing and security settings possible. The tool will take into account some of these combinations and relationships between the settings, but not all. Also note that the security and sandboxing settings analyzed here only apply to the operations executed by the service code itself. If a service has access to an IPC system (such as D-Bus) it might request operations from other services that are not subject to the same restrictions. Any comprehensive security and sandboxing analysis is hence incomplete if the IPC access policy is not validated too.</p>
<p><b>Example 21. Analyze systemd-logind.service</b></p>
 <pre>$ systemd-analyze security --no-pager systemd-logind.service
  NAME                DESCRIPTION                              EXPOSURE
✗ PrivateNetwork=     Service has access to the host's network      0.5
✗ User=/DynamicUser=  Service runs as root user                     0.4
✗ DeviceAllow=        Service has no device ACL                     0.2
✓ IPAddressDeny=      Service blocks all IP address ranges
...
→ Overall exposure level for systemd-logind.service: 4.1 OK 🙂</pre> <h3>systemd-analyze inspect-elf <i>FILE</i>...</h3>
<p>This command will load the specified files, and if they are ELF objects (executables, libraries, core files, etc.) it will parse the embedded packaging metadata, if any, and print it in a table or json format. See the <b>Package Metadata for Executable Files</b>[1] document for more information.</p>
<p><b>Example 22. Print information about a core file as JSON</b></p>
 <pre>$ systemd-analyze inspect-elf --json=pretty \
        core.fsverity.1000.f77dac5dc161402aa44e15b7dd9dcf97.58561.1637106137000000
{
        &quot;elfType&quot; : &quot;coredump&quot;,
        &quot;elfArchitecture&quot; : &quot;AMD x86-64&quot;,
        &quot;/home/bluca/git/fsverity-utils/fsverity&quot; : {
                &quot;type&quot; : &quot;deb&quot;,
                &quot;name&quot; : &quot;fsverity-utils&quot;,
                &quot;version&quot; : &quot;1.3-1&quot;,
                &quot;buildId&quot; : &quot;7c895ecd2a271f93e96268f479fdc3c64a2ec4ee&quot;
        },
        &quot;/home/bluca/git/fsverity-utils/libfsverity.so.0&quot; : {
                &quot;type&quot; : &quot;deb&quot;,
                &quot;name&quot; : &quot;fsverity-utils&quot;,
                &quot;version&quot; : &quot;1.3-1&quot;,
                &quot;buildId&quot; : &quot;b5e428254abf14237b0ae70ed85fffbb98a78f88&quot;
        }
}</pre> <h3>systemd-analyze dlopen-metadata <i>FILE</i></h3>
<p>This command will load the specified file, and if it is an ELF object (executables, libraries, core files, etc.) it will parse the embedded dlopen metadata, if any, and print it in a table or json format. See the <b>dlopen() Metadata for ELF Files</b>[2] document for more information.</p> <h3>systemd-analyze fdstore <i>UNIT</i>...</h3>
<p>Lists the current contents of the specified service unit's file descriptor store. This shows names, inode types, device numbers, inode numbers, paths and open modes of the open file descriptors. The specified units must have <i>FileDescriptorStoreMax=</i> enabled, see <b>systemd.service</b>(5) for details.</p>
<p><b>Example 23. Table output</b></p>
 <pre>$ systemd-analyze fdstore systemd-journald.service
FDNAME TYPE DEVNO   INODE RDEVNO PATH             FLAGS
stored sock 0:8   4218620 -      socket:[4218620] ro
stored sock 0:8   4213198 -      socket:[4213198] ro
stored sock 0:8   4213190 -      socket:[4213190] ro
...</pre> <p>Note: the &quot;DEVNO&quot; column refers to the major/minor numbers of the device node backing the file system the file descriptor's inode is on. The &quot;RDEVNO&quot; column refers to the major/minor numbers of the device node itself if the file descriptor refers to one. Compare with corresponding <i>.st_dev</i> and <i>.st_rdev</i> fields in <b>struct stat</b> (see <b><a href="/docs/linux/man/2-stat/">stat</a></b>(2) for details). The listed inode numbers in the &quot;INODE&quot; column are on the file system indicated by &quot;DEVNO&quot;.</p> <h3>systemd-analyze image-policy <i>POLICY</i>...</h3>
<p>This command analyzes the specified image policy string, as per <b>systemd.image-policy</b>(7). The policy is normalized and simplified. For each currently defined partition identifier (as per the <b>UAPI.2 Discoverable Partitions Specification</b>[3]) the effect of the image policy string is shown in tabular form.</p>
<p><b>Example 24. Example Output</b></p>
 <pre>$ systemd-analyze image-policy swap=encrypted:usr=read-only-on+verity:root=encrypted
Analyzing policy: root=encrypted:usr=verity+read-only-on:swap=encrypted
       Long form: root=encrypted:usr=verity+read-only-on:swap=encrypted:=unused+absent
PARTITION       MODE        READ-ONLY GROWFS
root            encrypted   -         -
usr             verity      yes       -
home            ignore      -         -
srv             ignore      -         -
esp             ignore      -         -
xbootldr        ignore      -         -
swap            encrypted   -         -
root-verity     ignore      -         -
usr-verity      unprotected yes       -
root-verity-sig ignore      -         -
usr-verity-sig  ignore      -         -
tmp             ignore      -         -
var             ignore      -         -
default         ignore      -         -</pre> <h3>systemd-analyze has-tpm2</h3>
<p>Reports whether the system is equipped with a usable TPM2 device. If a TPM2 device has been discovered, is supported, and is being used by firmware, by the OS kernel drivers and by userspace (i.e. systemd) this prints &quot;yes&quot; and exits with exit status zero. If no such device is discovered/supported/used, prints &quot;no&quot;. Otherwise, prints &quot;partial&quot;. In either of these two cases exits with non-zero exit status. It also shows five lines indicating separately whether firmware, drivers, the system, the kernel and libraries discovered/support/use TPM2. Currently, required libraries are libtss2-esys.so.0, libtss2-rc.so.0, and libtss2-mu.so.0. The requirement may be changed in the future release.</p>
<p>Note, this checks for TPM 2.0 devices only, and does not consider TPM 1.2 at all.</p>
<p>Combine with <b>--quiet</b> to suppress the output.</p>
<p><b>Example 25. Example Output</b></p>
 <pre>yes
+firmware
+driver
+system
+subsystem
+libraries
  +libtss2-esys.so.0
  +libtss2-rc.so.0
  +libtss2-mu.so.0</pre> <p>Added in version 257.</p> <h3>systemd-analyze identify-tpm2</h3>
<p>Shows vendor information about the TPM 2.0 device discovered.</p>
<p><b>Example 26. Example Output</b></p>
 <pre>  Family Indicator: 2.0
             Level: 0
          Revision: 1.59
Specification Date: Mon 2023-01-09
      Manufacturer: STM
     Vendor String: ST33KTPM2XSPI
  Firmware Version: 9.258
   Modalias String: fi2.0:lv0:rv1.59:sy2023:sd9:mfSTM:vsST33KTPM2XSPI:ty0:fw9.258.0:</pre> <p>Added in version 260.</p> <h3>systemd-analyze pcrs [<i>PCR</i>...]</h3>
<p>This command shows the known TPM2 PCRs along with their identifying names and current values.</p>
<p><b>Example 27. Example Output</b></p>
 <pre>$ systemd-analyze pcrs
NR NAME                SHA256
 0 platform-code       bcd2eb527108bbb1f5528409bcbe310aa9b74f687854cc5857605993f3d9eb11
 1 platform-config     b60622856eb7ce52637b80f30a520e6e87c347daa679f3335f4f1a600681bb01
 2 external-code       1471262403e9a62f9c392941300b4807fbdb6f0bfdd50abfab752732087017dd
 3 external-config     3d458cfe55cc03ea1f443f1562beec8df51c75e14a9fcf9a7234a13f198e7969
 4 boot-loader-code    939f7fa1458e1f7ce968874d908e524fc0debf890383d355e4ce347b7b78a95c
 5 boot-loader-config  864c61c5ea5ecbdb6951e6cb6d9c1f4b4eac79772f7fe13b8bece569d83d3768
 6 -                   3d458cfe55cc03ea1f443f1562beec8df51c75e14a9fcf9a7234a13f198e7969
 7 secure-boot-policy  9c905bd9b9891bfb889b90a54c4b537b889cfa817c4389cc25754823a9443255
 8 -                   0000000000000000000000000000000000000000000000000000000000000000
 9 kernel-initrd       9caa29b128113ef42aa53d421f03437be57211e5ebafc0fa8b5d4514ee37ff0c
10 ima                 5ea9e3dab53eb6b483b6ec9e3b2c712bea66bca1b155637841216e0094387400
11 kernel-boot         0000000000000000000000000000000000000000000000000000000000000000
12 kernel-config       627ffa4b405e911902fe1f1a8b0164693b31acab04f805f15bccfe2209c7eace
13 sysexts             0000000000000000000000000000000000000000000000000000000000000000
14 shim-policy         0000000000000000000000000000000000000000000000000000000000000000
15 system-identity     0000000000000000000000000000000000000000000000000000000000000000
16 debug               0000000000000000000000000000000000000000000000000000000000000000
17 -                   ffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff
18 -                   ffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff
19 -                   ffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff
20 -                   ffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff
21 -                   ffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff
22 -                   ffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff
23 application-support 0000000000000000000000000000000000000000000000000000000000000000</pre> <h3>systemd-analyze nvpcrs [<i>NVPCR</i>...]</h3>
<p>This command shows the known TPM2 NvPCRs (additional PCRs stored in TPM2 NV indexes) along with their identifying names and current values.</p>
<p><b>Example 28. Example Output</b></p>
 <pre>$ systemd-analyze nvpcrs
NAME         NVINDEX VALUE
cryptsetup 0x1d10201 f400543943cc7215557ce672872ace5382e6d53177cc459078ba9277e41588d9
hardware   0x1d10200 e155474936d7d74c893e6ece1099a2311d572cf23becea159dabf282db754284</pre> <p>Added in version 259.</p> <h3>systemd-analyze srk [&gt;<i>FILE</i>]</h3>
<p>This command reads the Storage Root Key (SRK) from the TPM2 device, and writes it in marshalled TPM2B_PUBLIC format to stdout. The output is non-printable data, so it should be redirected to a file or into a pipe.</p>
<p><b>Example 29. Save the Storage Root Key to srk.tpm2b_public</b></p>
 <pre>systemd-analyze srk &gt;srk.tpm2b_public</pre> <h3>systemd-analyze architectures [<i>NAME</i>...]</h3>
<p>Lists all known CPU architectures, and which ones are native. The listed architecture names are those <i>ConditionArchitecture=</i> supports, see <b>systemd.unit</b>(5) for details. If architecture names are specified only those specified are listed.</p>
<p><b>Example 30. Table output</b></p>
 <pre>$ systemd-analyze architectures
NAME        SUPPORT
alpha       foreign
arc         foreign
arc-be      foreign
arm         foreign
arm64       foreign
...
sparc       foreign
sparc64     foreign
tilegx      foreign
x86         secondary
x86-64      native</pre> <h3>systemd-analyze smbios11</h3>
<p>Shows a list of SMBIOS Type #11 strings passed to the system. Also see <b>smbios-type-11</b>(7).</p>
<p><b>Example 31. Example output</b></p>
 <pre>$ systemd-analyze smbios11
io.systemd.stub.kernel-cmdline-extra=console=ttyS0
io.systemd.credential.binary:ssh.ephemeral-authorized_keys-all=c3NoLWVkMjU1MTkgQUFBQUMzTnphQzFsWkRJMU5URTVBQUFBSURGd20xbFp4WlRGclJteG9ZQlozOTYzcE1uYlJCaDMwM1MxVXhLSUM2NmYgbGVubmFydEB6ZXRhCg==
io.systemd.credential:vmm.notify_socket=vsock-stream:2:254570042
3 SMBIOS Type #11 strings passed.</pre> <p>Added in version 257.</p> <h3>systemd-analyze chid</h3>
<p>Shows a list of Computer Hardware IDs (CHIDs) of the local system. These IDs identify the system's computer hardware, based on SMBIOS data. See <b>Using Computer Hardware IDs (CHIDs)</b>[4] for details about CHIDs.</p>
<p><b>Example 32. Example output</b></p>
 <pre>$ systemd-analyze chid
TYPE INPUT  CHID
   3 MFPSmp 520537c0-3b59-504f-b062-9682ea236b21
   4 MFPS-- edf05dc8-a53d-5b2c-8023-630bca2a2463
   5 MFP--- ebc6a4d9-ec48-537a-916b-c69fa4fdd814
   6 M--Smp 5ebe4bba-f598-5e90-9ff2-9fd0d3211465
   7 M--S-- 1a3fb835-b42a-5f9c-a38c-eff5bfd5c41d
   8 M-P-mp 2a831dce-8163-5bad-8406-435b8c752dd8
   9 M-P--- 7c21c878-4a75-50f7-9816-21e811588da0
  10 MF--mp 9a003537-bcc5-500e-b10a-8d8892e4fc64
  11 MF---- bb9122bb-8a5c-50d2-a742-a85beb719909
  13 M---mp bfc36935-5032-5987-a0a3-6311f01de33a
LEGEND: M → sys_vendor (LENOVO) ┄ F → product_family (ThinkPad X1 Carbon Gen 9) ┄ P → product_name (20XW0055GE)
        S → product_sku (LENOVO_MT_20XW_BU_Think_FM_ThinkPad X1 Carbon Gen 9) ┄ m → board_vendor (LENOVO)
        p → board_name (20XW0055GE)</pre> <p>Added in version 258.</p> <h3>systemd-analyze transient-settings <i>TYPE</i>...</h3>
<p>Lists properties that can be set for various unit types via command line interfaces, in particular <b><a href="/docs/linux/man/1-systemctl/">systemctl</a></b>(1) <b>set-property</b> and <b>--property=</b>/<b>--automount-property=</b> options in <b><a href="/docs/linux/man/1-systemd-run/">systemd-run</a></b>(1), <b><a href="/docs/linux/man/1-systemd-nspawn/">systemd-nspawn</a></b>(1), and <b><a href="/docs/linux/man/1-systemd-mount/">systemd-mount</a></b>(1). Those assignments are possible for a subset of the properties that can be set in config files, see <b>systemd.unit</b>(5), <b>systemd.exec</b>(5), <b>systemd.resource-control</b>(5), and the other unit-type-specific pages. The <i>TYPE</i> argument must be a unit type (&quot;service&quot;, &quot;socket&quot;, ...). The properties that apply to the specific types are listed.</p>
<p>Note: D-Bus properties documented in <b>org.freedesktop.systemd1</b>(5) form a partially overlapping set with the lists generated by this command. Many D-Bus properties and transient settings share the same names, but for example, <i>LogRateLimitIntervalSec=</i> is described in <b>systemd.exec</b>(5) and would be listed by this command, but the corresponding D-Bus property described in <b>systemd.exec</b>(5) is <i>LogRateLimitIntervalUSec</i>.</p>
<p>This verb is intended primarily for programmatic generation of shell completions.</p>
<p>Added in version 258.</p> <h3>systemd-analyze unit-shell <i>SERVICE</i> [<i>command</i>...]</h3>
<p>The given command runs on the namespace of the specified running service. If no command is given, spawn and attach a shell with the namespace to the service.</p>
<p><b>Example 33. Example output</b></p>
 <pre>$ systemd-analyze unit-shell systemd-resolved.service ls
bin   dev  etc	   home  lib	lib64	lost+found  mnt  proc  run   srv  tmp  var	vmlinuz.old
boot  efi  exitrd  init  lib32	libx32	media	    opt  root  sbin  sys  usr  vmlinuz	work</pre> <p>Added in version 258.</p> <h3>systemd-analyze unit-gdb <i>SERVICE</i></h3>
<p>Spawn and attach a debugger to the given service. By default, <b><a href="/docs/linux/man/1-gdb/">gdb</a></b>(1) will be used. This may be changed using the <b>--debugger=</b> option or the <i>$SYSTEMD_DEBUGGER</i> environment variable. Use the <b>--debugger-arguments=</b> option to pass extra command line arguments to the debugger and quote as appropriate when <i>ARGS</i> contain whitespace (See Example).</p>
<p><b>Example 34. </b></p>
 <pre>$ systemd-analyze --debugger-arguments=&quot;-batch -ex 'info all-registers'&quot; unit-gdb systemd-oomd.service</pre> <p>Added in version 258.</p> <h2>OPTIONS</h2>
<p>The following options are understood:</p>
<p><b>--system</b></p>
<p>Operates on the system systemd instance. This is the implied default.</p><p>Added in version 209.</p> <p><b>--user</b></p>
<p>Operates on the user systemd instance.</p><p>Added in version 186.</p> <p><b>--global</b></p>
<p>Operates on the system-wide configuration for user systemd instance.</p><p>Added in version 238.</p> <p><b>--order</b>, <b>--require</b></p>
<p>When used in conjunction with the <b>dot</b> command (see above), selects which dependencies are shown in the dependency graph. If <b>--order</b> is passed, only dependencies of type <i>After=</i> or <i>Before=</i> are shown. If <b>--require</b> is passed, only dependencies of type <i>Requires=</i>, <i>Requisite=</i>, <i>BindsTo=</i>, <i>Wants=</i>, and <i>Conflicts=</i> are shown. If neither is passed, this shows dependencies of all these types.</p><p>Added in version 198.</p> <p><b>--from-pattern=</b>, <b>--to-pattern=</b></p>
<p>When used in conjunction with the <b>dot</b> command (see above), this selects which relationships are shown in the dependency graph. Both options require a <b><a href="/docs/linux/man/7-glob/">glob</a></b>(7) pattern as an argument, which will be matched against the left-hand and the right-hand, respectively, nodes of a relationship.</p><p>Each of these can be used more than once, in which case the unit name must match one of the values. When tests for both sides of the relation are present, a relation must pass both tests to be shown. When patterns are also specified as positional arguments, they must match at least one side of the relation. In other words, patterns specified with those two options will trim the list of edges matched by the positional arguments, if any are given, and fully determine the list of edges shown otherwise.</p>
<p>Added in version 201.</p> <p><b>--fuzz=</b><b></b><i>timespan</i></p>
<p>When used in conjunction with the <b>critical-chain</b> command (see above), also show units, which finished <i>timespan</i> earlier, than the latest unit in the same level. The unit of <i>timespan</i> is seconds unless specified with a different unit, e.g. &quot;50ms&quot;.</p><p>Added in version 203.</p> <p><b>--man=no</b></p>
<p>Do not invoke <b><a href="/docs/linux/man/1-man/">man</a></b>(1) to verify the existence of man pages listed in <i>Documentation=</i>.</p><p>Added in version 235.</p> <p><b>--generators</b></p>
<p>Invoke unit generators, see <b>systemd.generator</b>(7). Some generators require root privileges. Under a normal user, running with generators enabled will generally result in some warnings.</p><p>Added in version 235.</p> <p><b>--instance=NAME</b></p>
<p>Specifies fallback instance name for template units. This will be used when one or more template units without an instance name (e.g. foo@.service) specified for <b>systemd-analyze condition</b> with <b>--unit=</b>, <b>systemd-analyze security</b>, and <b>systemd-analyze verify</b>. If unspecified, &quot;test_instance&quot; will be used.</p><p>Added in version 257.</p> <p><b>--recursive-errors=</b><b></b><i>MODE</i></p>
<p>Control verification of units and their dependencies and whether <b>systemd-analyze verify</b> exits with a non-zero process exit status or not. With <b>yes</b>, return a non-zero process exit status when warnings arise during verification of either the specified unit or any of its associated dependencies. With <b>no</b>, return a non-zero process exit status when warnings arise during verification of only the specified unit. With <b>one</b>, return a non-zero process exit status when warnings arise during verification of either the specified unit or its immediate dependencies. If this option is not specified, zero is returned as the exit status regardless whether warnings arise during verification or not.</p><p>Added in version 250.</p> <p><b>--root=</b><b></b><i>PATH</i></p>
<p>With <b>cat-config</b>, <b>verify</b>, <b>condition</b>, <b>unit-gdb</b>, and <b>security</b> when used with <b>--offline=</b>, operate on files underneath the specified root path <i>PATH</i>.</p><p>Added in version 239.</p> <p><b>--image=</b><b></b><i>PATH</i></p>
<p>With <b>cat-config</b>, <b>verify</b>, <b>condition</b> and <b>security</b> when used with <b>--offline=</b>, operate on files inside the specified image path <i>PATH</i>.</p><p>Added in version 250.</p> <p><b>--image-policy=</b><b></b><i>policy</i></p>
<p>Takes an image policy string as argument, as per <b>systemd.image-policy</b>(7). The policy is enforced when operating on the disk image specified via <b>--image=</b>, see above. If not specified, defaults to the &quot;*&quot; policy, i.e. all recognized file systems in the image are used.</p>
<p><b>--offline=</b><b></b><i>BOOL</i></p>
<p>With <b>security</b>, perform an offline security review of the specified unit files, i.e. does not have to rely on PID 1 to acquire security information for the files like the <b>security</b> verb when used by itself does. This means that <b>--offline=</b> can be used with <b>--root=</b> and <b>--image=</b> as well. If a unit's overall exposure level is above that set by <b>--threshold=</b> (default value is 100), <b>--offline=</b> will return an error.</p><p>Added in version 250.</p> <p><b>--profile=</b><b></b><i>PATH</i></p>
<p>With <b>security</b> <b>--offline=</b>, takes into consideration the specified portable profile when assessing unit settings. The profile can be passed by name, in which case the well-known system locations will be searched, or it can be the full path to a specific drop-in file.</p><p>Added in version 250.</p> <p><b>--threshold=</b><b></b><i>NUMBER</i></p>
<p>With <b>security</b>, allow the user to set a custom value to compare the overall exposure level with, for the specified unit files. If a unit's overall exposure level, is greater than that set by the user, <b>security</b> will return an error. <b>--threshold=</b> can be used with <b>--offline=</b> as well and its default value is 100.</p><p>Added in version 250.</p> <p><b>--security-policy=</b><b></b><i>PATH</i></p>
<p>With <b>security</b>, allow the user to define a custom set of requirements formatted as a JSON file against which to compare the specified unit file(s) and determine their overall exposure level to security threats.</p><p><b>Table 1. Accepted Assessment Test Identifiers</b></p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Assessment Test Identifier</b></td> </tr> <tr> <td>UserOrDynamicUser</td> </tr> <tr> <td>SupplementaryGroups</td> </tr> <tr> <td>PrivateMounts</td> </tr> <tr> <td>PrivateDevices</td> </tr> <tr> <td>PrivateTmp</td> </tr> <tr> <td>PrivateNetwork</td> </tr> <tr> <td>PrivateUsers</td> </tr> <tr> <td>ProtectControlGroups</td> </tr> <tr> <td>ProtectKernelModules</td> </tr> <tr> <td>ProtectKernelTunables</td> </tr> <tr> <td>ProtectKernelLogs</td> </tr> <tr> <td>ProtectClock</td> </tr> <tr> <td>ProtectHome</td> </tr> <tr> <td>ProtectHostname</td> </tr> <tr> <td>ProtectSystem</td> </tr> <tr> <td>RootDirectoryOrRootImage</td> </tr> <tr> <td>LockPersonality</td> </tr> <tr> <td>MemoryDenyWriteExecute</td> </tr> <tr> <td>NoNewPrivileges</td> </tr> <tr> <td>CapabilityBoundingSet_CAP_SYS_ADMIN</td> </tr> <tr> <td>CapabilityBoundingSet_CAP_SET_UID_GID_PCAP</td> </tr> <tr> <td>CapabilityBoundingSet_CAP_SYS_PTRACE</td> </tr> <tr> <td>CapabilityBoundingSet_CAP_SYS_TIME</td> </tr> <tr> <td>CapabilityBoundingSet_CAP_NET_ADMIN</td> </tr> <tr> <td>CapabilityBoundingSet_CAP_SYS_RAWIO</td> </tr> <tr> <td>CapabilityBoundingSet_CAP_SYS_MODULE</td> </tr> <tr> <td>CapabilityBoundingSet_CAP_AUDIT</td> </tr> <tr> <td>CapabilityBoundingSet_CAP_SYSLOG</td> </tr> <tr> <td>CapabilityBoundingSet_CAP_SYS_NICE_RESOURCE</td> </tr> <tr> <td>CapabilityBoundingSet_CAP_MKNOD</td> </tr> <tr> <td>CapabilityBoundingSet_CAP_CHOWN_FSETID_SETFCAP</td> </tr> <tr> <td>CapabilityBoundingSet_CAP_DAC_FOWNER_IPC_OWNER</td> </tr> <tr> <td>CapabilityBoundingSet_CAP_KILL</td> </tr> <tr> <td>CapabilityBoundingSet_CAP_NET_BIND_SERVICE_BROADCAST_RAW</td> </tr> <tr> <td>CapabilityBoundingSet_CAP_SYS_BOOT</td> </tr> <tr> <td>CapabilityBoundingSet_CAP_MAC</td> </tr> <tr> <td>CapabilityBoundingSet_CAP_LINUX_IMMUTABLE</td> </tr> <tr> <td>CapabilityBoundingSet_CAP_IPC_LOCK</td> </tr> <tr> <td>CapabilityBoundingSet_CAP_SYS_CHROOT</td> </tr> <tr> <td>CapabilityBoundingSet_CAP_BLOCK_SUSPEND</td> </tr> <tr> <td>CapabilityBoundingSet_CAP_WAKE_ALARM</td> </tr> <tr> <td>CapabilityBoundingSet_CAP_LEASE</td> </tr> <tr> <td>CapabilityBoundingSet_CAP_SYS_TTY_CONFIG</td> </tr> <tr> <td>CapabilityBoundingSet_CAP_BPF</td> </tr> <tr> <td>UMask</td> </tr> <tr> <td>KeyringMode</td> </tr> <tr> <td>ProtectProc</td> </tr> <tr> <td>ProcSubset</td> </tr> <tr> <td>NotifyAccess</td> </tr> <tr> <td>RemoveIPC</td> </tr> <tr> <td>Delegate</td> </tr> <tr> <td>RestrictRealtime</td> </tr> <tr> <td>RestrictSUIDSGID</td> </tr> <tr> <td>RestrictNamespaces_user</td> </tr> <tr> <td>RestrictNamespaces_mnt</td> </tr> <tr> <td>RestrictNamespaces_ipc</td> </tr> <tr> <td>RestrictNamespaces_pid</td> </tr> <tr> <td>RestrictNamespaces_cgroup</td> </tr> <tr> <td>RestrictNamespaces_uts</td> </tr> <tr> <td>RestrictNamespaces_net</td> </tr> <tr> <td>RestrictAddressFamilies_AF_INET_INET6</td> </tr> <tr> <td>RestrictAddressFamilies_AF_UNIX</td> </tr> <tr> <td>RestrictAddressFamilies_AF_NETLINK</td> </tr> <tr> <td>RestrictAddressFamilies_AF_PACKET</td> </tr> <tr> <td>RestrictAddressFamilies_OTHER</td> </tr> <tr> <td>SystemCallArchitectures</td> </tr> <tr> <td>SystemCallFilter_swap</td> </tr> <tr> <td>SystemCallFilter_obsolete</td> </tr> <tr> <td>SystemCallFilter_clock</td> </tr> <tr> <td>SystemCallFilter_cpu_emulation</td> </tr> <tr> <td>SystemCallFilter_debug</td> </tr> <tr> <td>SystemCallFilter_mount</td> </tr> <tr> <td>SystemCallFilter_module</td> </tr> <tr> <td>SystemCallFilter_raw_io</td> </tr> <tr> <td>SystemCallFilter_reboot</td> </tr> <tr> <td>SystemCallFilter_privileged</td> </tr> <tr> <td>SystemCallFilter_resources</td> </tr> <tr> <td>IPAddressDeny</td> </tr> <tr> <td>DeviceAllow</td> </tr> <tr> <td>AmbientCapabilities</td> </tr>
</table>
<p>See example &quot;JSON Policy&quot; below.</p>
<p>Added in version 250.</p> <p><b>--json=</b><b></b><i>MODE</i></p>
<p>With the <b>security</b> command, generate a JSON formatted output of the security analysis table. The format is a JSON array with objects containing the following fields: <i>set</i> which indicates if the setting has been enabled or not, <i>name</i> which is what is used to refer to the setting, <i>json_field</i> which is the JSON compatible identifier of the setting, <i>description</i> which is an outline of the setting state, and <i>exposure</i> which is a number in the range 0.0...10.0, where a higher value corresponds to a higher security threat. The JSON version of the table is printed to standard output. The <i>MODE</i> passed to the option can be one of three: <b>off</b> which is the default, <b>pretty</b> and <b>short</b> which respectively output a prettified or shorted JSON version of the security table. With the <b>plot</b> command, generate a JSON formatted output of the raw time data. The format is a JSON array with objects containing the following fields: <i>name</i> which is the unit name, <i>activated</i> which is the time after startup the service was activated, <i>activating</i> which is how long after startup the service was initially started, <i>time</i> which is how long the service took to activate from when it was initially started, <i>deactivated</i> which is the time after startup that the service was deactivated, <i>deactivating</i> which is the time after startup that the service was initially told to deactivate.</p><p>Added in version 250.</p> <p><b>--iterations=</b><b></b><i>NUMBER</i></p>
<p>When used with the <b>calendar</b> command, show the specified number of iterations the specified calendar expression will elapse next. Defaults to 1.</p><p>Added in version 242.</p> <p><b>--base-time=</b><b></b><i>TIMESTAMP</i></p>
<p>When used with the <b>calendar</b> command, show next iterations relative to the specified point in time. If not specified, defaults to the current time.</p><p>Added in version 244.</p> <p><b>--unit=</b><b></b><i>UNIT</i></p>
<p>When used with the <b>condition</b> command, evaluate all the <i>Condition*=...</i> and <i>Assert*=...</i> assignments in the specified unit file. The full unit search path is formed by combining the directories for the specified unit with the usual unit load paths. The variable <i>$SYSTEMD_UNIT_PATH</i> is supported, and may be used to replace or augment the compiled in set of unit load paths; see <b>systemd.unit</b>(5). All units files present in the directory containing the specified unit will be used in preference to the other paths. If a template unit without an instance name is specified (e.g. foo@.service), &quot;test_instance&quot; will be used as the instance name, which can be controlled by <b>--instance=</b> option.</p><p>Added in version 250.</p> <p><b>--table</b></p>
<p>When used with the <b>plot</b> command, the raw time data is output in a table.</p><p>Added in version 253.</p> <p><b>--no-legend</b></p>
<p>When used with the <b>plot</b> command in combination with either <b>--table</b> or <b>--json=</b>, no legends or hints are included in the output.</p><p>Added in version 253.</p> <p><b>-H</b>, <b>--host=</b></p>
<p>Execute the operation remotely. Specify a hostname, or a username and hostname separated by &quot;@&quot;, to connect to. The hostname may optionally be suffixed by a port ssh is listening on, separated by &quot;:&quot;, and then a container name, separated by &quot;/&quot;, which connects directly to a specific container on the specified host. This will use SSH to talk to the remote machine manager instance. Container names may be enumerated with <b>machinectl -H </b><b></b><i>HOST</i>. Put IPv6 addresses in brackets.</p>
<p><b>-M</b>, <b>--machine=</b></p>
<p>Execute operation on a local container. Specify a container name to connect to, optionally prefixed by a user name to connect as and a separating &quot;@&quot; character. If the special string &quot;.host&quot; is used in place of the container name, a connection to the local system is made (which is useful to connect to a specific user's user bus: &quot;--user --machine=lennart@.host&quot;). If the &quot;@&quot; syntax is not used, the connection is made as root user. If the &quot;@&quot; syntax is used either the left hand side or the right hand side may be omitted (but not both) in which case the local user name and &quot;.host&quot; are implied.</p>
<p><b>-q</b>, <b>--quiet</b></p>
<p>Suppress hints and other non-essential output.</p><p>Added in version 250.</p> <p><b>--tldr</b></p>
<p>With <b>cat-config</b>, only print the &quot;interesting&quot; parts of the configuration files, skipping comments and empty lines and section headers followed only by comments and empty lines.</p><p>Added in version 255.</p> <p><b>--scale-svg=</b><b></b><i>FACTOR</i></p>
<p>When used with the <b>plot</b> command, the x-axis of the plot can be stretched by FACTOR (default: 1.0).</p><p>Added in version 257.</p> <p><b>--detailed</b></p>
<p>When used with the <b>plot</b> command, activation timestamps details can be seen in SVG plot.</p><p>Added in version 257.</p> <p><b>--drm-device=</b><b></b><i>PATH</i></p>
<p>When provided with the <b>chid</b> command, use this sysfs path to a DRM device to fetch EDID from. Example: /sys/class/drm/card1-HDMI-A-1/</p><p>Added in version 258.</p> <p><b>--debugger=</b><b></b><i>DEBUGGER</i></p>
<p>Use the given debugger for the <b>unit-gdb</b> command. If not given and <i>$SYSTEMD_DEBUGGER</i> is unset, then <b><a href="/docs/linux/man/1-gdb/">gdb</a></b>(1) will be used.</p><p>Added in version 258.</p> <p><b>-A</b> <i>ARGS</i>, <b>--debugger-arguments=</b><b></b><i>ARGS</i></p>
<p>Pass the given <i>ARGS</i> as extra command line arguments to the debugger.</p><p>Added in version 258.</p> <p><b>-h</b>, <b>--help</b></p>
<p>Print a short help text and exit.</p>
<p><b>--version</b></p>
<p>Print a short version string and exit.</p>
<p><b>--no-pager</b></p>
<p>Do not pipe output into a pager.</p> <h2>EXIT STATUS</h2>
<p>For most verbs, <b>0</b> is returned on success, and a non-zero failure code otherwise.</p>
<p>For the verb <b>compare-versions</b>, in the two-argument form, <b>12</b>, <b>0</b>, or <b>11</b> are returned if the second version string is respectively larger than, equal to, or smaller than the first. In the three-argument form, <b>0</b> or <b>1</b> are returned when the condition is respectively true or false.</p>
<p>For the verb <b>has-tpm2</b>, <b>0</b> is returned if a TPM2 device is discovered, supported, and used by firmware, driver, and userspace (i.e. <b>systemd</b>). Otherwise, the OR combination of the value <b>1</b> (in case firmware support is missing), <b>2</b> (in case driver support is missing), and <b>4</b> (in case userspace support is missing). If no TPM2 support is available at all, value <b>7</b> is hence returned.</p> <h2>ENVIRONMENT</h2>
<p><i>$SYSTEMD_LOG_LEVEL</i></p>
<p>The maximum log level of emitted messages (messages with a higher log level, i.e. less important ones, will be suppressed). Takes a comma-separated list of values. A value may be either one of (in order of decreasing importance) <b>emerg</b>, <b>alert</b>, <b>crit</b>, <b>err</b>, <b>warning</b>, <b>notice</b>, <b>info</b>, <b>debug</b>, or an integer in the range 0...7. See <b><a href="/docs/linux/man/3-syslog/">syslog</a></b>(3) for more information. Each value may optionally be prefixed with one of <b>console</b>, <b>syslog</b>, <b>kmsg</b> or <b>journal</b> followed by a colon to set the maximum log level for that specific log target (e.g. <b>SYSTEMD_LOG_LEVEL=debug,console:info</b> specifies to log at debug level except when logging to the console which should be at info level). Note that the global maximum log level takes priority over any per target maximum log levels.</p>
<p><i>$SYSTEMD_LOG_COLOR</i></p>
<p>A boolean. If true, messages written to the tty will be colored according to priority.</p><p>This setting is only useful when messages are written directly to the terminal, because <b><a href="/docs/linux/man/1-journalctl/">journalctl</a></b>(1) and other tools that display logs will color messages based on the log level on their own.</p> <p><i>$SYSTEMD_LOG_TIME</i></p>
<p>A boolean. If true, console log messages will be prefixed with a timestamp.</p><p>This setting is only useful when messages are written directly to the terminal or a file, because <b><a href="/docs/linux/man/1-journalctl/">journalctl</a></b>(1) and other tools that display logs will attach timestamps based on the entry metadata on their own.</p> <p><i>$SYSTEMD_LOG_LOCATION</i></p>
<p>A boolean. If true, messages will be prefixed with a filename and line number in the source code where the message originates.</p><p>Note that the log location is often attached as metadata to journal entries anyway. Including it directly in the message text can nevertheless be convenient when debugging programs.</p> <p><i>$SYSTEMD_LOG_TID</i></p>
<p>A boolean. If true, messages will be prefixed with the current numerical thread ID (TID).</p><p>Note that the this information is attached as metadata to journal entries anyway. Including it directly in the message text can nevertheless be convenient when debugging programs.</p> <p><i>$SYSTEMD_LOG_TARGET</i></p>
<p>The destination for log messages. One of <b>console</b> (log to the attached tty), <b>console-prefixed</b> (log to the attached tty but with prefixes encoding the log level and &quot;facility&quot;, see <b><a href="/docs/linux/man/3-syslog/">syslog</a></b>(3), <b>kmsg</b> (log to the kernel circular log buffer), <b>journal</b> (log to the journal), <b>journal-or-kmsg</b> (log to the journal if available, and to kmsg otherwise), <b>auto</b> (determine the appropriate log target automatically, the default), <b>null</b> (disable log output).</p>
<p><i>$SYSTEMD_LOG_RATELIMIT_KMSG</i></p>
<p>Whether to ratelimit kmsg or not. Takes a boolean. Defaults to &quot;true&quot;. If disabled, systemd will not ratelimit messages written to kmsg.</p>
<p><i>$SYSTEMD_PAGER</i>, <i>$PAGER</i></p>
<p>Pager to use when <b>--no-pager</b> is not given. <i>$SYSTEMD_PAGER</i> is used if set; otherwise <i>$PAGER</i> is used. If neither <i>$SYSTEMD_PAGER</i> nor <i>$PAGER</i> are set, a set of well-known pager implementations is tried in turn, including <b><a href="/docs/linux/man/1-less/">less</a></b>(1) and <b><a href="/docs/linux/man/1-more/">more</a></b>(1), until one is found. If no pager implementation is discovered, no pager is invoked. Setting those environment variables to an empty string or the value &quot;cat&quot; is equivalent to passing <b>--no-pager</b>.</p><p>Note: if <i>$SYSTEMD_PAGERSECURE</i> is not set, <i>$SYSTEMD_PAGER</i> and <i>$PAGER</i> can only be used to disable the pager (with &quot;cat&quot; or &quot;&quot;), and are otherwise ignored.</p> <p><i>$SYSTEMD_LESS</i></p>
<p>Override the options passed to <b>less</b> (by default &quot;FRSXMK&quot;).</p><p>Users might want to change two options in particular:</p>
<p><b>K</b></p>
<p>This option instructs the pager to exit immediately when Ctrl+C is pressed. To allow <b>less</b> to handle Ctrl+C itself to switch back to the pager command prompt, unset this option.</p><p>If the value of <i>$SYSTEMD_LESS</i> does not include &quot;K&quot;, and the pager that is invoked is <b>less</b>, Ctrl+C will be ignored by the executable, and needs to be handled by the pager.</p> <p><b>X</b></p>
<p>This option instructs the pager to not send termcap initialization and deinitialization strings to the terminal. It is set by default to allow command output to remain visible in the terminal even after the pager exits. Nevertheless, this prevents some pager functionality from working, in particular paged output cannot be scrolled with the mouse.</p>
<p>Note that setting the regular <i>$LESS</i> environment variable has no effect for <b>less</b> invocations by systemd tools.</p>
<p>See <b><a href="/docs/linux/man/1-less/">less</a></b>(1) for more discussion.</p> <p><i>$SYSTEMD_LESSCHARSET</i></p>
<p>Override the charset passed to <b>less</b> (by default &quot;utf-8&quot;, if the invoking terminal is determined to be UTF-8 compatible).</p><p>Note that setting the regular <i>$LESSCHARSET</i> environment variable has no effect for <b>less</b> invocations by systemd tools.</p> <p><i>$SYSTEMD_PAGERSECURE</i></p>
<p>Common pager commands like <b><a href="/docs/linux/man/1-less/">less</a></b>(1), in addition to &quot;paging&quot;, i.e. scrolling through the output, support opening of or writing to other files and running arbitrary shell commands. When commands are invoked with elevated privileges, for example under <b><a href="/docs/linux/man/8-sudo/">sudo</a></b>(8) or <b><a href="/docs/linux/man/1-pkexec/">pkexec</a></b>(1), the pager becomes a security boundary. Care must be taken that only programs with strictly limited functionality are used as pagers, and unintended interactive features like opening or creation of new files or starting of subprocesses are not allowed. &quot;Secure mode&quot; for the pager may be enabled as described below, <i>if the pager supports that</i> (most pagers are not written in a way that takes this into consideration). It is recommended to either explicitly enable &quot;secure mode&quot; or to completely disable the pager using <b>--no-pager</b> or <i>PAGER=cat</i> when allowing untrusted users to execute commands with elevated privileges.</p><p>This option takes a boolean argument. When set to true, the &quot;secure mode&quot; of the pager is enabled. In &quot;secure mode&quot;, <b>LESSSECURE=1</b> will be set when invoking the pager, which instructs the pager to disable commands that open or create new files or start new subprocesses. Currently only <b><a href="/docs/linux/man/1-less/">less</a></b>(1) is known to understand this variable and implement &quot;secure mode&quot;.</p>
<p>When set to false, no limitation is placed on the pager. Setting <i>SYSTEMD_PAGERSECURE=0</i> or not removing it from the inherited environment may allow the user to invoke arbitrary commands.</p>
<p>When <i>$SYSTEMD_PAGERSECURE</i> is not set, systemd tools attempt to automatically figure out if &quot;secure mode&quot; should be enabled and whether the pager supports it. &quot;Secure mode&quot; is enabled if the effective UID is not the same as the owner of the login session, see <b><a href="/docs/linux/man/2-geteuid/">geteuid</a></b>(2) and <b><a href="/docs/linux/man/3-sd_pid_get_owner_uid/">sd_pid_get_owner_uid</a></b>(3), or when running under <b><a href="/docs/linux/man/8-sudo/">sudo</a></b>(8) or similar tools (<i>$SUDO_UID</i> is set [5]). In those cases, <i>SYSTEMD_PAGERSECURE=1</i> will be set and pagers which are not known to implement &quot;secure mode&quot; will not be used at all. Note that this autodetection only covers the most common mechanisms to elevate privileges and is intended as convenience. It is recommended to explicitly set <i>$SYSTEMD_PAGERSECURE</i> or disable the pager.</p>
<p>Note that if the <i>$SYSTEMD_PAGER</i> or <i>$PAGER</i> variables are to be honoured, other than to disable the pager, <i>$SYSTEMD_PAGERSECURE</i> must be set too.</p> <p><i>$SYSTEMD_COLORS</i></p>
<p>Takes a boolean argument, or a special value. By default (unset), <b>systemd</b> and related utilities will use colors in their output if possible. If <i>$COLORTERM</i> is set to &quot;truecolor&quot; or &quot;24bit&quot;, 24-bit colors will be enabled, 256 colors otherwise, unless <i>$NO_COLOR</i> or <i>$TERM</i> indicates colors are disabled.</p><p><b>true</b></p>
<p>Same as unset, except that <i>$NO_COLOR</i> is ignored.</p>
<p><b>false</b></p>
<p>The output will be monochrome.</p>
<p>&quot;16&quot;, &quot;256&quot;, &quot;24bit&quot;</p>
<p>Always use the base 16 ANSI colors, 256 colors, or 24 bit color, respectively.</p>
<p>&quot;auto-16&quot;, &quot;auto-256&quot;, &quot;auto-24bit&quot;</p>
<p>Use the given quantity of colours, subject to <i>$TERM</i>, and what the console is connected to.</p> <p><i>$SYSTEMD_URLIFY</i></p>
<p>The value must be a boolean. Controls whether clickable links should be generated in the output for terminal emulators supporting this. This can be specified to override the decision that <b>systemd</b> makes based on <i>$TERM</i> and other conditions.</p> <h2>EXAMPLES</h2>
<p><b>Example 35. JSON Policy</b></p>
<p>The JSON file passed as a path parameter to <b>--security-policy=</b> has a top-level JSON object, with keys being the assessment test identifiers mentioned above. The values in the file should be JSON objects with one or more of the following fields: <b>description_na</b> (string), <b>description_good</b> (string), <b>description_bad</b> (string), <b>weight</b> (unsigned integer), and <b>range</b> (unsigned integer). If any of these fields corresponding to a specific id of the unit file is missing from the JSON object, the default built-in field value corresponding to that same id is used for security analysis as default. The weight and range fields are used in determining the overall exposure level of the unit files: the value of each setting is assigned a badness score, which is multiplied by the policy weight and divided by the policy range to determine the overall exposure that the setting implies. The computed badness is summed across all settings in the unit file, normalized to the 1...100 range, and used to determine the overall exposure level of the unit. By allowing users to manipulate these fields, the 'security' verb gives them the option to decide for themself which ids are more important and hence should have a greater effect on the exposure level. A weight of &quot;0&quot; means the setting will not be checked.</p>
 <pre>{
  &quot;PrivateDevices&quot;:
    {
    &quot;description_good&quot;: &quot;Service has no access to hardware devices&quot;,
    &quot;description_bad&quot;: &quot;Service potentially has access to hardware devices&quot;,
    &quot;weight&quot;: 1000,
    &quot;range&quot;: 1
    },
  &quot;PrivateMounts&quot;:
    {
    &quot;description_good&quot;: &quot;Service cannot install system mounts&quot;,
    &quot;description_bad&quot;: &quot;Service may install system mounts&quot;,
    &quot;weight&quot;: 1000,
    &quot;range&quot;: 1
    },
  &quot;PrivateNetwork&quot;:
    {
    &quot;description_good&quot;: &quot;Service has no access to the host's network&quot;,
    &quot;description_bad&quot;: &quot;Service has access to the host's network&quot;,
    &quot;weight&quot;: 2500,
    &quot;range&quot;: 1
    },
  &quot;PrivateTmp&quot;:
    {
    &quot;description_good&quot;: &quot;Service has no access to other software's temporary files&quot;,
    &quot;description_bad&quot;: &quot;Service has access to other software's temporary files&quot;,
    &quot;weight&quot;: 1000,
    &quot;range&quot;: 1
    },
  &quot;PrivateUsers&quot;:
    {
    &quot;description_good&quot;: &quot;Service does not have access to other users&quot;,
    &quot;description_bad&quot;: &quot;Service has access to other users&quot;,
    &quot;weight&quot;: 1000,
    &quot;range&quot;: 1
    }
}</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b><a href="/docs/linux/man/1-systemctl/">systemctl</a></b>(1)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>Package Metadata for Executable Files</dd>
</dl>
<p>https://systemd.io/PACKAGE_METADATA_FOR_EXECUTABLE_FILES/</p>
<dl> 
<dt> 2.</dt> 
<dd>dlopen() Metadata for ELF Files</dd>
</dl>
<p>https://systemd.io/ELF_DLOPEN_METADATA/</p>
<dl> 
<dt> 3.</dt> 
<dd>UAPI.2 Discoverable Partitions Specification</dd>
</dl>
<p>https://uapi-group.org/specifications/specs/discoverable_partitions_specification</p>
<dl> 
<dt> 4.</dt> 
<dd>Using Computer Hardware IDs (CHIDs)</dd>
</dl>
<p>https://learn.microsoft.com/en-us/windows-hardware/drivers/dashboard/using-chids</p>
<dl> 
<dt> 5.</dt> 
<dd>It is recommended for other tools to set and check <i>$SUDO_UID</i> as appropriate, treating it is a common interface.  </dd>
</dl>
