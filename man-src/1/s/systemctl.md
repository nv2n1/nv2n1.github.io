---

title: "systemctl(1)"
name: "systemctl"
section: "1"
letter: "s"
url: "/docs/linux/man/1-systemctl/"
description: "systemctl – Control the systemd system and service manager"
---

<p>systemctl &#8211; Control the systemd system and service manager</p> <h2>SYNOPSIS</h2>
<pre><code>systemctl [OPTIONS...] COMMAND [UNIT...]</code></pre><h2>DESCRIPTION</h2>
<p><b>systemctl</b> may be used to introspect and control the state of the &quot;systemd&quot; system and service manager. Please refer to <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1) for an introduction into the basic concepts and functionality this tool manages.</p> <h2>COMMANDS</h2>
<p>The following commands are understood:</p> <h3>Unit Commands (Introspection and Modification)</h3>
<p><b>list-units</b> [<i>PATTERN</i>...]</p>
<p>List units that <b>systemd</b> currently has in memory. This includes units that are either referenced directly or through a dependency, units that are pinned by applications programmatically, or units that were active in the past and have failed. By default, only units which are active, have pending jobs, or have failed are shown; this can be changed with option <b>--all</b>. If one or more <i>PATTERN</i>s are specified, only units matching one of them are shown. The units that are shown are additionally filtered by <b>--type=</b> and <b>--state=</b> if those options are specified.
<p>Note that this command does not show unit templates, but only instances of unit templates. Units templates that are not instantiated are not runnable, and will thus never show up in the output of this command. Specifically this means that foo@.service will never be shown in this list &#8212; unless instantiated, e.g. as foo@bar.service. Use <b>list-unit-files</b> (see below) for listing installed unit template files.</p>
<p>Produces output similar to</p>

<p>
<pre>
<br/>
  UNIT                         LOAD   ACTIVE SUB     DESCRIPTION
<br/>
  sys-module-fuse.device       loaded active plugged /sys/module/fuse
<br/>
  -.mount                      loaded active mounted Root Mount
<br/>
  boot-efi.mount               loaded active mounted /boot/efi
<br/>
  systemd-journald.service     loaded active running Journal Service
<br/>
  systemd-logind.service       loaded active running Login Service
&#9679; user@1000.service            loaded failed failed  User Manager for UID 1000
<br/>
  ...
<br/>
  systemd-tmpfiles-clean.timer loaded active waiting Daily Cleanup of Temporary Directories
LOAD   = Reflects whether the unit definition was properly loaded.
ACTIVE = The high-level unit activation state, i.e. generalization of SUB.
SUB    = The low-level unit activation state, values depend on unit type.
123 loaded units listed. Pass --all to see loaded but inactive units, too.
To show all installed unit files use 'systemctl list-unit-files'.</pre>
</p>
<p>The header and the last unit of a given type are underlined if the terminal supports that. A colored dot is shown next to services which were masked, not found, or otherwise failed.</p>
<p>The LOAD column shows the load state, one of <b>loaded</b>, <b>not-found</b>, <b>bad-setting</b>, <b>error</b>, <b>masked</b>. The ACTIVE columns shows the general unit state, one of the following:</p>
<p><b>Table&#160;1.&#160;Unit ACTIVE states</b></p>
<table border="1" style="border-style: solid;"> <tr> <td><b>State</b></td> <td><b>Description</b></td> </tr> <tr> <td><i>active</i></td> <td>Started, bound, plugged in, ..., depending on the unit type.</td> </tr> <tr> <td><i>inactive</i></td> <td>Stopped, unbound, unplugged, ..., depending on the unit type.</td> </tr> <tr> <td><i>failed</i></td> <td>Similar to <b>inactive</b>, but the unit failed in some way (process returned error code on exit, crashed, an operation timed out, or after too many restarts).</td> </tr> <tr> <td><i>activating</i></td> <td>Changing from <b>inactive</b> to <b>active</b>.</td> </tr> <tr> <td><i>deactivating</i></td> <td>Changing from <b>active</b> to <b>inactive</b>.</td> </tr> <tr> <td><i>maintenance</i></td> <td>Unit is <b>inactive</b> and a maintenance operation is in progress.</td> </tr> <tr> <td><i>reloading</i></td> <td>Unit is <b>active</b> and it is reloading its configuration.</td> </tr> <tr> <td><i>refreshing</i></td> <td>Unit is <b>active</b> and a new mount is being activated in its namespace.</td> </tr>
</table>
<p>The SUB column shows the unit-type-specific detailed state of the unit, possible values vary by unit type. The list of possible LOAD, ACTIVE, and SUB states is not constant and new systemd releases may both add and remove values.</p>

<p>
<pre>systemctl --state=help</pre>
</p>
<p>command may be used to display the current set of possible values.</p>
<p>This is the default command.</p>
</p>
<p><b>list-automounts</b> [<i>PATTERN</i>...]</p>
<p>List automount units currently in memory, ordered by mount path. If one or more <i>PATTERN</i>s are specified, only automount units matching one of them are shown. Produces output similar to

<p>
<pre>WHAT        WHERE                    MOUNTED IDLE TIMEOUT UNIT
/dev/sdb1   /mnt/test                no      120s         mnt-test.automount
binfmt_misc /proc/sys/fs/binfmt_misc yes     0            proc-sys-fs-binfmt_misc.automount
2 automounts listed.</pre>
</p>
<p>Also see <b>--show-types</b>, <b>--all</b>, and <b>--state=</b>.</p>
<p>Added in version 252.</p>
</p>
<p><b>list-paths</b> [<i>PATTERN</i>...]</p>
<p>List path units currently in memory, ordered by path. If one or more <i>PATTERN</i>s are specified, only path units matching one of them are shown. Produces output similar to

<p>
<pre>PATH                           CONDITION         UNIT                               ACTIVATES
/run/systemd/ask-password      DirectoryNotEmpty systemd-ask-password-plymouth.path systemd-ask-password-plymouth.service
/run/systemd/ask-password      DirectoryNotEmpty systemd-ask-password-wall.path     systemd-ask-password-wall.service
/var/cache/cups/org.cups.cupsd PathExists        cups.path                          cups.service
3 paths listed.</pre>
</p>
<p>Also see <b>--show-types</b>, <b>--all</b>, and <b>--state=</b>.</p>
<p>Added in version 254.</p>
</p>
<p><b>list-sockets</b> [<i>PATTERN</i>...]</p>
<p>List socket units currently in memory, ordered by listening address. If one or more <i>PATTERN</i>s are specified, only socket units matching one of them are shown. Produces output similar to

<p>
<pre>LISTEN           UNIT                        ACTIVATES
kobject-uevent 1 systemd-udevd-kernel.socket systemd-udevd.service
/dev/rfkill      systemd-rfkill.socket       systemd-rfkill.service
...
5 sockets listed.</pre>
</p>
<p>Note: because the addresses might contains spaces, this output is not suitable for programmatic consumption.</p>
<p>Also see <b>--show-types</b>, <b>--all</b>, and <b>--state=</b>.</p>
<p>Added in version 202.</p>
</p>
<p><b>list-timers</b> [<i>PATTERN</i>...]</p>
<p>List timer units currently in memory, ordered by the time they elapse next. If one or more <i>PATTERN</i>s are specified, only units matching one of them are shown. Produces output similar to

<p>
<pre>NEXT                         LEFT          LAST                         PASSED     UNIT                         ACTIVATES
-                            -             Thu 2017-02-23 13:40:29 EST  3 days ago ureadahead-stop.timer        ureadahead-stop.service
Sun 2017-02-26 18:55:42 EST  1min 14s left Thu 2017-02-23 13:54:44 EST  3 days ago systemd-tmpfiles-clean.timer systemd-tmpfiles-clean.service
Sun 2017-02-26 20:37:16 EST  1h 42min left Sun 2017-02-26 11:56:36 EST  6h ago     apt-daily.timer              apt-daily.service
Sun 2017-02-26 20:57:49 EST  2h 3min left  Sun 2017-02-26 11:56:36 EST  6h ago     snapd.refresh.timer          snapd.refresh.service</pre>
</p>
<p><i>NEXT</i> shows the next time the timer will run.</p>
<p><i>LEFT</i> shows how long till the next time the timer runs.</p>
<p><i>LAST</i> shows the last time the timer ran.</p>
<p><i>PASSED</i> shows how long has passed since the timer last ran.</p>
<p><i>UNIT</i> shows the name of the timer</p>
<p><i>ACTIVATES</i> shows the name the service the timer activates when it runs.</p>
<p>Also see <b>--all</b> and <b>--state=</b>.</p>
<p>Added in version 209.</p>
</p>
<p><b>is-active </b><b></b><i>PATTERN</i><b>...</b></p>
<p>Check whether any of the specified units are active (i.e. running). Returns an exit code <b>0</b> if at least one is active, or non-zero otherwise. Unless <b>--quiet</b> is specified, this will also print the current unit state to standard output.</p>
<p><b>is-failed </b><b>[</b><i>PATTERN</i>...]</p>
<p>Check whether any of the specified units is in the &quot;failed&quot; state. If no unit is specified, check whether there are any failed units or ordering cycles, which corresponds to the &quot;degraded&quot; state returned by <b>is-system-running</b>. Returns an exit code <b>0</b> if at least one has failed, non-zero otherwise. Unless <b>--quiet</b> is specified, this will also print the current unit or system state to standard output.
<p>Added in version 197.</p>
</p>
<p><b>status</b> [<i>PATTERN</i>...|<i>PID</i>...]]</p>
<p>Show runtime status information about the whole system or about one or more units followed by most recent log data from the journal. If no positional arguments are specified, and no unit filter is given with <b>--type=</b>, <b>--state=</b>, or <b>--failed</b>, shows the status of the whole system. If combined with <b>--all</b>, follows that with the status of all units. If positional arguments are specified, each positional argument is treated as either a unit name to show, or a glob pattern to show units whose names match that pattern, or a PID to show the unit containing that PID. When <b>--type=</b>, <b>--state=</b>, or <b>--failed</b> are used, units are additionally filtered by the TYPE and ACTIVE state.
<p>This function is intended to generate human-readable output. If you are looking for computer-parsable output, use <b>show</b> instead. By default, this function only shows 10 lines of output and ellipsizes lines to fit in the terminal window. This can be changed with <b>--lines</b> and <b>--full</b>, see above. In addition, <b>journalctl --unit=</b><b></b><i>NAME</i> or <b>journalctl --user-unit=</b><b></b><i>NAME</i> use a similar filter for messages and might be more convenient.</p>
<p>Note that this operation only displays <i>runtime</i> status, i.e. information about the current invocation of the unit (if it is running) or the most recent invocation (if it is not running anymore, and has not been released from memory). Information about earlier invocations, invocations from previous system boots, or prior invocations that have already been released from memory may be retrieved via <b>journalctl --unit=</b>.</p>
<p>systemd implicitly loads units as necessary, so just running the <b>status</b> will attempt to load a file. The command is thus not useful for determining if something was already loaded or not. The units may possibly also be quickly unloaded after the operation is completed if there's no reason to keep it in memory thereafter.</p>
<p><b>Example&#160;1.&#160;Example output from systemctl status</b></p>

<p>
<pre>$ systemctl status bluetooth
&#9679; bluetooth.service - Bluetooth service
<br/>
   Loaded: loaded (/usr/lib/systemd/system/bluetooth.service; enabled; preset: enabled)
<br/>
   Active: active (running) since Wed 2017-01-04 13:54:04 EST; 1 weeks 0 days ago
<br/>
     Docs: man:bluetoothd(8)
<br/>
 Main PID: 930 (bluetoothd)
<br/>
   Status: &quot;Running&quot;
<br/>
    Tasks: 1
<br/>
   Memory: 648.0K
<br/>
      CPU: 435ms
<br/>
   CGroup: /system.slice/bluetooth.service
<br/>
           &#9492;&#9472;930 /usr/lib/bluetooth/bluetoothd
Jan 12 10:46:45 example.com bluetoothd[8900]: Not enough free handles to register service
Jan 12 10:46:45 example.com bluetoothd[8900]: Current Time Service could not be registered
Jan 12 10:46:45 example.com bluetoothd[8900]: gatt-time-server: Input/output error (5)</pre>
</p>
<p>The dot (&quot;&#9679;&quot;) uses color on supported terminals to summarize the unit state at a glance. Along with its color, its shape varies according to its state: &quot;inactive&quot; or &quot;maintenance&quot; is a white circle (&quot;&#9675;&quot;), &quot;active&quot; is a green dot (&quot;&#9679;&quot;), &quot;deactivating&quot; is a white dot, &quot;failed&quot; or &quot;error&quot; is a red cross (&quot;&#215;&quot;), and &quot;reloading&quot; or &quot;refreshing&quot; is a green clockwise circle arrow (&quot;&#8635;&quot;).</p>
<p>The &quot;Loaded:&quot; line in the output will show &quot;loaded&quot; if the unit has been loaded into memory. Other possible values for &quot;Loaded:&quot; include: &quot;error&quot; if there was a problem loading it, &quot;not-found&quot; if no unit file was found for this unit, &quot;bad-setting&quot; if an essential unit file setting could not be parsed and &quot;masked&quot; if the unit file has been masked. Along with showing the path to the unit file, this line will also show the enablement state. Enabled units are included in the dependency network between units, and thus are started at boot or via some other form of activation. See the full table of possible enablement states &#8212; including the definition of &quot;masked&quot; &#8212; in the documentation for the <b>is-enabled</b> command.</p>
<p>The &quot;Active:&quot; line shows active state. The value is usually &quot;active&quot; or &quot;inactive&quot;. Active could mean started, bound, plugged in, etc depending on the unit type. The unit could also be in process of changing states, reporting a state of &quot;activating&quot; or &quot;deactivating&quot;. A special &quot;failed&quot; state is entered when the service failed in some way, such as a crash, exiting with an error code or timing out. If the failed state is entered the cause will be logged for later reference.</p>
</p>
<p><b>show</b> [<i>PATTERN</i>...|<i>JOB</i>...]</p>
<p>Show properties of one or more units, jobs, or the manager itself. If no argument is specified, properties of the manager will be shown. If a unit name is specified, properties of the unit are shown, and if a job ID is specified, properties of the job are shown. By default, empty properties are suppressed. Use <b>--all</b> to show those too. To select specific properties to show, use <b>--property=</b>. This command is intended to be used whenever computer-parsable output is required. Use <b>status</b> if you are looking for formatted human-readable output.
<p>Many properties shown by <b>systemctl show</b> map directly to configuration settings of the system and service manager and its unit files. Note that the properties shown by the command are generally more low-level, normalized versions of the original configuration settings and expose runtime state in addition to configuration. For example, properties shown for service units include the service's current main process identifier as &quot;MainPID&quot; (which is runtime state), and time settings are always exposed as properties ending in the &quot;...USec&quot; suffix even if a matching configuration options end in &quot;...Sec&quot;, because microseconds is the normalized time unit used internally by the system and service manager.</p>
<p>For details about many of these properties, see the documentation of the D-Bus interface backing these properties, see <b>org.freedesktop.systemd1</b>(5).</p>
</p>
<p><b>cat </b><b></b><i>PATTERN</i><b>...</b></p>
<p>Show backing files of one or more units. Prints the &quot;fragment&quot; and &quot;drop-ins&quot; (source files) of units. Each file is preceded by a comment which includes the file name. Note that this shows the contents of the backing files on disk, which might not match the system manager's understanding of these units if any unit files were updated on disk and the <b>daemon-reload</b> command was not issued since.
<p>Added in version 209.</p>
</p>
<p><b>help </b><b></b><i>PATTERN</i><b>...|</b><b></b><i>PID</i><b>...</b></p>
<p>Show manual pages for one or more units, if available. If a PID is given, the manual pages for the unit the process belongs to are shown.
<p>Added in version 185.</p>
</p>
<p><b>list-dependencies</b> [<i>UNIT</i>...]</p>
<p>Shows units required and wanted by the specified units. This recursively lists units following the <i>Requires=</i>, <i>Requisite=</i>, <i>Wants=</i>, <i>ConsistsOf=</i>, <i>BindsTo=</i>, and <i>Upholds=</i> dependencies. If no units are specified, default.target is implied.
<p>The units that are shown are additionally filtered by <b>--type=</b> and <b>--state=</b> if those options are specified. Note that we will not be able to use a tree structure in this case, so <b>--plain</b> is implied.</p>
<p>By default, only target units are recursively expanded. When <b>--all</b> is passed, all other units are recursively expanded as well.</p>
<p>Options <b>--reverse</b>, <b>--after</b>, <b>--before</b> may be used to change what types of dependencies are shown.</p>
<p>Note that this command only lists units currently loaded into memory by the service manager. In particular, this command is not suitable to get a comprehensive list at all reverse dependencies on a specific unit, as it will not list the dependencies declared by units currently not loaded.</p>
<p>Added in version 198.</p>
</p>
<p><b>start </b><b></b><i>PATTERN</i><b>...</b></p>
<p>Start (activate) one or more units specified on the command line.
<p>Note that unit glob patterns expand to names of units currently in memory. Units which are not active and are not in a failed state usually are not in memory, and will not be matched by any pattern. In addition, in case of instantiated units, systemd is often unaware of the instance name until the instance has been started. Therefore, using glob patterns with <b>start</b> has limited usefulness. Also, secondary alias names of units are not considered.</p>
<p>Option <b>--all</b> may be used to also operate on inactive units which are referenced by other loaded units. Note that this is not the same as operating on &quot;all&quot; possible units, because as the previous paragraph describes, such a list is ill-defined. Nevertheless, <b>systemctl start --all </b><b></b><i>GLOB</i> may be useful if all the units that should match the pattern are pulled in by some target which is known to be loaded.</p>
</p>
<p><b>stop </b><b></b><i>PATTERN</i><b>...</b></p>
<p>Stop (deactivate) one or more units specified on the command line.
<p>This command will fail if the unit does not exist or if stopping of the unit is prohibited (see <i>RefuseManualStop=</i> in <b>systemd.unit</b>(5)). It will <i>not</i> fail if any of the commands configured to stop the unit (<i>ExecStop=</i>, etc.) fail, because the manager will still forcibly terminate the unit.</p>
<p>If a unit that gets stopped can still be triggered by other units, a warning containing the names of the triggering units is shown. <b>--no-warn</b> can be used to suppress the warning.</p>
</p>
<p><b>reload </b><b></b><i>PATTERN</i><b>...</b></p>
<p>Asks all units listed on the command line to reload their configuration. Note that this will reload the service-specific configuration, not the unit configuration file of systemd. If you want systemd to reload the configuration file of a unit, use the <b>daemon-reload</b> command. In other words: for the example case of Apache, this will reload Apache's httpd.conf in the web server, not the apache.service systemd unit file.
<p>This command should not be confused with the <b>daemon-reload</b> command.</p>
</p>
<p><b>restart </b><b></b><i>PATTERN</i><b>...</b></p>
<p>Stop and then start one or more units specified on the command line. If the units are not running yet, they will be started.
<p>Note that restarting a unit with this command does not necessarily flush out all of the unit's resources before it is started again. For example, the per-service file descriptor storage facility (see <i>FileDescriptorStoreMax=</i> in <b>systemd.service</b>(5)) will remain intact as long as the unit has a job pending, and is only cleared when the unit is fully stopped and no jobs are pending anymore. If it is intended that the file descriptor store is flushed out, too, during a restart operation an explicit <b>systemctl stop</b> command followed by <b>systemctl start</b> should be issued.</p>
</p>
<p><b>try-restart </b><b></b><i>PATTERN</i><b>...</b></p>
<p>Stop and then start one or more units specified on the command line if the units are running. This does nothing if units are not running.</p>
<p><b>enqueue-marked</b></p>
<p>Enqueue start/stop/restart/reload jobs for all units that have the respective &quot;needs-*&quot; markers set. When a unit marked for reload does not support reload, restart will be queued. Those properties can be set using <b>set-property Markers=...</b>.
<p>Note that &quot;needs-restart&quot; and &quot;needs-reload&quot; use <b>try-restart</b>/&quot;try-reload&quot; semantics: inactive units are not started. This differs from <b>reload-or-restart</b> without <b>--marked</b>, which starts units that are not yet running. Markers such as &quot;needs-start&quot; still enqueue an unconditional start job.</p>
<p>Unless <b>--no-block</b> is used, <b>systemctl</b> will wait for the queued jobs to finish.</p>
<p>Added in version 260.</p>
</p>
<p><b>reload-or-restart </b><b></b><i>PATTERN</i><b>...</b></p>
<p>Reload one or more units if they support it. If not, stop and then start them instead. If the units are not running yet, they will be started.
<p>When used in combination with <b>--marked</b>, it is a deprecated alias of <b>enqueue-marked</b>.</p>
</p>
<p><b>try-reload-or-restart </b><b></b><i>PATTERN</i><b>...</b></p>
<p>Reload one or more units if they support it. If not, stop and then start them instead. This does nothing if the units are not running.
<p>Added in version 229.</p>
</p>
<p><b>isolate </b><b></b><i>UNIT</i></p>
<p>Start the unit specified on the command line and its dependencies and stop all others, unless they have <b>IgnoreOnIsolate=yes</b> (see <b>systemd.unit</b>(5)). If a unit name with no extension is given, an extension of &quot;.target&quot; will be assumed.
<p>This command is dangerous, since it will immediately stop processes that are not enabled in the new target, possibly including the graphical environment or terminal you are currently using.</p>
<p>Note that this operation is allowed only on units where <b>AllowIsolate=</b> is enabled. See <b>systemd.unit</b>(5) for details.</p>
</p>
<p><b>kill </b><b></b><i>PATTERN</i><b>...</b></p>
<p>Send a UNIX process signal to one or more processes of the unit. Use <b>--kill-whom=</b> to select which process to send the signal to. Use <b>--signal=</b> to select the signal to send. Combine with <b>--kill-value=</b> to enqueue a POSIX Realtime Signal with an associated value.</p>
<p><b>clean </b><b></b><i>PATTERN</i><b>...</b></p>
<p>Remove the configuration, state, cache, logs, runtime or file descriptor store data of the specified units. Use <b>--what=</b> to select which kind of resource to remove. For service units this may be used to remove the directories configured with <i>ConfigurationDirectory=</i>, <i>StateDirectory=</i>, <i>CacheDirectory=</i>, <i>LogsDirectory=</i> and <i>RuntimeDirectory=</i>, see <b>systemd.exec</b>(5) for details. It may also be used to clear the file descriptor store as enabled via <i>FileDescriptorStoreMax=</i>, see <b>systemd.service</b>(5) for details. For timer units this may be used to clear out the persistent timestamp data if <i>Persistent=</i> is used and <b>--what=state</b> is selected, see <b>systemd.timer</b>(5). This command only applies to units that use either of these settings. If <b>--what=</b> is not specified, the cache and runtime data as well as the file descriptor store are removed (as these three types of resources are generally redundant and reproducible on the next invocation of the unit). Multiple values can be separated by commas. Note that the specified units must be stopped to invoke this operation.
<p><b>Table&#160;2.&#160; Possible values for --what=</b></p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Value</b></td> <td><b>Unit Setting</b></td> </tr> <tr> <td>&quot;runtime&quot;</td> <td><i>RuntimeDirectory=</i></td> </tr> <tr> <td>&quot;state&quot;</td> <td><i>StateDirectory=</i></td> </tr> <tr> <td>&quot;cache&quot;</td> <td><i>CacheDirectory=</i></td> </tr> <tr> <td>&quot;logs&quot;</td> <td><i>LogsDirectory=</i></td> </tr> <tr> <td>&quot;configuration&quot;</td> <td><i>ConfigurationDirectory=</i></td> </tr> <tr> <td>&quot;fdstore&quot;</td> <td><i>FileDescriptorStorePreserve=</i></td> </tr> <tr> <td>&quot;all&quot;</td> <td>All of the above</td> </tr> <tr> <td>&quot;help&quot;</td> <td>Show the supported values and exit</td> </tr>
</table>
<p>Added in version 243. <br/>
</p>
</p>
<p><b>freeze </b><b></b><i>PATTERN</i><b>...</b></p>
<p>Freeze one or more units specified on the command line using cgroup freezer
<p>Freezing the unit will cause all processes contained within the cgroup corresponding to the unit to be suspended. Being suspended means that unit's processes will not be scheduled to run on CPU until thawed. Note that this command is supported only on systems that use unified cgroup hierarchy. Unit is automatically thawed just before we execute a job against the unit, e.g. before the unit is stopped.</p>
<p>Added in version 246.</p>
</p>
<p><b>thaw </b><b></b><i>PATTERN</i><b>...</b></p>
<p>Thaw (unfreeze) one or more units specified on the command line.
<p>This is the inverse operation to the <b>freeze</b> command and resumes the execution of processes in the unit's cgroup.</p>
<p>Added in version 246.</p>
</p>
<p><b>set-property </b><b></b><i>UNIT</i><b> </b><b></b><i>PROPERTY</i><b>=</b><b></b><i>VALUE</i><b>...</b></p>
<p>Set the specified unit properties at runtime where this is supported. This allows changing configuration parameter properties such as resource control settings at runtime. Not all properties may be changed at runtime, but many resource control settings (primarily those in <b>systemd.resource-control</b>(5)) may. The changes are applied immediately, and stored on disk for future boots, unless <b>--runtime</b> is passed, in which case the settings only apply until the next reboot. The syntax of the property assignment follows closely the syntax of assignments in unit files.
<p>Example: <b>systemctl set-property foobar.service CPUWeight=200</b></p>
<p>If the specified unit appears to be inactive, the changes will be only stored on disk as described previously hence they will be effective when the unit will be started.</p>
<p>Note that this command allows changing multiple properties at the same time, which is preferable over setting them individually.</p>
<p>Example: <b>systemctl set-property foobar.service CPUWeight=200 MemoryMax=2G IPAccounting=yes</b></p>
<p>Like with unit file configuration settings, assigning an empty setting usually resets a property to its defaults.</p>
<p>Example: <b>systemctl set-property avahi-daemon.service IPAddressDeny=</b></p>
<p>Added in version 206.</p>
</p>
<p><b>bind</b> <i>UNIT</i> <i>PATH</i> [<i>PATH</i>]</p>
<p>Bind-mounts a file or directory from the host into the specified unit's mount namespace. The first path argument is the source file or directory on the host, the second path argument is the destination file or directory in the unit's mount namespace. When the latter is omitted, the destination path in the unit's mount namespace is the same as the source path on the host. When combined with the <b>--read-only</b> switch, a read-only bind mount is created. When combined with the <b>--mkdir</b> switch, the destination path is first created before the mount is applied.
<p>Note that this option is currently only supported for units that run within a mount namespace (e.g.: with <b>RootImage=</b>, <b>PrivateMounts=</b>, etc.). This command supports bind-mounting directories, regular files, device nodes, <b>AF_UNIX</b> socket nodes, as well as FIFOs. The bind mount is ephemeral, and it is undone as soon as the current unit process exists. Note that the namespace mentioned here, where the bind mount will be added to, is the one where the main service process runs. Other processes (those exececuted by <b>ExecReload=</b>, <b>ExecStartPre=</b>, etc.) run in distinct namespaces.</p>
<p>If supported by the kernel, any prior mount on the selected target will be replaced by the new mount. If not supported, any prior mount will be over-mounted, but remain pinned and inaccessible.</p>
<p>Added in version 248.</p>
</p>
<p><b>mount-image</b> <i>UNIT</i> <i>IMAGE</i> [<i>PATH</i> [<i>PARTITION_NAME</i>:<i>MOUNT_OPTIONS</i>]]</p>
<p>Mounts an image from the host into the specified unit's mount namespace. The first path argument is the source image on the host, the second path argument is the destination directory in the unit's mount namespace (i.e. inside <b>RootImage=</b>/<b>RootDirectory=</b>). The following argument, if any, is interpreted as a colon-separated tuple of partition name and comma-separated list of mount options for that partition. The format is the same as the service <b>MountImages=</b> setting. When combined with the <b>--read-only</b> switch, a ready-only mount is created. When combined with the <b>--mkdir</b> switch, the destination path is first created before the mount is applied.
<p>Note that this option is currently only supported for units that run within a mount namespace (i.e. with <b>RootImage=</b>, <b>PrivateMounts=</b>, etc.). Note that the namespace mentioned here where the image mount will be added to, is the one where the main service process runs. Note that the namespace mentioned here, where the bind mount will be added to, is the one where the main service process runs. Other processes (those exececuted by <b>ExecReload=</b>, <b>ExecStartPre=</b>, etc.) run in distinct namespaces.</p>
<p>If supported by the kernel, any prior mount on the selected target will be replaced by the new mount. If not supported, any prior mount will be over-mounted, but remain pinned and inaccessible.</p>
<p>Example:</p>

<p>
<pre>systemctl mount-image foo.service /tmp/img.raw /var/lib/image root:ro,nosuid</pre>
</p>

<p>
<pre>systemctl mount-image --mkdir bar.service /tmp/img.raw /var/lib/baz/img</pre>
</p>
<p>Added in version 248.</p>
</p>
<p><b>service-log-level</b> <i>SERVICE</i> [<i>LEVEL</i>]</p>
<p>If the <i>LEVEL</i> argument is not given, print the current log level as reported by service <i>SERVICE</i>.
<p>If the optional argument <i>LEVEL</i> is provided, then change the current log level of the service to <i>LEVEL</i>. The log level should be a typical syslog log level, i.e. a value in the range 0...7 or one of the strings <b>emerg</b>, <b>alert</b>, <b>crit</b>, <b>err</b>, <b>warning</b>, <b>notice</b>, <b>info</b>, <b>debug</b>; see <b><a href="/docs/linux/man/3-syslog/">syslog</a></b>(3) for details.</p>
<p>The service must have the appropriate <i>BusName=</i><i></i><i>destination</i> property and also implement the generic <b>org.freedesktop.LogControl1</b>(5) interface. (systemctl will use the generic D-Bus protocol to access the org.freedesktop.LogControl1.LogLevel interface for the D-Bus name <i>destination</i>.)</p>
<p>Added in version 247.</p>
</p>
<p><b>service-log-target</b> <i>SERVICE</i> [<i>TARGET</i>]</p>
<p>If the <i>TARGET</i> argument is not given, print the current log target as reported by service <i>SERVICE</i>.
<p>If the optional argument <i>TARGET</i> is provided, then change the current log target of the service to <i>TARGET</i>. The log target should be one of the strings <b>console</b> (for log output to the service's standard error stream), <b>kmsg</b> (for log output to the kernel log buffer), <b>journal</b> (for log output to <b>systemd-journald.service</b>(8) using the native journal protocol), <b>syslog</b> (for log output to the classic syslog socket /dev/log), <b>null</b> (for no log output whatsoever) or <b>auto</b> (for an automatically determined choice, typically equivalent to <b>console</b> if the service is invoked interactively, and <b>journal</b> or <b>syslog</b> otherwise).</p>
<p>For most services, only a small subset of log targets make sense. In particular, most &quot;normal&quot; services should only implement <b>console</b>, <b>journal</b>, and <b>null</b>. Anything else is only appropriate for low-level services that are active in very early boot before proper logging is established.</p>
<p>The service must have the appropriate <i>BusName=</i><i></i><i>destination</i> property and also implement the generic <b>org.freedesktop.LogControl1</b>(5) interface. (systemctl will use the generic D-Bus protocol to access the org.freedesktop.LogControl1.LogLevel interface for the D-Bus name <i>destination</i>.)</p>
<p>Added in version 247.</p>
</p>
<p><b>reset-failed [</b><b></b><i>PATTERN</i><b>...]</b></p>
<p>Reset the &quot;failed&quot; state of the specified units, or if no unit name is passed, reset the state of all units. When a unit fails in some way (i.e. process exiting with non-zero error code, terminating abnormally or timing out), it will automatically enter the &quot;failed&quot; state and its exit code and status is recorded for introspection by the administrator until the service is stopped/re-started or reset with this command.
<p>In addition to resetting the &quot;failed&quot; state of a unit it also resets various other per-unit properties: the start rate limit counter of all unit types is reset to zero, as is the restart counter of service units. Thus, if a unit's start limit (as configured with <i>StartLimitIntervalSec=</i>/<i>StartLimitBurst=</i>) is hit and the unit refuses to be started again, use this command to make it startable again.</p>
</p>
<p><b>whoami [</b><b></b><i>PID</i><b>...]</b></p>
<p>Returns the units the processes referenced by the given PIDs belong to (one per line). If no PID is specified returns the unit the <b>systemctl</b> command is invoked in.
<p>Added in version 254.</p>
</p> <h3>Unit File Commands</h3>
<p><b>list-unit-files</b> [<i>PATTERN...</i>]</p>
<p>List unit files installed on the system, in combination with their enablement state (as reported by <b>is-enabled</b>). If one or more <i>PATTERN</i>s are specified, only unit files whose name matches one of them are shown (patterns matching unit file system paths are not supported).
<p>Unlike <b>list-units</b> this command will list template units in addition to explicitly instantiated units.</p>
<p>Added in version 233.</p>
</p>
<p><b>enable </b><b></b><i>UNIT</i><b>...</b>, <b>enable </b><b></b><i>PATH</i><b>...</b></p>
<p>Enable one or more units or unit instances. This will create a set of symlinks, as encoded in the [Install] sections of the indicated unit files. After the symlinks have been created, the system manager configuration is reloaded (in a way equivalent to <b>daemon-reload</b>), in order to ensure the changes are taken into account immediately. Note that this does <i>not</i> have the effect of also starting any of the units being enabled. If this is desired, combine this command with the <b>--now</b> switch, or invoke <b>start</b> with appropriate arguments later. Note that in case of unit instance enablement (i.e. enablement of units of the form foo@bar.service), symlinks named the same as instances are created in the unit configuration directory, however they point to the single template unit file they are instantiated from.
<p>This command expects either valid unit names (in which case various unit file directories are automatically searched for unit files with appropriate names), or absolute paths to unit files (in which case these files are read directly). If a specified unit file is located outside of the usual unit file directories, an additional symlink is created, linking it into the unit configuration path, thus ensuring it is found when requested by commands such as <b>start</b>. The file system where the linked unit files are located must be accessible when systemd is started (e.g. anything underneath /home/ or /var/ is not allowed, unless those directories are located on the root file system).</p>
<p>This command will print the file system operations executed. This output may be suppressed by passing <b>--quiet</b>.</p>
<p>Note that this operation creates only the symlinks suggested in the [Install] section of the unit files. While this command is the recommended way to manipulate the unit configuration directory, the administrator is free to make additional changes manually by placing or removing symlinks below this directory. This is particularly useful to create configurations that deviate from the suggested default installation. In this case, the administrator must make sure to invoke <b>daemon-reload</b> manually as necessary, in order to ensure the changes are taken into account.</p>
<p>When using this operation on units without install information, a warning about it is shown. <b>--no-warn</b> can be used to suppress the warning.</p>
<p>Enabling units should not be confused with starting (activating) units, as done by the <b>start</b> command. Enabling and starting units is orthogonal: units may be enabled without being started and started without being enabled. Enabling simply hooks the unit into various suggested places (for example, so that the unit is automatically started on boot or when a particular kind of hardware is plugged in). Starting actually spawns the daemon process (in case of service units), or binds the socket (in case of socket units), and so on.</p>
<p>Depending on whether <b>--system</b>, <b>--user</b>, <b>--runtime</b>, or <b>--global</b> is specified, this enables the unit for the system, for the calling user only, for only this boot of the system, or for all future logins of all users. Note that in the last case, no systemd daemon configuration is reloaded.</p>
<p>Using <b>enable</b> on masked units is not supported and results in an error.</p>
</p>
<p><b>disable </b><b></b><i>UNIT</i><b>...</b></p>
<p>Disables one or more units. This removes all symlinks to the unit files backing the specified units from the unit configuration directory, and hence undoes any changes made by <b>enable</b> or <b>link</b>. Note that this removes <i>all</i> symlinks to matching unit files, including manually created symlinks, and not just those actually created by <b>enable</b> or <b>link</b>. Note that while <b>disable</b> undoes the effect of <b>enable</b>, the two commands are otherwise not symmetric, as <b>disable</b> may remove more symlinks than a prior <b>enable</b> invocation of the same unit created.
<p>This command expects valid unit names only, it does not accept paths to unit files.</p>
<p>In addition to the units specified as arguments, all units are disabled that are listed in the <i>Also=</i> setting contained in the [Install] section of any of the unit files being operated on.</p>
<p>This command implicitly reloads the system manager configuration after completing the operation. Note that this command does not implicitly stop the units that are being disabled. If this is desired, either combine this command with the <b>--now</b> switch, or invoke the <b>stop</b> command with appropriate arguments later.</p>
<p>This command will print information about the file system operations (symlink removals) executed. This output may be suppressed by passing <b>--quiet</b>.</p>
<p>If a unit gets disabled but its triggering units are still active, a warning containing the names of the triggering units is shown. <b>--no-warn</b> can be used to suppress the warning.</p>
<p>When this command is used with <b>--user</b>, the units being operated on might still be enabled in global scope, and thus get started automatically even after a successful disablement in user scope. In this case, a warning about it is shown, which can be suppressed using <b>--no-warn</b>.</p>
<p>This command honors <b>--system</b>, <b>--user</b>, <b>--runtime</b>, <b>--global</b> and <b>--no-warn</b> in a similar way as <b>enable</b>.</p>
<p>Added in version 238.</p>
</p>
<p><b>reenable </b><b></b><i>UNIT</i><b>...</b></p>
<p>Reenable one or more units, as specified on the command line. This is a combination of <b>disable</b> and <b>enable</b> and is useful to reset the symlinks a unit file is enabled with to the defaults configured in its [Install] section. This command expects a unit name only, it does not accept paths to unit files.
<p>This command implicitly reloads the system manager configuration after completing the operation. Note that this command does not implicitly restart the units that are being disabled. If this is desired, either combine this command with the <b>--now</b> switch, or invoke the <b>try-restart</b> command with appropriate arguments later.</p>
<p>Added in version 238.</p>
</p>
<p><b>preset </b><b></b><i>UNIT</i><b>...</b></p>
<p>Reset the enable/disable status of one or more unit files, as specified on the command line, to the defaults configured in the preset policy files. This has the same effect as <b>disable</b> or <b>enable</b>, depending how the unit is listed in the preset files.
<p>Use <b>--preset-mode=</b> to control whether units shall be enabled and disabled, or only enabled, or only disabled.</p>
<p>If the unit carries no install information, it will be silently ignored by this command. <i>UNIT</i> must be the real unit name, any alias names are ignored silently.</p>
<p>For more information on the preset policy format, see <b>systemd.preset</b>(5).</p>
<p>Added in version 238.</p>
</p>
<p><b>preset-all</b></p>
<p>Resets all installed unit files to the defaults configured in the preset policy file (see above).
<p>Use <b>--preset-mode=</b> to control whether units shall be enabled and disabled, or only enabled, or only disabled.</p>
<p>Added in version 215.</p>
</p>
<p><b>is-enabled </b><b></b><i>UNIT</i><b>...</b></p>
<p>Checks whether any of the specified unit files are enabled (as with <b>enable</b>). Returns an exit code of 0 if at least one is enabled, non-zero otherwise. Prints the current enable status (see table). To suppress this output, use <b>--quiet</b>. To show installation targets, use <b>--full</b>.
<p><b>Table&#160;3.&#160; is-enabled output</b></p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Name</b></td> <td><b>Description</b></td> <td><b>Exit Code</b></td> </tr> <tr> <td>&quot;enabled&quot;</td> <td rowspan="2">Enabled via .wants/, .requires/ or <i>Alias=</i> symlinks (permanently in /etc/systemd/system/, or transiently in /run/systemd/system/).</td> <td>0</td> </tr> <tr> <td>&quot;enabled-runtime&quot;</td> </tr> <tr> <td>&quot;linked&quot;</td> <td rowspan="2">Made available through one or more symlinks to the unit file (permanently in /etc/systemd/system/ or transiently in /run/systemd/system/), even though the unit file might reside outside of the unit file search path.</td> <td>&gt; 0</td> </tr> <tr> <td>&quot;linked-runtime&quot;</td> </tr> <tr> <td>&quot;alias&quot;</td> <td>The name is an alias (symlink to another unit file).</td> <td>0</td> </tr> <tr> <td>&quot;masked&quot;</td> <td rowspan="2">Completely disabled, so that any start operation on it fails (permanently in /etc/systemd/system/ or transiently in /run/systemd/systemd/).</td> <td>&gt; 0</td> </tr> <tr> <td>&quot;masked-runtime&quot;</td> </tr> <tr> <td>&quot;static&quot;</td> <td>The unit file is not enabled, and has no provisions for enabling in the [Install] unit file section.</td> <td>0</td> </tr> <tr> <td>&quot;indirect&quot;</td> <td>The unit file itself is not enabled, but it has a non-empty <i>Also=</i> setting in the [Install] unit file section, listing other unit files that might be enabled, or it has an alias under a different name through a symlink that is not specified in <i>Also=</i>. For template unit files, an instance different than the one specified in <i>DefaultInstance=</i> is enabled.</td> <td>0</td> </tr> <tr> <td>&quot;disabled&quot;</td> <td>The unit file is not enabled, but contains an [Install] section with installation instructions.</td> <td>&gt; 0</td> </tr> <tr> <td>&quot;generated&quot;</td> <td>The unit file was generated dynamically via a generator tool. See <b>systemd.generator</b>(7). Generated unit files may not be enabled, they are enabled implicitly by their generator.</td> <td>0</td> </tr> <tr> <td>&quot;transient&quot;</td> <td>The unit file has been created dynamically with the runtime API. Transient units may not be enabled.</td> <td>0</td> </tr> <tr> <td>&quot;bad&quot;</td> <td>The unit file is invalid or another error occurred. Note that <b>is-enabled</b> will not actually return this state, but print an error message instead. However, the unit file listing printed by <b>list-unit-files</b> might show it.</td> <td>&gt; 0</td> </tr> <tr> <td>&quot;not-found&quot;</td> <td>The unit file does not exist.</td> <td>4</td> </tr>
</table>
<p>Added in version 238. <br/>
</p>
</p>
<p><b>mask </b><b></b><i>UNIT</i><b>...</b></p>
<p>Mask one or more units, as specified on the command line. This will link these unit files to /dev/null, making it impossible to start them. This is a stronger version of <b>disable</b>, since it prohibits all kinds of activation of the unit, including enablement and manual activation. Use this option with care. This honors the <b>--runtime</b> option to only mask temporarily until the next reboot of the system. The <b>--now</b> option may be used to ensure that the units are also stopped. This command expects valid unit names only, it does not accept unit file paths.
<p>Note that this will create a symlink under the unit's name in /etc/systemd/system/ (in case <b>--runtime</b> is not specified) or /run/systemd/system/ (in case <b>--runtime</b> is specified). If a matching unit file already exists under these directories this operation will hence fail. This means that the operation is primarily useful to mask units shipped by the vendor (as those are shipped in /usr/lib/systemd/system/ and not the aforementioned two directories), but typically does not work for units created locally (as those are typically placed precisely in the two aforementioned directories). Similar restrictions apply for <b>--user</b> mode, in which case the directories are below the user's home directory however.</p>
<p>If a unit gets masked but its triggering units are still active, a warning containing the names of the triggering units is shown. <b>--no-warn</b> can be used to suppress the warning.</p>
<p>Added in version 238.</p>
</p>
<p><b>unmask </b><b></b><i>UNIT</i><b>...</b></p>
<p>Unmask one or more unit files, as specified on the command line. This will undo the effect of <b>mask</b>. This command expects valid unit names only, it does not accept unit file paths.
<p>Added in version 238.</p>
</p>
<p><b>link </b><b></b><i>PATH</i><b>...</b></p>
<p>Link a unit file that is not in the unit file search path into the unit file search path. This command expects an absolute path to a unit file. The effect of this may be undone with <b>disable</b>. The effect of this command is that a unit file is made available for commands such as <b>start</b>, even though it is not installed directly in the unit search path. The file system where the linked unit files are located must be accessible when systemd is started (e.g. anything underneath /home/ or /var/ is not allowed, unless those directories are located on the root file system).
<p>Added in version 233.</p>
</p>
<p><b>revert </b><b></b><i>UNIT</i><b>...</b></p>
<p>Revert one or more unit files to their vendor versions. This command removes drop-in configuration files that modify the specified units, as well as any user-configured unit file that overrides a matching vendor supplied unit file. Specifically, for a unit &quot;foo.service&quot; the matching directories &quot;foo.service.d/&quot; with all their contained files are removed, both below the persistent and runtime configuration directories (i.e. below /etc/systemd/system and /run/systemd/system); if the unit file has a vendor-supplied version (i.e. a unit file located below /usr/) any matching persistent or runtime unit file that overrides it is removed, too. Note that if a unit file has no vendor-supplied version (i.e. is only defined below /etc/systemd/system or /run/systemd/system, but not in a unit file stored below /usr/), then it is not removed. Also, if a unit is masked, it is unmasked.
<p>Effectively, this command may be used to undo all changes made with <b>systemctl edit</b>, <b>systemctl set-property</b> and <b>systemctl mask</b> and puts the original unit file with its settings back in effect.</p>
<p>Added in version 230.</p>
</p>
<p><b>add-wants </b><b></b><i>TARGET</i><b> </b><b></b><i>UNIT</i><b>...</b>, <b>add-requires </b><b></b><i>TARGET</i><b> </b><b></b><i>UNIT</i><b>...</b></p>
<p>Adds &quot;Wants=&quot; or &quot;Requires=&quot; dependencies, respectively, to the specified <i>TARGET</i> for one or more units.
<p>This command honors <b>--system</b>, <b>--user</b>, <b>--runtime</b> and <b>--global</b> in a way similar to <b>enable</b>.</p>
<p>Added in version 217.</p>
</p>
<p><b>edit </b><b></b><i>UNIT</i><b>...</b></p>
<p>Edit or replace a drop-in snippet or the main unit file, to extend or override the definition of the specified unit.
<p>Depending on whether <b>--system</b> (the default), <b>--user</b>, or <b>--global</b> is specified, this command will operate on the system unit files, unit files for the calling user, or the unit files shared between all users.</p>
<p>The editor (see the &quot;Environment&quot; section below) is invoked on temporary files which will be written to the real location if the editor exits successfully. After the editing is finished, configuration is reloaded, equivalent to <b>systemctl daemon-reload --system</b> or <b>systemctl daemon-reload --user</b>. For <b>edit --global</b>, the reload is not performed and the edits will take effect only for subsequent logins (or after a reload is requested in a different way).</p>
<p>If <b>--full</b> is specified, a replacement for the main unit file will be created or edited. Otherwise, a drop-in file will be created or edited.</p>
<p>If <b>--drop-in=</b> is specified, the given drop-in file name will be used instead of the default override.conf.</p>
<p>The unit must exist, i.e. its main unit file must be present. If <b>--force</b> is specified, this requirement is ignored and a new unit may be created (with <b>--full</b>), or a drop-in for a nonexistent unit may be created.</p>
<p>If <b>--runtime</b> is specified, the changes will be made temporarily in /run/ and they will be lost on the next reboot.</p>
<p>If <b>--stdin</b> is specified, the new contents will be read from standard input. In this mode, the old contents of the file are discarded.</p>
<p>If the temporary file is empty upon exit, the modification of the related unit is canceled.</p>
<p>Note that this command cannot be used to remotely edit units and that you cannot temporarily edit units which are in /etc/, since they take precedence over /run/.</p>
<p>Added in version 218.</p>
</p>
<p><b>get-default</b></p>
<p>Return the default target to boot into. This returns the target unit name default.target is aliased (symlinked) to.
<p>Added in version 205.</p>
</p>
<p><b>set-default </b><b></b><i>TARGET</i></p>
<p>Set the default target to boot into. This sets (symlinks) the default.target alias to the given target unit.
<p>Added in version 205.</p>
</p> <h3>Machine Commands</h3>
<p><b>list-machines</b> [<i>PATTERN</i>...]</p>
<p>List the host and all running local containers with their state. If one or more <i>PATTERN</i>s are specified, only containers matching one of them are shown.
<p>Added in version 212.</p>
</p> <h3>Job Commands</h3>
<p><b>list-jobs </b><b>[</b><i>PATTERN...</i>]</p>
<p>List jobs that are in progress. If one or more <i>PATTERN</i>s are specified, only jobs for units matching one of them are shown.
<p>When combined with <b>--after</b> or <b>--before</b> the list is augmented with information on which other job each job is waiting for, and which other jobs are waiting for it, see above.</p>
<p>Added in version 233.</p>
</p>
<p><b>cancel </b><b>[</b><i>JOB</i>...]</p>
<p>Cancel one or more jobs specified on the command line by their numeric job IDs. If no job ID is specified, cancel all pending jobs.
<p>Added in version 233.</p>
</p> <h3>Environment Commands</h3>
<p><b>systemd</b> supports an environment block that is passed to processes the manager spawns. The names of the variables can contain ASCII letters, digits, and the underscore character. Variable names cannot be empty or start with a digit. In variable values, most characters are allowed, but the whole sequence must be valid UTF-8. (Note that control characters like newline (<b>NL</b>), tab (<b>TAB</b>), or the escape character (<b>ESC</b>), <i>are</i> valid ASCII and thus valid UTF-8). The total length of the environment block is limited to <b>_SC_ARG_MAX</b> value defined by <b><a href="/docs/linux/man/3-sysconf/">sysconf</a></b>(3).</p>
<p><b>show-environment</b></p>
<p>Dump the systemd manager environment block. This is the environment block that is passed to all processes the manager spawns. The environment block will be dumped in straightforward form suitable for sourcing into most shells. If no special characters or whitespace is present in the variable values, no escaping is performed, and the assignments have the form &quot;VARIABLE=value&quot;. If whitespace or characters which have special meaning to the shell are present, dollar-single-quote escaping is used, and assignments have the form &quot;VARIABLE=$'value'&quot;. This syntax is known to be supported by <b><a href="/docs/linux/man/1-bash/">bash</a></b>(1), <b><a href="/docs/linux/man/1-zsh/">zsh</a></b>(1), <b>ksh</b>(1), and <b><a href="/docs/linux/man/1-busybox/">busybox</a></b>(1)'s <b>ash</b>(1), but not <b><a href="/docs/linux/man/1-dash/">dash</a></b>(1) or <b><a href="/docs/linux/man/1-fish/">fish</a></b>(1).
<p>Note that this shows the <i>effective</i> block, i.e. the combination of environment variables configured via configuration files, environment generators and via IPC (i.e. via the <b>set-environment</b> described below). At the moment a unit process is forked off, this combined environment block will be further combined with per-unit environment variables, which are not visible in this command.</p>
</p>
<p><b>set-environment </b><b></b><i>VARIABLE=VALUE</i><b>...</b></p>
<p>Set one or more service manager environment variables, as specified on the command line. This command will fail if variable names and values do not conform to the rules listed above.
<p>Note that this operates on an environment block separate from the environment block configured from service manager configuration and environment generators. Whenever a process is invoked the two blocks are combined (also incorporating any per-service environment variables), and passed to it. The <b>show-environment</b> verb will show the combination of the blocks, see above.</p>
<p>Added in version 233.</p>
</p>
<p><b>unset-environment </b><b></b><i>VARIABLE</i><b>...</b></p>
<p>Unset one or more systemd manager environment variables. If only a variable name is specified, it will be removed regardless of its value. If a variable and a value are specified, the variable is only removed if it has the specified value.
<p>Note that this operates on an environment block separate from the environment block configured from service manager configuration and environment generators. Whenever a process is invoked the two blocks are combined (also incorporating any per-service environment variables), and passed to it. The <b>show-environment</b> verb will show the combination of the blocks, see above. Note that this means this command cannot be used to unset environment variables defined in the service manager configuration files or via generators.</p>
<p>Added in version 233.</p>
</p>
<p><b>import-environment</b> <i>VARIABLE...</i></p>
<p>Import all, one or more environment variables set on the client into the systemd manager environment block. If a list of environment variable names is passed, client-side values are then imported into the manager's environment block. If any names are not valid environment variable names or have invalid values according to the rules described above, an error is raised. If no arguments are passed, the entire environment block inherited by the <b>systemctl</b> process is imported. In this mode, any inherited invalid environment variables are quietly ignored.
<p>Importing of the full inherited environment block (calling this command without any arguments) is deprecated. A shell will set dozens of variables which only make sense locally and are only meant for processes which are descendants of the shell. Such variables in the global environment block are confusing to other processes.</p>
<p>Added in version 209.</p>
</p> <h3>Manager State Commands</h3>
<p><b>daemon-reload</b></p>
<p>Reload the systemd manager configuration. This will rerun all generators (see <b>systemd.generator</b>(7)), reload all unit files, and recreate the entire dependency tree. While the daemon is being reloaded, all sockets systemd listens on behalf of user configuration will stay accessible.
<p>This command should not be confused with the <b>reload</b> command.</p>
</p>
<p><b>daemon-reexec</b></p>
<p>Reexecute the systemd manager. This will serialize the manager state, reexecute the process and deserialize the state again. This command is of little use except for debugging and package upgrades. Sometimes, it might be helpful as a heavy-weight <b>daemon-reload</b>. While the daemon is being reexecuted, all sockets systemd listening on behalf of user configuration will stay accessible.</p>
<p><b>log-level</b> [<i>LEVEL</i>]</p>
<p>If no argument is given, print the current log level of the manager. If an optional argument <i>LEVEL</i> is provided, then the command changes the current log level of the manager to <i>LEVEL</i> (accepts the same values as <b>--log-level=</b> described in <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1)).
<p>Added in version 244.</p>
</p>
<p><b>log-target</b> [<i>TARGET</i>]</p>
<p>If no argument is given, print the current log target of the manager. If an optional argument <i>TARGET</i> is provided, then the command changes the current log target of the manager to <i>TARGET</i> (accepts the same values as <b>--log-target=</b>, described in <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1)).
<p>Added in version 244.</p>
</p>
<p><b>service-watchdogs</b> [yes|no]</p>
<p>If no argument is given, print the current state of service runtime watchdogs of the manager. If an optional boolean argument is provided, then globally enables or disables the service runtime watchdogs (<b>WatchdogSec=</b>) and emergency actions (e.g. <b>OnFailure=</b> or <b>StartLimitAction=</b>); see <b>systemd.service</b>(5). The hardware watchdog is not affected by this setting.
<p>Added in version 244.</p>
</p> <h3>System Commands</h3>
<p><b>is-system-running</b></p>
<p>Checks whether the system is operational. This returns success (exit code 0) when the system is fully up and running, specifically not in startup, shutdown or maintenance mode, and with no failed services. Failure is returned otherwise (exit code non-zero). In addition, the current state is printed in a short string to standard output, see the table below. Use <b>--quiet</b> to suppress this output.
<p>Use <b>--wait</b> to wait until the boot process is completed before printing the current state and returning the appropriate error status. If <b>--wait</b> is in use, states <i>initializing</i> or <i>starting</i> will not be reported, instead the command will block until a later state (such as <i>running</i> or <i>degraded</i>) is reached.</p>
<p><b>Table&#160;4.&#160;is-system-running output</b></p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Name</b></td> <td><b>Description</b></td> <td><b>Exit Code</b></td> </tr> <tr> <td><i>initializing</i></td> <td>Early bootup, before basic.target is reached or the <i>maintenance</i> state entered.</td> <td>&gt; 0</td> </tr> <tr> <td><i>starting</i></td> <td>Late bootup, before the job queue becomes idle for the first time, or one of the rescue targets are reached.</td> <td>&gt; 0</td> </tr> <tr> <td><i>running</i></td> <td>The system is fully operational.</td> <td>0</td> </tr> <tr> <td><i>degraded</i></td> <td>The system is operational but one or more units failed.</td> <td>&gt; 0</td> </tr> <tr> <td><i>maintenance</i></td> <td>The rescue or emergency target is active.</td> <td>&gt; 0</td> </tr> <tr> <td><i>stopping</i></td> <td>The manager is shutting down.</td> <td>&gt; 0</td> </tr> <tr> <td><i>offline</i></td> <td>The manager is not running. Specifically, this is the operational state if an incompatible program is running as system manager (PID 1).</td> <td>&gt; 0</td> </tr> <tr> <td><i>unknown</i></td> <td>The operational state could not be determined, due to lack of resources or another error cause.</td> <td>&gt; 0</td> </tr>
</table>
<p>Added in version 215. <br/>
</p>
</p>
<p><b>default</b></p>
<p>Enter default mode. This is equivalent to <b>systemctl isolate default.target</b>. This operation is blocking by default, use <b>--no-block</b> to request asynchronous behavior.</p>
<p><b>rescue</b></p>
<p>Enter rescue mode. This is equivalent to <b>systemctl isolate rescue.target</b>. This operation is blocking by default, use <b>--no-block</b> to request asynchronous behavior.</p>
<p><b>emergency</b></p>
<p>Enter emergency mode. This is equivalent to <b>systemctl isolate emergency.target</b>. This operation is blocking by default, use <b>--no-block</b> to request asynchronous behavior.</p>
<p><b>halt</b></p>
<p>Shut down and halt the system. This is mostly equivalent to <b>systemctl start halt.target --job-mode=replace-irreversibly --no-block</b>, but also prints a wall message to all users. This command is asynchronous; it will return after the halt operation is enqueued, without waiting for it to complete. Note that this operation will simply halt the OS kernel after shutting down, leaving the hardware powered on. Use <b>systemctl poweroff</b> for powering off the system (see below).
<p>If combined with <b>--force</b>, shutdown of all running services is skipped, however all processes are killed and all file systems are unmounted or mounted read-only, immediately followed by the system halt. If <b>--force</b> is specified twice, the operation is immediately executed without terminating any processes or unmounting any file systems. This may result in data loss. Note that when <b>--force</b> is specified twice the halt operation is executed by <b>systemctl</b> itself, and the system manager is not contacted. This means the command should succeed even when the system manager has crashed.</p>
<p>If combined with <b>--when=</b>, shutdown will be scheduled after the given timestamp. And <b>--when=cancel</b> will cancel the shutdown.</p>
</p>
<p><b>poweroff</b></p>
<p>Shut down and power-off the system. This is mostly equivalent to <b>systemctl start poweroff.target --job-mode=replace-irreversibly --no-block</b>, but also prints a wall message to all users. This command is asynchronous; it will return after the power-off operation is enqueued, without waiting for it to complete.
<p>This command honors <b>--force</b> and <b>--when=</b> in a similar way as <b>halt</b>.</p>
</p>
<p><b>reboot</b></p>
<p>Shut down and reboot the system.
<p>This command is mostly equivalent to <b>systemctl start reboot.target --job-mode=replace-irreversibly --no-block</b>, but also prints a wall message to all users. This command is asynchronous; it will return after the reboot operation is enqueued, without waiting for it to complete.</p>
<p>If the switch <b>--reboot-argument=</b> is given, it will be passed as the optional argument to the <b><a href="/docs/linux/man/2-reboot/">reboot</a></b>(2) system call.</p>
<p>Options <b>--boot-loader-entry=</b>, <b>--boot-loader-menu=</b>, and <b>--firmware-setup</b> can be used to select what to do <i>after</i> the reboot. See the descriptions of those options for details.</p>
<p>This command honors <b>--force</b> and <b>--when=</b> in a similar way as <b>halt</b>.</p>
<p>If a new kernel has been loaded via <b>kexec --load</b>, a <b>kexec</b> will be performed instead of a reboot, unless &quot;SYSTEMCTL_SKIP_AUTO_KEXEC=1&quot; has been set. If a new root file system has been set up on &quot;/run/nextroot/&quot;, a <b>soft-reboot</b> will be performed instead of a reboot, unless &quot;SYSTEMCTL_SKIP_AUTO_SOFT_REBOOT=1&quot; has been set.</p>
<p>Added in version 246.</p>
</p>
<p><b>kexec</b></p>
<p>Shut down and reboot the system via <b>kexec</b>. This command will load a kexec kernel if one was not loaded yet or fail. A kernel may be loaded earlier by a separate step, this is particularly useful if a custom initrd or additional kernel command line options are desired. The <b>--force</b> can be used to continue without a kexec kernel, i.e. to perform a normal reboot. The final reboot step is equivalent to <b>systemctl start kexec.target --job-mode=replace-irreversibly --no-block</b>.
<p>To load a kernel, an enumeration is performed following the <b>UAPI.1 Boot Loader Specification</b>[1], and the default boot entry is loaded. For this step to succeed, the system must be using UEFI and the boot loader entries must be configured appropriately. <b>bootctl list</b> may be used to list boot entries, see <b><a href="/docs/linux/man/1-bootctl/">bootctl</a></b>(1).</p>
<p>This command is asynchronous; it will return after the reboot operation is enqueued, without waiting for it to complete.</p>
<p>This command honors <b>--force</b> and <b>--when=</b> similarly to <b>halt</b>.</p>
<p>If a new kernel has been loaded via <b>kexec --load</b>, a <b>kexec</b> will be performed when <b>reboot</b> is invoked, unless &quot;SYSTEMCTL_SKIP_AUTO_KEXEC=1&quot; has been set.</p>
</p>
<p><b>soft-reboot</b></p>
<p>Shut down and reboot userspace. This is equivalent to <b>systemctl start soft-reboot.target --job-mode=replace-irreversibly --no-block</b>. This command is asynchronous; it will return after the reboot operation is enqueued, without waiting for it to complete.
<p>This command honors <b>--force</b> and <b>--when=</b> in a similar way as <b>halt</b>.</p>
<p>This operation only reboots userspace, leaving the kernel running. See <b>systemd-soft-reboot.service</b>(8) for details.</p>
<p>If a new root file system has been set up on &quot;/run/nextroot/&quot;, a <b>soft-reboot</b> will be performed when <b>reboot</b> is invoked, unless &quot;SYSTEMCTL_SKIP_AUTO_SOFT_REBOOT=1&quot; has been set.</p>
<p>Added in version 254.</p>
</p>
<p><b>exit</b> [<i>EXIT_CODE</i>]</p>
<p>Ask the service manager to quit. This is only supported for user service managers (i.e. in conjunction with the <b>--user</b> option) or in containers and is equivalent to <b>poweroff</b> otherwise. This command is asynchronous; it will return after the exit operation is enqueued, without waiting for it to complete.
<p>The service manager will exit with the specified exit code, if <i>EXIT_CODE</i> is passed.</p>
<p>Added in version 227.</p>
</p>
<p><b>switch-root</b> [<i>ROOT</i> [<i>INIT</i>]]</p>
<p>Switches to a different root directory and executes a new system manager process below it. This is intended for use in the initrd, and will transition from the initrd's system manager process (a.k.a. &quot;init&quot; process, PID 1) to the main system manager process which is loaded from the actual host root files system. This call takes two arguments: the directory that is to become the new root directory, and the path to the new system manager binary below it to execute as PID 1. If both are omitted or the former is an empty string it defaults to /sysroot/. If the latter is omitted or is an empty string, a systemd binary will automatically be searched for and used as service manager. If the system manager path is omitted, equal to the empty string or identical to the path to the systemd binary, the state of the initrd's system manager process is passed to the main system manager, which allows later introspection of the state of the services involved in the initrd boot phase.
<p>Added in version 209.</p>
</p>
<p><b>sleep</b></p>
<p>Put the system to sleep, through <b>suspend</b>, <b>hibernate</b>, <b>hybrid-sleep</b>, or <b>suspend-then-hibernate</b>. The sleep operation to use is automatically selected by <b>systemd-logind.service</b>(8). By default, <b>suspend-then-hibernate</b> is used, and falls back to <b>suspend</b> and then <b>hibernate</b> if not supported. Refer to <i>SleepOperation=</i> setting in <b>logind.conf</b>(5) for more details. This command is asynchronous, and will return after the sleep operation is successfully enqueued. It will not wait for the sleep/resume cycle to complete.
<p>Added in version 256.</p>
</p>
<p><b>suspend</b></p>
<p>Suspend the system. This will trigger activation of the special target unit suspend.target. This command is asynchronous, and will return after the suspend operation is successfully enqueued. It will not wait for the suspend/resume cycle to complete.
<p>If <b>--force</b> is specified, and <b>systemd-logind</b> returned error for the operation, the error will be ignored and the operation will be tried again directly through starting the target unit.</p>
</p>
<p><b>hibernate</b></p>
<p>Hibernate the system. This will trigger activation of the special target unit hibernate.target. This command is asynchronous, and will return after the hibernation operation is successfully enqueued. It will not wait for the hibernate/thaw cycle to complete.
<p>This command honors <b>--force</b> in the same way as <b>suspend</b>.</p>
</p>
<p><b>hybrid-sleep</b></p>
<p>Hibernate and suspend the system. This will trigger activation of the special target unit hybrid-sleep.target. This command is asynchronous, and will return after the hybrid sleep operation is successfully enqueued. It will not wait for the sleep/wake-up cycle to complete.
<p>This command honors <b>--force</b> in the same way as <b>suspend</b>.</p>
<p>Added in version 196.</p>
</p>
<p><b>suspend-then-hibernate</b></p>
<p>Suspend the system and hibernate it when the battery is low, or when the delay specified in systemd-sleep.conf elapsed. This will trigger activation of the special target unit suspend-then-hibernate.target. This command is asynchronous, and will return after the hybrid sleep operation is successfully enqueued. It will not wait for the sleep/wake-up or hibernate/thaw cycle to complete.
<p>This command honors <b>--force</b> in the same way as <b>suspend</b>.</p>
<p>Added in version 240.</p>
</p> <h3>Parameter Syntax</h3>
<p>Unit commands listed above take either a single unit name (designated as <i>UNIT</i>), or multiple unit specifications (designated as <i>PATTERN</i>...). In the first case, the unit name with or without a suffix must be given. If the suffix is not specified (unit name is &quot;abbreviated&quot;), systemctl will append a suitable suffix, &quot;.service&quot; by default, and a type-specific suffix in case of commands which operate only on specific unit types. For example,</p>

<p>
<pre># systemctl start sshd</pre>
</p>
<p>and</p>

<p>
<pre># systemctl start sshd.service</pre>
</p>
<p>are equivalent, as are</p>

<p>
<pre># systemctl isolate default</pre>
</p>
<p>and</p>

<p>
<pre># systemctl isolate default.target</pre>
</p>
<p>Note that (absolute) paths to device nodes are automatically converted to device unit names, and other (absolute) paths to mount unit names.</p>

<p>
<pre># systemctl status /dev/sda
# systemctl status /home</pre>
</p>
<p>are equivalent to:</p>

<p>
<pre># systemctl status dev-sda.device
# systemctl status home.mount</pre>
</p>
<p>In the second case, shell-style globs will be matched against the primary names of all units currently in memory; literal unit names, with or without a suffix, will be treated as in the first case. This means that literal unit names always refer to exactly one unit, but globs may match zero units and this is not considered an error.</p>
<p>Glob patterns use <b><a href="/docs/linux/man/3-fnmatch/">fnmatch</a></b>(3), so normal shell-style globbing rules are used, and &quot;*&quot;, &quot;?&quot;, &quot;[]&quot; may be used. See <b><a href="/docs/linux/man/7-glob/">glob</a></b>(7) for more details. The patterns are matched against the primary names of units currently in memory, and patterns which do not match anything are silently skipped. For example:</p>

<p>
<pre># systemctl stop &quot;sshd@*.service&quot;</pre>
</p>
<p>will stop all sshd@.service instances. Note that alias names of units, and units that are not in memory are not considered for glob expansion.</p>
<p>For unit file commands, the specified <i>UNIT</i> should be the name of the unit file (possibly abbreviated, see above), or the absolute path to the unit file:</p>

<p>
<pre># systemctl enable foo.service</pre>
</p>
<p>or</p>

<p>
<pre># systemctl link /path/to/foo.service</pre>
</p>
 <h2>OPTIONS</h2>
<p>The following options are understood:</p>
<p><b>-t</b>, <b>--type=</b></p>
<p>The argument is a comma-separated list of unit types such as <b>service</b> and <b>socket</b>. When units are listed with <b>list-units</b>, <b>list-dependencies</b>, <b>show</b>, or <b>status</b>, only units of the specified types will be shown. By default, units of all types are shown. Use <b>--type=</b> to reset the filter.
<p>As a special case, if one of the arguments is <b>help</b>, a list of allowed values will be printed and the program will exit.</p>
</p>
<p><b>--state=</b></p>
<p>The argument is a comma-separated list of unit LOAD, SUB, or ACTIVE states. When listing units with <b>list-units</b>, <b>list-dependencies</b>, <b>show</b> or <b>status</b>, show only those in the specified states. Use <b>--state=failed</b> or <b>--failed</b> to show only failed units. Use <b>--state=</b> to reset the filter.
<p>As a special case, if one of the arguments is <b>help</b>, a list of allowed values will be printed and the program will exit.</p>
<p>Added in version 206.</p>
</p>
<p><b>-p</b>, <b>--property=</b></p>
<p>When showing unit/job/manager properties with the <b>show</b> command, limit display to properties specified in the argument. The argument should be a comma-separated list of property names, such as &quot;MainPID&quot;. Unless specified, all known properties are shown. If specified more than once, all properties with the specified names are shown. Shell completion is implemented for property names.
<p>For the manager itself, <b>systemctl&#160;show</b> will show all available properties, most of which are derived or closely match the options described in <b>systemd-system.conf</b>(5).</p>
<p>Properties for units vary by unit type, so showing any unit (even a non-existent one) is a way to list properties pertaining to this type. Similarly, showing any job will list properties pertaining to all jobs. Properties for units are documented in <b>systemd.unit</b>(5), and the pages for individual unit types <b>systemd.service</b>(5), <b>systemd.socket</b>(5), etc.</p>
</p>
<p><b>-P</b></p>
<p>Equivalent to <b>--value</b> <b>--property=</b>, i.e. shows the value of the property without the property name or &quot;=&quot;. Note that using <b>-P</b> once will also affect all properties listed with <b>-p</b>/<b>--property=</b>.
<p>Added in version 246.</p>
</p>
<p><b>-a</b>, <b>--all</b></p>
<p>When listing units with <b>list-units</b>, also show inactive units and units which are following other units. When showing unit/job/manager properties, show all properties regardless whether they are set or not.
<p>To list all units installed in the file system, use the <b>list-unit-files</b> command instead.</p>
<p>When listing units with <b>list-dependencies</b>, recursively show dependencies of all dependent units (by default only dependencies of target units are shown).</p>
<p>When used with <b>status</b>, show journal messages in full, even if they include unprintable characters or are very long. By default, fields with unprintable characters are abbreviated as &quot;blob data&quot;. (Note that the pager may escape unprintable characters again.)</p>
</p>
<p><b>-r</b>, <b>--recursive</b></p>
<p>When listing units, also show units of local containers. Units of local containers will be prefixed with the container name, separated by a single colon character (&quot;:&quot;).
<p>Added in version 212.</p>
</p>
<p><b>--reverse</b></p>
<p>Show reverse dependencies between units with <b>list-dependencies</b>, i.e. follow dependencies of type <i>WantedBy=</i>, <i>RequiredBy=</i>, <i>UpheldBy=</i>, <i>PartOf=</i>, <i>BoundBy=</i>, instead of <i>Wants=</i> and similar.
<p>Added in version 203.</p>
</p>
<p><b>--after</b></p>
<p>With <b>list-dependencies</b>, show the units that are ordered before the specified unit. In other words, recursively list units following the <i>After=</i> dependency.
<p>Note that any <i>After=</i> dependency is automatically mirrored to create a <i>Before=</i> dependency. Temporal dependencies may be specified explicitly, but are also created implicitly for units which are <i>WantedBy=</i> targets (see <b>systemd.target</b>(5)), and as a result of other directives (for example <i>RequiresMountsFor=</i>). Both explicitly and implicitly introduced dependencies are shown with <b>list-dependencies</b>.</p>
<p>When passed to the <b>list-jobs</b> command, for each printed job show which other jobs are waiting for it. May be combined with <b>--before</b> to show both the jobs waiting for each job as well as all jobs each job is waiting for.</p>
<p>Added in version 203.</p>
</p>
<p><b>--before</b></p>
<p>With <b>list-dependencies</b>, show the units that are ordered after the specified unit. In other words, recursively list units following the <i>Before=</i> dependency.
<p>When passed to the <b>list-jobs</b> command, for each printed job show which other jobs it is waiting for. May be combined with <b>--after</b> to show both the jobs waiting for each job as well as all jobs each job is waiting for.</p>
<p>Added in version 212.</p>
</p>
<p><b>--with-dependencies</b></p>
<p>When used with <b>status</b>, <b>cat</b>, <b>list-units</b>, and <b>list-unit-files</b>, those commands print all specified units and the dependencies of those units.
<p>Options <b>--reverse</b>, <b>--after</b>, <b>--before</b> may be used to change what types of dependencies are shown.</p>
<p>Added in version 245.</p>
</p>
<p><b>-l</b>, <b>--full</b></p>
<p>Do not ellipsize unit names, process tree entries, journal output, or truncate unit descriptions in the output of <b>status</b>, <b>list-units</b>, <b>list-jobs</b>, and <b>list-timers</b>.
<p>Also, show installation targets in the output of <b>is-enabled</b>.</p>
</p>
<p><b>--value</b></p>
<p>When printing properties with <b>show</b>, only print the value, and skip the property name and &quot;=&quot;. Also see option <b>-P</b> above.
<p>Added in version 230.</p>
</p>
<p><b>--show-types</b></p>
<p>When showing sockets, show the type of the socket.
<p>Added in version 202.</p>
</p>
<p><b>--job-mode=</b></p>
<p>When queuing a new job, this option controls how to deal with already queued jobs. It takes one of &quot;fail&quot;, &quot;lenient&quot;, &quot;replace&quot;, &quot;replace-irreversibly&quot;, &quot;isolate&quot;, &quot;ignore-dependencies&quot;, &quot;ignore-requirements&quot;, &quot;flush&quot;, &quot;triggering&quot;, or &quot;restart-dependencies&quot;. Defaults to &quot;replace&quot;, except when the <b>isolate</b> command is used which implies the &quot;isolate&quot; job mode.
<p>If &quot;fail&quot; is specified and a requested operation on weak dependencies conflicts with a pending job (more specifically: causes an already pending start job to be reversed into a stop job or vice versa), cause the operation to fail.</p>
<p>If &quot;lenient&quot; is specified and a requested operation conflicts with any active/activating unit, cause the operation to fail.</p>
<p>If &quot;replace&quot; (the default) is specified, any conflicting pending job will be replaced, as necessary.</p>
<p>If &quot;replace-irreversibly&quot; is specified, operate like &quot;replace&quot;, but also mark the new jobs as irreversible. This prevents future conflicting transactions from replacing these jobs (or even being enqueued while the irreversible jobs are still pending). Irreversible jobs can still be cancelled using the <b>cancel</b> command. This job mode should be used on any transaction which pulls in shutdown.target.</p>
<p>&quot;isolate&quot; is only valid for start operations and causes all other units to be stopped when the specified unit is started. This mode is always used when the <b>isolate</b> command is used.</p>
<p>&quot;flush&quot; will cause all queued jobs to be canceled when the new job is enqueued.</p>
<p>If &quot;ignore-dependencies&quot; is specified, then all unit dependencies are ignored for this new job and the operation is executed immediately. If passed, no required units of the unit passed will be pulled in, and no ordering dependencies will be honored. This is mostly a debugging and rescue tool for the administrator and should not be used by applications.</p>
<p>&quot;ignore-requirements&quot; is similar to &quot;ignore-dependencies&quot;, but only causes the requirement dependencies to be ignored, the ordering dependencies will still be honored.</p>
<p>&quot;triggering&quot; may only be used with <b>systemctl stop</b>. In this mode, the specified unit and any active units that trigger it are stopped. See the discussion of <i>Triggers=</i> in <b>systemd.unit</b>(5) for more information about triggering units.</p>
<p>&quot;restart-dependencies&quot; may only be used with <b>systemctl start</b>. In this mode, dependencies of the specified unit will receive restart propagation, as if a restart job had been enqueued for the unit.</p>
<p>Added in version 209.</p>
</p>
<p><b>-T</b>, <b>--show-transaction</b></p>
<p>When enqueuing a unit job (for example as effect of a <b>systemctl start</b> invocation or similar), show brief information about all jobs enqueued, covering both the requested job and any added because of unit dependencies. Note that the output will only include jobs immediately part of the transaction requested. It is possible that service start-up program code run as effect of the enqueued jobs might request further jobs to be pulled in. This means that completion of the listed jobs might ultimately entail more jobs than the listed ones.
<p>Added in version 242.</p>
</p>
<p><b>--fail</b></p>
<p>Shorthand for <b>--job-mode=</b>fail.
<p>When used with the <b>kill</b> command, if no units were killed, the operation results in an error.</p>
<p>Added in version 227.</p>
</p>
<p><b>--check-inhibitors=</b></p>
<p>When system shutdown or sleep state is requested, this option controls checking of inhibitor locks. It takes one of &quot;auto&quot;, &quot;yes&quot;, and &quot;no&quot;. Defaults to &quot;auto&quot;, which means logind will perform the check and respect active inhibitor locks, but <b>systemctl</b> will only do a client-side check for interactive invocations (i.e. from a TTY), so that a more friendly and informative error can be returned to users. &quot;no&quot; disables the checks both in <b>systemctl</b> and <b><a href="/docs/linux/man/8-systemd-logind/">systemd-logind</a></b>(8).
<p>Applications can establish inhibitor locks to prevent certain important operations (such as CD burning) from being interrupted by system shutdown or sleep. Any user may take these locks and privileged users may override these locks. If any locks are taken, shutdown and sleep state requests will normally fail (unless explicitly overridden with &quot;no&quot;).</p>
<p>Option <b>--force</b> provides another way to override inhibitors.</p>
<p>Added in version 248.</p>
</p>
<p><b>-i</b></p>
<p>Shortcut for <b>--check-inhibitors=no</b>.
<p>Added in version 198.</p>
</p>
<p><b>--dry-run</b></p>
<p>Just print what would be done. Currently supported by verbs <b>halt</b>, <b>poweroff</b>, <b>reboot</b>, <b>kexec</b>, <b>suspend</b>, <b>hibernate</b>, <b>hybrid-sleep</b>, <b>suspend-then-hibernate</b>, <b>default</b>, <b>rescue</b>, <b>emergency</b>, and <b>exit</b>.
<p>Added in version 236.</p>
</p>
<p><b>-q</b>, <b>--quiet</b></p>
<p>Suppress printing of the results of various commands and also the hints about truncated log lines. This does not suppress output of commands for which the printed output is the only result (like <b>show</b>). Errors are always printed.</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Display unit log output while executing unit operations.
<p>Added in version 258.</p>
</p>
<p><b>--no-warn</b></p>
<p>Do not generate the warnings shown by default in the following cases:

<p>&#8226;when <b>systemctl</b> is invoked without procfs mounted on /proc/,</p>

<p>&#8226;when using <b>enable</b> or <b>disable</b> on units without install information (i.e. do not have or have an empty [Install] section),</p>

<p>&#8226;when using <b>disable</b> combined with <b>--user</b> on units that are enabled in global scope,</p>

<p>&#8226;when a <b>stop</b>-ped, <b>disable</b>-d, or <b>mask</b>-ed unit still has active triggering units,</p>

<p>&#8226;when a unit file is changed and requires <b>daemon-reload</b>.</p>
<p>Added in version 253.</p>
</p>
<p><b>--no-block</b></p>
<p>Do not synchronously wait for the requested operation to finish. If this is not specified, the job will be verified, enqueued and <b>systemctl</b> will wait until the unit's start-up is completed. By passing this argument, it is only verified and enqueued. This option may not be combined with <b>--wait</b>.</p>
<p><b>--wait</b></p>
<p>When used with <b>start</b> or <b>restart</b>, synchronously wait for started units to terminate again. This option may not be combined with <b>--no-block</b>. Note that this will wait forever if any given unit never terminates (by itself or by getting stopped explicitly); particularly services which use &quot;RemainAfterExit=yes&quot;.
<p>When used with <b>is-system-running</b>, wait until the boot process is completed before returning.</p>
<p>When used with <b>kill</b>, wait until the signalled units terminate. Note that this will wait forever if any given unit never terminates.</p>
<p>Added in version 232.</p>
</p>
<p><b>--user</b></p>
<p>Talk to the service manager of the calling user, rather than the service manager of the system.</p>
<p><b>--system</b></p>
<p>Talk to the service manager of the system. This is the implied default.</p>
<p><b>--failed</b></p>
<p>List units in failed state. This is equivalent to <b>--state=failed</b>.
<p>Added in version 233.</p>
</p>
<p><b>--no-wall</b></p>
<p>Do not send wall message before halt, power-off and reboot.</p>
<p><b>--global</b></p>
<p>When used with <b>enable</b> and <b>disable</b>, operate on the global user configuration directory, thus enabling or disabling a unit file globally for all future logins of all users.</p>
<p><b>--no-reload</b></p>
<p>When used with <b>enable</b>, <b>disable</b>, <b>preset</b>, <b>mask</b>, or <b>unmask</b>, do not implicitly reload daemon configuration after executing the changes.</p>
<p><b>--kill-whom=</b></p>
<p>When used with <b>kill</b>, choose which processes to send a UNIX process signal to. Must be one of <b>main</b>, <b>control</b>, <b>cgroup</b> or <b>all</b> to select whether to kill only the main process, the control process, all processes in the unit's control group or all processes of the unit. The main process of the unit is the one that defines the life-time of it. A control process of a unit is one that is invoked by the manager to induce state changes of it. For example, all processes started due to the <i>ExecStartPre=</i>, <i>ExecStop=</i> or <i>ExecReload=</i> settings of service units are control processes. Note that there is only one control process per unit at a time, as only one state change is executed at a time. For services of type <i>Type=forking</i>, the initial process started by the manager for <i>ExecStart=</i> is a control process, while the process ultimately forked off by that one is then considered the main process of the unit (if it can be determined). This is different for service units of other types, where the process forked off by the manager for <i>ExecStart=</i> is always the main process itself. A service unit consists of zero or one main process, zero or one control process plus any number of additional processes part of the unit's control group. Not all unit types manage processes of these types however. For example, for mount units, control processes are defined (which are the invocations of /usr/bin/mount and /usr/bin/umount), but no main process is defined. If omitted, defaults to <b>all</b>, except if <b>--kill-subgroup=</b> is used in which case defaults to <b>cgroup</b>.
<p>Added in version 252.</p>
</p>
<p><b>--kill-value=</b><b></b><i>INT</i></p>
<p>If used with the <b>kill</b> command, enqueues a signal along with the specified integer value parameter to the specified process(es). This operation is only available for POSIX Realtime Signals (i.e. <b>--signal=SIGRTMIN+...</b> or <b>--signal=SIGRTMAX-...</b>), and ensures the signals are generated via the <b><a href="/docs/linux/man/3-sigqueue/">sigqueue</a></b>(3) system call, rather than <b>kill</b>(3). The specified value must be a 32-bit signed integer, and may be specified either in decimal, in hexadecimal (if prefixed with &quot;0x&quot;), octal (if prefixed with &quot;0o&quot;) or binary (if prefixed with &quot;0b&quot;)
<p>If this option is used the signal will only be enqueued on the control or main process of the unit, never on other processes belonging to the unit, i.e. <b>--kill-whom=all</b> will only affect main and control processes but no other processes.</p>
<p>Added in version 254.</p>
</p>
<p><b>--kill-subgroup=</b><b></b><i>PATH</i></p>
<p>Takes a control group sub-path to send signals to, for use with the <b>kill</b> command. By default the chosen signal is delivered to all processes of the unit's cgroups (as well as the main/control processes (if outside) &#8211; subject to <b>--kill-whom=</b>). But with this option a subgroup can be selelected instead. This functionality is only available if &quot;cgroup&quot; or &quot;cgroup-fail&quot; are used with <b>--kill-whom=</b>, and in fact the former is the default if <b>--kill-subgroup=</b> is used.
<p>The specified path may, but doesn't have to be prefixed with a slash, and its absence or presence has no effect, the path is either way taken relative to the unit's main control group path.</p>
<p>This functionality is only available on units where control group delegation is enabled (see <i>Delegate=</i> in <b>systemd.resource-control</b>(5)).</p>
<p>Added in version 258.</p>
</p>
<p><b>-s</b>, <b>--signal=</b></p>
<p>When used with <b>kill</b>, choose which signal to send to selected processes. Must be one of the well-known signal specifiers such as <b>SIGTERM</b>, <b>SIGINT</b> or <b>SIGSTOP</b>. If omitted, defaults to <b>SIGTERM</b>.
<p>The special value &quot;help&quot; will list the known values and the program will exit immediately, and the special value &quot;list&quot; will list known values along with the numerical signal numbers and the program will exit immediately.</p>
</p>
<p><b>--what=</b></p>
<p>Select what type of per-unit resources to remove when the <b>clean</b> command is invoked, see above. Takes one of <b>configuration</b>, <b>state</b>, <b>cache</b>, <b>logs</b>, <b>runtime</b>, <b>fdstore</b> to select the type of resource. This option may be specified more than once, in which case all specified resource types are removed. Also accepts the special value <b>all</b> as a shortcut for specifying all six resource types. If this option is not specified defaults to the combination of <b>cache</b>, <b>runtime</b> and <b>fdstore</b>, i.e. the three kinds of resources that are generally considered to be redundant and can be reconstructed on next invocation. The empty argument can be used to reset to this default.
<p>Note that the explicit removal of the <b>fdstore</b> resource type is only useful if the <i>FileDescriptorStorePreserve=</i> option is enabled, since the file descriptor store is otherwise cleaned automatically when the unit is stopped.</p>
<p>Added in version 243.</p>
</p>
<p><b>-f</b>, <b>--force</b></p>
<p>When used with <b>enable</b>, overwrite any existing conflicting symlinks.
<p>When used with <b>edit</b>, create all of the specified units which do not already exist.</p>
<p>When used with <b>suspend</b>, <b>hibernate</b>, <b>hybrid-sleep</b>, or <b>suspend-then-hibernate</b>, the error returned by <b>systemd-logind</b> will be ignored, and the operation will be performed directly through starting the corresponding units.</p>
<p>When used with <b>halt</b>, <b>poweroff</b>, <b>reboot</b>, or <b>kexec</b>, execute the selected operation without shutting down all units. However, all processes will be killed forcibly and all file systems are unmounted or remounted read-only. This is hence a drastic but relatively safe option to request an immediate reboot. If <b>--force</b> is specified twice for these operations (with the exception of <b>kexec</b>), they will be executed immediately, without terminating any processes or unmounting any file systems.</p>

<p>
<br/>
<b>Warning</b>
<br/>
Specifying <b>--force</b> twice with any of these operations might result in data loss. Note that when <b>--force</b> is specified twice the selected operation is executed by <b>systemctl</b> itself, and the system manager is not contacted. This means the command should succeed even when the system manager has crashed.

</p>
</p>
<p><b>--message=</b></p>
<p>When used with <b>halt</b>, <b>poweroff</b> or <b>reboot</b>, set a short message explaining the reason for the operation. The message will be logged together with the default shutdown message.
<p>Added in version 225.</p>
</p>
<p><b>--now</b></p>
<p>When used with <b>enable</b>, <b>disable</b>, <b>mask</b>, or <b>reenable</b>, also start/stop/try-restart the units after the specified unit file operations succeed.
<p>Added in version 220.</p>
</p>
<p><b>--root=</b></p>
<p>When used with <b>enable</b>/<b>disable</b>/<b>is-enabled</b> (and related commands), use the specified root path when looking for unit files. If this option is present, <b>systemctl</b> will operate on the file system directly, instead of communicating with the <b>systemd</b> daemon to carry out changes.</p>
<p><b>--image=</b><b></b><i>image</i></p>
<p>Takes a path to a disk image file or block device node. If specified, all operations are applied to file system in the indicated disk image. This option is similar to <b>--root=</b>, but operates on file systems stored in disk images or block devices. The disk image should either contain just a file system or a set of file systems within a GPT partition table, following the <b>UAPI.2 Discoverable Partitions Specification</b>[2]. For further information on supported disk images, see <b><a href="/docs/linux/man/1-systemd-nspawn/">systemd-nspawn</a></b>(1)'s switch of the same name.
<p>Added in version 252.</p>
</p>
<p><b>--image-policy=</b><b></b><i>policy</i></p>
<p>Takes an image policy string as argument, as per <b>systemd.image-policy</b>(7). The policy is enforced when operating on the disk image specified via <b>--image=</b>, see above. If not specified, defaults to the &quot;*&quot; policy, i.e. all recognized file systems in the image are used.</p>
<p><b>--runtime</b></p>
<p>When used with <b>enable</b>, <b>disable</b>, <b>edit</b>, (and related commands), make changes only temporarily, so that they are lost on the next reboot. This will have the effect that changes are not made in subdirectories of /etc/ but in /run/, with identical immediate effects, however, since the latter is lost on reboot, the changes are lost too.
<p>Similarly, when used with <b>set-property</b>, make changes only temporarily, so that they are lost on the next reboot.</p>
</p>
<p><b>--preset-mode=</b></p>
<p>Takes one of &quot;full&quot; (the default), &quot;enable-only&quot;, &quot;disable-only&quot;. When used with the <b>preset</b> or <b>preset-all</b> commands, controls whether units shall be disabled and enabled according to the preset rules, or only enabled, or only disabled.
<p>Added in version 215.</p>
</p>
<p><b>-n</b>, <b>--lines=</b></p>
<p>When used with <b>status</b>, controls the number of journal lines to show, counting from the most recent ones. Takes a positive integer argument, or 0 to disable journal output. Defaults to 10.</p>
<p><b>-o</b>, <b>--output=</b></p>
<p>When used with <b>status</b>, controls the formatting of the journal entries that are shown. For the available choices, see <b><a href="/docs/linux/man/1-journalctl/">journalctl</a></b>(1). Defaults to &quot;short&quot;.</p>
<p><b>--firmware-setup</b></p>
<p>When used with the <b>reboot</b>, <b>poweroff</b>, or <b>halt</b> command, indicate to the system's firmware to reboot into the firmware setup interface for the next boot. Note that this functionality is not available on all systems.
<p>Added in version 220.</p>
</p>
<p><b>--boot-loader-menu=</b><b></b><i>timeout</i></p>
<p>When used with the <b>reboot</b>, <b>poweroff</b>, or <b>halt</b> command, indicate to the system's boot loader to show the boot loader menu on the following boot. Takes a time value as parameter &#8212; indicating the menu timeout. Pass zero in order to disable the menu timeout. Note that not all boot loaders support this functionality.
<p>Added in version 242.</p>
</p>
<p><b>--boot-loader-entry=</b><b></b><i>ID</i></p>
<p>When used with the <b>reboot</b>, <b>poweroff</b>, or <b>halt</b> command, indicate to the system's boot loader to boot into a specific boot loader entry on the following boot. Takes a boot loader entry identifier as argument, or &quot;help&quot; in order to list available entries. Note that not all boot loaders support this functionality.
<p>Added in version 242.</p>
</p>
<p><b>--reboot-argument=</b></p>
<p>This switch is used with <b>reboot</b>. The value is architecture and firmware specific. As an example, &quot;recovery&quot; might be used to trigger system recovery, and &quot;fota&quot; might be used to trigger a &#8220;firmware over the air&#8221; update.
<p>Added in version 246.</p>
</p>
<p><b>--kernel-cmdline=</b></p>
<p>When used with <b>kexec</b>, append the specified string to the kernel command line options of the kexec kernel. The kernel command line is taken from the boot loader entry of the currently booted kernel (as selected automatically when no kexec kernel is preloaded, see <b>kexec</b> above). This string is appended verbatim, separated from the existing options by a single space. <b>systemctl kexec</b> will fail if this option is specified when a kexec kernel is already loaded.
<p>Added in version 261.</p>
</p>
<p><b>--plain</b></p>
<p>When used with <b>list-dependencies</b>, <b>list-units</b> or <b>list-machines</b>, the output is printed as a list instead of a tree, and the bullet circles are omitted.
<p>Added in version 203.</p>
</p>
<p><b>--timestamp=</b></p>
<p>Change the format of printed timestamps. The following values may be used:
<p><b>pretty</b> (this is the default)</p>
<p>&quot;Day YYYY-MM-DD HH:MM:SS TZ&quot;
<p>Added in version 248.</p>
</p>
<p><b>unix</b></p>
<p>&quot;@seconds-since-the-epoch&quot;
<p>Added in version 251.</p>
</p>
<p><b>us</b>, <b>&#956;s</b></p>
<p>&quot;Day YYYY-MM-DD HH:MM:SS.UUUUUU TZ&quot;
<p>Added in version 248.</p>
</p>
<p><b>utc</b></p>
<p>&quot;Day YYYY-MM-DD HH:MM:SS UTC&quot;
<p>Added in version 248.</p>
</p>
<p><b>us+utc</b>, <b>&#956;s+utc</b></p>
<p>&quot;Day YYYY-MM-DD HH:MM:SS.UUUUUU UTC&quot;
<p>Added in version 248.</p>
</p>
<p>Added in version 247.</p>
</p>
<p><b>--mkdir</b></p>
<p>When used with <b>bind</b>, creates the destination file or directory before applying the bind mount. Note that even though the name of this option suggests that it is suitable only for directories, this option also creates the destination file node to mount over if the object to mount is not a directory, but a regular file, device node, socket or FIFO.
<p>Added in version 248.</p>
</p>
<p><b>--read-only</b></p>
<p>When used with <b>bind</b>, creates a read-only bind mount.
<p>Added in version 248.</p>
</p>
<p><b>--drop-in=</b><b></b><i>NAME</i></p>
<p>When used with <b>edit</b>, use <i>NAME</i> as the drop-in file name instead of override.conf.
<p>Added in version 253.</p>
</p>
<p><b>--when=</b></p>
<p>When used with <b>halt</b>, <b>poweroff</b>, <b>reboot</b> or <b>kexec</b>, schedule the action to be performed at the given timestamp, which should adhere to the syntax documented in <b>systemd.time</b>(7) section &quot;PARSING TIMESTAMPS&quot;. Specially, if &quot;show&quot; is given, the currently scheduled action will be shown, which can be canceled by passing an empty string or &quot;cancel&quot;. &quot;auto&quot; will schedule the action according to maintenance window or one minute in the future.
<p>The specified timestamp is a lower bound only: it declares the earliest point in time the requested action may take place, i.e. the action is executed as soon as possible, but not before the given timestamp. It is <i>not</i> a condition that is checked, and specifying a timestamp in the past is not an error: the action is then executed immediately. This is intentional, as the alternative would be racy and surprising &#8212; consider <b>--when=now</b>, which by the time the request is processed necessarily refers to the past, or <b>--when=+50ms</b>, which might well already have elapsed due to scheduling latencies before the request is dispatched. In both cases the requested action is still carried out, as the user asked for it.</p>
<p>If a timestamp in the past shall not result in the action being executed, this must be checked for explicitly before invoking <b>systemctl</b>.</p>
<p>Added in version 254.</p>
</p>
<p><b>--stdin</b></p>
<p>When used with <b>edit</b>, the contents of the file will be read from standard input and the editor will not be launched. In this mode, the old contents of the file are completely replaced. This is useful to &quot;edit&quot; unit files from scripts:

<p>
<pre>$ systemctl edit --drop-in=limits.conf --stdin some-service.service &lt;&lt;EOF
[Unit]
AllowedCPUs=7,11
EOF</pre>
</p>
<p>Multiple drop-ins may be &quot;edited&quot; in this mode; the same contents will be written to all of them.</p>
<p>Added in version 256.</p>
</p>
<p><b>-H</b>, <b>--host=</b></p>
<p>Execute the operation remotely. Specify a hostname, or a username and hostname separated by &quot;@&quot;, to connect to. The hostname may optionally be suffixed by a port ssh is listening on, separated by &quot;:&quot;, and then a container name, separated by &quot;/&quot;, which connects directly to a specific container on the specified host. This will use SSH to talk to the remote machine manager instance. Container names may be enumerated with <b>machinectl -H </b><b></b><i>HOST</i>. Put IPv6 addresses in brackets.</p>
<p><b>-M</b>, <b>--machine=</b></p>
<p>Execute operation on a local container. Specify a container name to connect to, optionally prefixed by a user name to connect as and a separating &quot;@&quot; character. If the special string &quot;.host&quot; is used in place of the container name, a connection to the local system is made (which is useful to connect to a specific user's user bus: &quot;--user --machine=lennart@.host&quot;). If the &quot;@&quot; syntax is not used, the connection is made as root user. If the &quot;@&quot; syntax is used either the left hand side or the right hand side may be omitted (but not both) in which case the local user name and &quot;.host&quot; are implied.</p>
<p><b>-C</b>, <b>--capsule=</b></p>
<p>Execute operation on a capsule. Specify a capsule name to connect to. See <b>capsule@.service</b>(5) for details about capsules.
<p>Added in version 256.</p>
</p>
<p><b>--no-ask-password</b></p>
<p>Do not query the user for authentication for privileged operations.</p>
<p><b>--no-pager</b></p>
<p>Do not pipe output into a pager.</p>
<p><b>--legend=</b><b></b><i>BOOL</i></p>
<p>Enable or disable printing of the legend, i.e. column headers and the footer with hints. The legend is printed by default, unless disabled with <b>--quiet</b> or similar.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Print a short help text and exit.</p>
<p><b>--version</b></p>
<p>Print a short version string and exit.</p> <h2>EXIT STATUS</h2>
<p>On success, 0 is returned, a non-zero failure code otherwise.</p>
<p><b>systemctl</b> uses the return codes defined by LSB, as defined in <b>LSB 3.0.0</b>[3].</p>
<p><b>Table&#160;5.&#160;LSB return codes</b></p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Value</b></td> <td><b>Description in LSB</b></td> <td><b>Use in systemd</b></td> </tr> <tr> <td><b>0</b></td> <td>&quot;program is running or service is OK&quot;</td> <td>unit is active</td> </tr> <tr> <td><b>1</b></td> <td>&quot;program is dead and /var/run pid file exists&quot;</td> <td>unit <i>not</i> failed (used by <b>is-failed</b>)</td> </tr> <tr> <td><b>2</b></td> <td>&quot;program is dead and /var/lock lock file exists&quot;</td> <td>unused</td> </tr> <tr> <td><b>3</b></td> <td>&quot;program is not running&quot;</td> <td>unit is not active</td> </tr> <tr> <td><b>4</b></td> <td>&quot;program or service status is unknown&quot;</td> <td>no such unit</td> </tr>
</table>

<p>The mapping of LSB service states to systemd unit states is imperfect, so it is better to not rely on those return values but to look for specific unit states and substates instead. <br/>
</p> <h2>ENVIRONMENT</h2>
<p><i>$SYSTEMD_EDITOR</i></p>
<p>Editor to use when editing units; overrides <i>$EDITOR</i> and <i>$VISUAL</i>. If neither <i>$SYSTEMD_EDITOR</i> nor <i>$EDITOR</i> nor <i>$VISUAL</i> are present or if it is set to an empty string or if their execution failed, systemctl will try to execute well known editors in this order: <b><a href="/docs/linux/man/1-editor/">editor</a></b>(1), <b><a href="/docs/linux/man/1-nano/">nano</a></b>(1), <b><a href="/docs/linux/man/1-vim/">vim</a></b>(1), <b><a href="/docs/linux/man/1-vi/">vi</a></b>(1).
<p>Added in version 218.</p>
</p>
<p><i>$SYSTEMD_LOG_LEVEL</i></p>
<p>The maximum log level of emitted messages (messages with a higher log level, i.e. less important ones, will be suppressed). Takes a comma-separated list of values. A value may be either one of (in order of decreasing importance) <b>emerg</b>, <b>alert</b>, <b>crit</b>, <b>err</b>, <b>warning</b>, <b>notice</b>, <b>info</b>, <b>debug</b>, or an integer in the range 0...7. See <b><a href="/docs/linux/man/3-syslog/">syslog</a></b>(3) for more information. Each value may optionally be prefixed with one of <b>console</b>, <b>syslog</b>, <b>kmsg</b> or <b>journal</b> followed by a colon to set the maximum log level for that specific log target (e.g. <b>SYSTEMD_LOG_LEVEL=debug,console:info</b> specifies to log at debug level except when logging to the console which should be at info level). Note that the global maximum log level takes priority over any per target maximum log levels.</p>
<p><i>$SYSTEMD_LOG_COLOR</i></p>
<p>A boolean. If true, messages written to the tty will be colored according to priority.
<p>This setting is only useful when messages are written directly to the terminal, because <b><a href="/docs/linux/man/1-journalctl/">journalctl</a></b>(1) and other tools that display logs will color messages based on the log level on their own.</p>
</p>
<p><i>$SYSTEMD_LOG_TIME</i></p>
<p>A boolean. If true, console log messages will be prefixed with a timestamp.
<p>This setting is only useful when messages are written directly to the terminal or a file, because <b><a href="/docs/linux/man/1-journalctl/">journalctl</a></b>(1) and other tools that display logs will attach timestamps based on the entry metadata on their own.</p>
</p>
<p><i>$SYSTEMD_LOG_LOCATION</i></p>
<p>A boolean. If true, messages will be prefixed with a filename and line number in the source code where the message originates.
<p>Note that the log location is often attached as metadata to journal entries anyway. Including it directly in the message text can nevertheless be convenient when debugging programs.</p>
</p>
<p><i>$SYSTEMD_LOG_TARGET</i></p>
<p>The destination for log messages. One of <b>console</b> (log to the attached tty), <b>console-prefixed</b> (log to the attached tty but with prefixes encoding the log level and &quot;facility&quot;, see <b><a href="/docs/linux/man/3-syslog/">syslog</a></b>(3), <b>kmsg</b> (log to the kernel circular log buffer), <b>journal</b> (log to the journal), <b>journal-or-kmsg</b> (log to the journal if available, and to kmsg otherwise), <b>auto</b> (determine the appropriate log target automatically, the default), <b>null</b> (disable log output).</p>
<p><i>$SYSTEMD_PAGER</i>, <i>$PAGER</i></p>
<p>Pager to use when <b>--no-pager</b> is not given. <i>$SYSTEMD_PAGER</i> is used if set; otherwise <i>$PAGER</i> is used. If neither <i>$SYSTEMD_PAGER</i> nor <i>$PAGER</i> are set, a set of well-known pager implementations is tried in turn, including <b><a href="/docs/linux/man/1-less/">less</a></b>(1) and <b><a href="/docs/linux/man/1-more/">more</a></b>(1), until one is found. If no pager implementation is discovered, no pager is invoked. Setting those environment variables to an empty string or the value &quot;cat&quot; is equivalent to passing <b>--no-pager</b>.
<p>Note: if <i>$SYSTEMD_PAGERSECURE</i> is not set, <i>$SYSTEMD_PAGER</i> and <i>$PAGER</i> can only be used to disable the pager (with &quot;cat&quot; or &quot;&quot;), and are otherwise ignored.</p>
</p>
<p><i>$SYSTEMD_LESS</i></p>
<p>Override the options passed to <b>less</b> (by default &quot;FRSXMK&quot;).
<p>Users might want to change two options in particular:</p>
<p><b>K</b></p>
<p>This option instructs the pager to exit immediately when Ctrl+C is pressed. To allow <b>less</b> to handle Ctrl+C itself to switch back to the pager command prompt, unset this option.
<p>If the value of <i>$SYSTEMD_LESS</i> does not include &quot;K&quot;, and the pager that is invoked is <b>less</b>, Ctrl+C will be ignored by the executable, and needs to be handled by the pager.</p>
</p>
<p><b>X</b></p>
<p>This option instructs the pager to not send termcap initialization and deinitialization strings to the terminal. It is set by default to allow command output to remain visible in the terminal even after the pager exits. Nevertheless, this prevents some pager functionality from working, in particular paged output cannot be scrolled with the mouse.</p>
<p>Note that setting the regular <i>$LESS</i> environment variable has no effect for <b>less</b> invocations by systemd tools.</p>
<p>See <b><a href="/docs/linux/man/1-less/">less</a></b>(1) for more discussion.</p>
</p>
<p><i>$SYSTEMD_LESSCHARSET</i></p>
<p>Override the charset passed to <b>less</b> (by default &quot;utf-8&quot;, if the invoking terminal is determined to be UTF-8 compatible).
<p>Note that setting the regular <i>$LESSCHARSET</i> environment variable has no effect for <b>less</b> invocations by systemd tools.</p>
</p>
<p><i>$SYSTEMD_PAGERSECURE</i></p>
<p>Common pager commands like <b><a href="/docs/linux/man/1-less/">less</a></b>(1), in addition to &quot;paging&quot;, i.e. scrolling through the output, support opening of or writing to other files and running arbitrary shell commands. When commands are invoked with elevated privileges, for example under <b><a href="/docs/linux/man/8-sudo/">sudo</a></b>(8) or <b><a href="/docs/linux/man/1-pkexec/">pkexec</a></b>(1), the pager becomes a security boundary. Care must be taken that only programs with strictly limited functionality are used as pagers, and unintended interactive features like opening or creation of new files or starting of subprocesses are not allowed. &quot;Secure mode&quot; for the pager may be enabled as described below, <i>if the pager supports that</i> (most pagers are not written in a way that takes this into consideration). It is recommended to either explicitly enable &quot;secure mode&quot; or to completely disable the pager using <b>--no-pager</b> or <i>PAGER=cat</i> when allowing untrusted users to execute commands with elevated privileges.
<p>This option takes a boolean argument. When set to true, the &quot;secure mode&quot; of the pager is enabled. In &quot;secure mode&quot;, <b>LESSSECURE=1</b> will be set when invoking the pager, which instructs the pager to disable commands that open or create new files or start new subprocesses. Currently only <b><a href="/docs/linux/man/1-less/">less</a></b>(1) is known to understand this variable and implement &quot;secure mode&quot;.</p>
<p>When set to false, no limitation is placed on the pager. Setting <i>SYSTEMD_PAGERSECURE=0</i> or not removing it from the inherited environment may allow the user to invoke arbitrary commands.</p>
<p>When <i>$SYSTEMD_PAGERSECURE</i> is not set, systemd tools attempt to automatically figure out if &quot;secure mode&quot; should be enabled and whether the pager supports it. &quot;Secure mode&quot; is enabled if the effective UID is not the same as the owner of the login session, see <b><a href="/docs/linux/man/2-geteuid/">geteuid</a></b>(2) and <b><a href="/docs/linux/man/3-sd_pid_get_owner_uid/">sd_pid_get_owner_uid</a></b>(3), or when running under <b><a href="/docs/linux/man/8-sudo/">sudo</a></b>(8) or similar tools (<i>$SUDO_UID</i> is set [4]). In those cases, <i>SYSTEMD_PAGERSECURE=1</i> will be set and pagers which are not known to implement &quot;secure mode&quot; will not be used at all. Note that this autodetection only covers the most common mechanisms to elevate privileges and is intended as convenience. It is recommended to explicitly set <i>$SYSTEMD_PAGERSECURE</i> or disable the pager.</p>
<p>Note that if the <i>$SYSTEMD_PAGER</i> or <i>$PAGER</i> variables are to be honoured, other than to disable the pager, <i>$SYSTEMD_PAGERSECURE</i> must be set too.</p>
</p>
<p><i>$SYSTEMD_COLORS</i></p>
<p>Takes a boolean argument, or a special value. By default (unset), <b>systemd</b> and related utilities will use colors in their output if possible. If <i>$COLORTERM</i> is set to &quot;truecolor&quot; or &quot;24bit&quot;, 24-bit colors will be enabled, 256 colors otherwise, unless <i>$NO_COLOR</i> or <i>$TERM</i> indicates colors are disabled.
<p><b>true</b></p>
<p>Same as unset, except that <i>$NO_COLOR</i> is ignored.</p>
<p><b>false</b></p>
<p>The output will be monochrome.</p>
<p>&quot;16&quot;, &quot;256&quot;, &quot;24bit&quot;</p>
<p>Always use the base 16 ANSI colors, 256 colors, or 24 bit color, respectively.</p>
<p>&quot;auto-16&quot;, &quot;auto-256&quot;, &quot;auto-24bit&quot;</p>
<p>Use the given quantity of colours, subject to <i>$TERM</i>, and what the console is connected to.</p>
</p>
<p><i>$SYSTEMD_URLIFY</i></p>
<p>The value must be a boolean. Controls whether clickable links should be generated in the output for terminal emulators supporting this. This can be specified to override the decision that <b>systemd</b> makes based on <i>$TERM</i> and other conditions.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b><a href="/docs/linux/man/1-journalctl/">journalctl</a></b>(1), <b><a href="/docs/linux/man/1-loginctl/">loginctl</a></b>(1), <b><a href="/docs/linux/man/1-machinectl/">machinectl</a></b>(1), <b>systemd.unit</b>(5), <b>systemd.resource-control</b>(5), <b>systemd.special</b>(7), <b><a href="/docs/linux/man/1-wall/">wall</a></b>(1), <b>systemd.preset</b>(5), <b>systemd.generator</b>(7), <b><a href="/docs/linux/man/7-glob/">glob</a></b>(7)</p> <h2>NOTES</h2>
<dl> <dt> 1.</dt> <dd>UAPI.1 Boot Loader Specification</dd>
</dl>
<p>https://uapi-group.org/specifications/specs/boot_loader_specification</p>
<dl> <dt> 2.</dt> <dd>UAPI.2 Discoverable Partitions Specification</dd>
</dl>
<p>https://uapi-group.org/specifications/specs/discoverable_partitions_specification</p>
<dl> <dt> 3.</dt> <dd>LSB 3.0.0</dd>
</dl>
<p>http://refspecs.linuxbase.org/LSB_3.0.0/LSB-PDA/LSB-PDA/iniscrptact.html</p>
<dl> <dt> 4.</dt> <dd>It is recommended for other tools to set and check <i>$SUDO_UID</i> as appropriate, treating it is a common interface.  </dd>
</dl>
