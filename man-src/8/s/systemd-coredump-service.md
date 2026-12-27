---
title: "systemd-coredump@.service(8)"
name: "systemd-coredump-service"
section: "8"
letter: "s"
url: "/docs/linux/man/8-systemd-coredump-service/"
description: "systemd-coredump, systemd-coredump.socket, systemd-coredump@.service – Acquire, save and process core dumps"
---

<p>systemd-coredump, systemd-coredump.socket, systemd-coredump@.service – Acquire, save and process core dumps</p> <h2>SYNOPSIS</h2>
<p>/usr/lib/systemd/systemd-coredump</p><p>/usr/lib/systemd/systemd-coredump --backtrace</p><p>systemd-coredump@.service</p><p>systemd-coredump.socket</p><h2>DESCRIPTION</h2>
<p>systemd-coredump@.service is a system service to process core dumps. It will log a summary of the event to <b><a href="/docs/linux/man/8-systemd-journald-service/">systemd-journald.service</a></b>(8), including information about the process identifier, owner, the signal that killed the process, and the stack trace if possible. It may also save the core dump for later processing. See the &quot;Information about the crashed process&quot; section below.</p>
<p>The behavior of a specific program upon reception of a signal is governed by a few factors which are described in detail in <b><a href="/docs/linux/man/5-core/">core</a></b>(5). In particular, the core dump will only be processed when the related process resource limits (<b>RLIMIT_CORE</b>) are sufficient.</p>
<p>Core dumps can be written to the journal or saved as a file. In both cases, they can be retrieved for further processing, for example in <b><a href="/docs/linux/man/1-gdb/">gdb</a></b>(1). See <b><a href="/docs/linux/man/1-coredumpctl/">coredumpctl</a></b>(1), in particular the <b>list</b> and <b>debug</b> verbs.</p>
<p>By default, <b>systemd-coredump</b> will log the core dump to the journal, including a backtrace if possible, and store the core dump (an image of the memory contents of the process) itself in an external file in /var/lib/systemd/coredump/. These core dumps are deleted after a few days by default; see /usr/lib/tmpfiles.d/systemd.conf for details. Note that the removal of core files from the file system and the purging of journal entries are independent, and the core file may be present without the journal entry, and journal entries may point to since-removed core files. Some metadata is attached to core files in the form of extended attributes, so the core files are useful for some purposes even without the full metadata available in the journal entry.</p>
<p>For further details see <b>systemd Coredump Handling</b>[1].</p> <h3>Invocation of systemd-coredump</h3>
<p>The <b>systemd-coredump</b> executable does the actual work. It is invoked twice: once as the handler by the kernel, and the second time in the systemd-coredump@.service to actually write the data to the journal and process and save the core file.</p>
<p>When the kernel invokes <b>systemd-coredump</b> to handle a core dump, it runs in privileged mode, and will connect to the socket created by the systemd-coredump.socket unit, which in turn will spawn an unprivileged systemd-coredump@.service instance to process the core dump. Hence systemd-coredump.socket and systemd-coredump@.service are helper units which do the actual processing of core dumps and are subject to normal service management.</p>
<p>It is also possible to invoke <b>systemd-coredump</b> with <b>--backtrace</b> option. In this case, <b>systemd-coredump</b> expects a journal entry in the journal <b>Journal Export Format</b>[2] on standard input. The entry should contain a <i>MESSAGE=</i> field and any additional metadata fields the caller deems reasonable. <b>systemd-coredump</b> will append additional metadata fields in the same way it does for core dumps received from the kernel. In this mode, no core dump is stored in the journal.</p> <h3>Core dumps in Containers/Namespaces</h3>
<p>The systemd-coredump@.service service will automatically attempt to extract a stacktrace from a process as it crashes. For this stacktrace symbols will be resolved based on debug information embedded in the crashing ELF image, or equivalent debug information separately available on the host OS. For processes that crash inside of local containers or other mount namespace-based sandboxes, this auxiliary debug information is typically not available on the host (simply because containers typically run different software versions than the host). systemd-coredump provides two mechanisms to address this:</p>

<p>1.For full-OS containers running systemd inside it is a good idea to enable <i>CoredumpReceive=</i> on the unit (see <b><a href="/docs/linux/man/5-systemd-resource-control/">systemd.resource-control</a></b>(5)), which ensures that coredumps of a container are attempted to be forwarded to systemd-coredump@.service running inside the container, i.e the container gets to process and store its own core dumps. Note that <b><a href="/docs/linux/man/1-systemd-nspawn/">systemd-nspawn</a></b>(1) defaults to this mode if invoked with the <b>--boot</b> switch. This mode of operation is generally recommended for security reasons: the security-sensitive processing of the core dump is done within the confinements of the container itself, by the container's own code, backed by the container's own storage.</p>

<p>2.Alternatively, for more restricted containers (that do not run a proper init system as PID 1) it is possible to enable processing of the core dump on the host, with access to the debug information data from the container itself. This mode of operation must be enabled via <i>EnterNamespace=</i> in <b><a href="/docs/linux/man/5-coredump-conf/">coredump.conf</a></b>(5), and defaults to off, for security reasons.</p>
<p>If both <i>CoredumpReceive=</i> is enabled on the unit of the container the core dump belongs to, and <i>EnterNamespace=</i> is enabled in the coredump.conf configuration file, the former takes precedence.</p> <h2>CONFIGURATION</h2>
<p>For programs started by <b>systemd</b>, process resource limits can be set by directive <i>LimitCORE=</i>, see <b><a href="/docs/linux/man/5-systemd-exec/">systemd.exec</a></b>(5).</p>
<p>In order to be used by the kernel to handle core dumps, <b>systemd-coredump</b> must be configured in <b><a href="/docs/linux/man/8-sysctl/">sysctl</a></b>(8) parameter <i>kernel.core_pattern</i>. The syntax of this parameter is explained in <b><a href="/docs/linux/man/5-core/">core</a></b>(5). systemd installs the file /usr/lib/sysctl.d/50-coredump.conf which configures <i>kernel.core_pattern</i> accordingly. This file may be masked or overridden to use a different setting following normal <b><a href="/docs/linux/man/5-sysctl-d/">sysctl.d</a></b>(5) rules. If the sysctl configuration is modified, it must be updated in the kernel before it takes effect, see <b><a href="/docs/linux/man/8-sysctl/">sysctl</a></b>(8) and <b><a href="/docs/linux/man/8-systemd-sysctl/">systemd-sysctl</a></b>(8).</p>
<p>In order to be used in the <b>--backtrace</b> mode, an appropriate backtrace handler must be installed on the sender side. For example, in case of <b><a href="/docs/linux/man/1-python/">python</a></b>(1), this means a <i>sys.excepthook</i> must be installed, see <b>systemd-coredump-python</b>[3].</p>
<p>The behavior of <b>systemd-coredump</b> itself is configured through the configuration file /etc/systemd/coredump.conf and corresponding snippets /etc/systemd/coredump.conf.d/*.conf, see <b><a href="/docs/linux/man/5-coredump-conf/">coredump.conf</a></b>(5). A new instance of <b>systemd-coredump</b> is invoked upon receiving every core dump. Therefore, changes in these files will take effect the next time a core dump is received.</p>
<p>Resources used by core dump files are restricted in two ways. Parameters like maximum size of acquired core dumps and files can be set in files /etc/systemd/coredump.conf and snippets mentioned above. In addition the storage time of core dump files is restricted by <b>systemd-tmpfiles</b>, corresponding settings are by default in /usr/lib/tmpfiles.d/systemd.conf. The default is to delete core dumps after a few days; see the above file for details.</p> <h3>Disabling coredump processing</h3>
<p>To disable potentially resource-intensive processing by <b>systemd-coredump</b>, set</p>
 <pre>Storage=none
ProcessSizeMax=0</pre> <p>in <b><a href="/docs/linux/man/5-coredump-conf/">coredump.conf</a></b>(5).</p> <h2>INFORMATION ABOUT THE CRASHED PROCESS</h2>
<p><b><a href="/docs/linux/man/1-coredumpctl/">coredumpctl</a></b>(1) can be used to retrieve saved core dumps independently of their location, to display information, and to process them e.g. by passing to the GNU debugger (gdb).</p>
<p>Data stored in the journal can be also viewed with <b><a href="/docs/linux/man/1-journalctl/">journalctl</a></b>(1) as usual (or from any other process, using the <b><a href="/docs/linux/man/3-sd-journal/">sd-journal</a></b>(3) API). The relevant messages have <b>MESSAGE_ID=fc2e22bc6ee647b6b90729ab34a250b1</b>:</p>
 <pre>$ journalctl MESSAGE_ID=fc2e22bc6ee647b6b90729ab34a250b1 -o verbose
...
MESSAGE_ID=fc2e22bc6ee647b6b90729ab34a250b1
COREDUMP_PID=552351
COREDUMP_UID=1000
COREDUMP_GID=1000
COREDUMP_SIGNAL_NAME=SIGSEGV
COREDUMP_SIGNAL=11
COREDUMP_CODE=2
COREDUMP_TIMESTAMP=1614342930000000
COREDUMP_COMM=Web Content
COREDUMP_EXE=/usr/lib64/firefox/firefox
COREDUMP_USER_UNIT=app-gnome-firefox-552136.scope
COREDUMP_CMDLINE=/usr/lib64/firefox/firefox -contentproc -childID 5 -isForBrowser ...
COREDUMP_CGROUP=/user.slice/user-1000.slice/user@1000.service/app.slice/app-....scope
COREDUMP_FILENAME=/var/lib/systemd/coredump/core.Web....552351.....zst
...</pre> <p>The following fields are saved (if known) with the journal entry</p>
<p><i>COREDUMP_UID=</i>, <i>COREDUMP_PID=</i>, <i>COREDUMP_GID=</i></p>
<p>The process number (PID), owner user number (UID), and group number (GID) of the crashed process.</p><p>When the crashed process was part of a container (or in a process or user namespace in general), those are the values as seen <i>outside</i>, in the namespace where systemd-coredump is running.</p>
<p>Added in version 248.</p> <p><i>COREDUMP_BY_PIDFD=</i></p>
<p>If the crashed process was analyzed using a PIDFD provided by the kernel (requires kernel v6.16) then this field will be present and set to &quot;1&quot;. If this field is not set, then the crashed process was analyzed via a PID, which is known to be subject to race conditions.</p><p>Added in version 258.</p> <p><i>COREDUMP_TIMESTAMP=</i></p>
<p>The time of the crash as reported by the kernel (in μs since the epoch).</p><p>Added in version 248.</p> <p><i>COREDUMP_RLIMIT=</i></p>
<p>The core file size soft resource limit, see <b><a href="/docs/linux/man/2-getrlimit/">getrlimit</a></b>(2).</p><p>Added in version 248.</p> <p><i>COREDUMP_UNIT=</i>, <i>COREDUMP_SLICE=</i></p>
<p>The system unit and slice names.</p><p>When the crashed process was in container, those are the units names <i>outside</i>, in the main system manager.</p>
<p>Added in version 248.</p> <p><i>COREDUMP_CGROUP=</i></p>
<p>The primary cgroup of the unit of the crashed process.</p><p>When the crashed process was in a container, this is the full path, as seen outside of the container.</p>
<p>Added in version 248.</p> <p><i>COREDUMP_PROC_CGROUP=</i></p>
<p>Control group information in the format used in /proc/self/cgroup. On systems with the unified cgroup hierarchy, this is a single path prefixed with &quot;0::&quot;, and multiple paths prefixed with controller numbers on legacy systems.</p><p>When the crashed process was in a container, this is the full path, as seen outside of the container.</p>
<p>Added in version 248.</p> <p><i>COREDUMP_OWNER_UID=</i>, <i>COREDUMP_USER_UNIT=</i>, <i>COREDUMP_SESSION=</i></p>
<p>The numerical UID of the user owning the login session or systemd user unit of the crashed process, the user manager unit, and the session identifier. All three fields are only present for user processes.</p><p>When the crashed process was in container, those are the values <i>outside</i>, in the main system.</p>
<p>Added in version 248.</p> <p><i>COREDUMP_SIGNAL_NAME=</i>, <i>COREDUMP_SIGNAL=</i></p>
<p>The terminating signal name (with the &quot;SIG&quot; prefix [4]) and numerical value. (Both are included because signal numbers vary by architecture.)</p><p>Added in version 248.</p> <p><i>COREDUMP_CODE=</i></p>
<p>The reason why the signal was sent as a numerical value. The code is defined as field <i>si_code</i> in the <i>siginfo_t</i> structure and documented in <b><a href="/docs/linux/man/2-sigaction/">sigaction</a></b>(2).</p><p>Added in version 261.</p> <p><i>COREDUMP_CWD=</i>, <i>COREDUMP_ROOT=</i></p>
<p>The current working directory and root directory of the crashed process.</p><p>When the crashed process is in a container, those paths are relative to the root of the container's mount namespace.</p>
<p>Added in version 248.</p> <p><i>COREDUMP_DUMPABLE=</i></p>
<p>The <b>PR_GET_DUMPABLE</b> field as reported by the kernel, see <b><a href="/docs/linux/man/2-prctl/">prctl</a></b>(2).</p><p>Added in version 258.</p> <p><i>COREDUMP_OPEN_FDS=</i></p>
<p>Information about open file descriptors, in the following format:</p> <pre><i>fd</i>:<i>/path/to/file</i>
pos:     ...
flags:   ...
...
<i>fd</i>:<i>/path/to/file</i>
pos:     ...
flags:   ...
...</pre> <p>The first line contains the file descriptor number <i>fd</i> and the path, while subsequent lines show the contents of /proc/<i>pid</i>/fdinfo/<i>fd</i>.</p>
<p>Added in version 248.</p> <p><i>COREDUMP_EXE=</i></p>
<p>The destination of the /proc/<i>pid</i>/exe symlink.</p><p>When the crashed process is in a container, that path is relative to the root of the container's mount namespace.</p>
<p>Added in version 248.</p> <p><i>COREDUMP_CMDLINE=</i>, <i>COREDUMP_COMM=</i>, <i>COREDUMP_ENVIRON=</i>, <i>COREDUMP_PROC_AUXV=</i>, <i>COREDUMP_PROC_LIMITS=</i>, <i>COREDUMP_PROC_MAPS=</i>, <i>COREDUMP_PROC_MOUNTINFO=</i>, <i>COREDUMP_PROC_STATUS=</i></p>
<p>Fields that map the per-process entries in the /proc/ filesystem: /proc/<i>pid</i>/cmdline (the command line of the crashed process), /proc/<i>pid</i>/comm (the command name associated with the process), /proc/<i>pid</i>/environ (the environment block of the crashed process), /proc/<i>pid</i>/auxv (the auxiliary vector of the crashed process, see <b><a href="/docs/linux/man/3-getauxval/">getauxval</a></b>(3)), /proc/<i>pid</i>/limits (the soft and hard resource limits), /proc/<i>pid</i>/maps (memory regions visible to the process and their access permissions), /proc/<i>pid</i>/mountinfo (mount points in the process's mount namespace), /proc/<i>pid</i>/status (various metadata about the process).</p><p>See <b><a href="/docs/linux/man/5-proc/">proc</a></b>(5) for more information.</p>
<p>Added in version 248.</p> <p><i>COREDUMP_HOSTNAME=</i></p>
<p>The system hostname.</p><p>When the crashed process was in container, this is the container hostname.</p>
<p>Added in version 248.</p> <p><i>COREDUMP_CONTAINER_CMDLINE=</i></p>
<p>For processes running in a container, the command line of the process spawning the container (the first parent process with a different mount namespace).</p><p>Added in version 248.</p> <p><i>COREDUMP=</i></p>
<p>When the core is stored in the journal, the core image itself.</p><p>Added in version 248.</p> <p><i>COREDUMP_FILENAME=</i></p>
<p>When the core is stored externally, the path to the core file.</p><p>Added in version 248.</p> <p><i>COREDUMP_TRUNCATED=</i></p>
<p>Set to &quot;1&quot; when the saved coredump was truncated. (A partial core image may still be processed by some tools, though obviously not all information is available.)</p><p>Added in version 248.</p> <p><i>COREDUMP_PACKAGE_NAME=</i>, <i>COREDUMP_PACKAGE_VERSION=</i>, <i>COREDUMP_PACKAGE_JSON=</i></p>
<p>If the executable contained .package metadata ELF notes, they will be parsed and attached. The <i>package</i> and <i>version</i> of the 'main' ELF module (i.e., the executable) will be appended individually. The JSON-formatted content of all modules will be appended as a single JSON object, each with the module name as the key. For more information about this metadata format and content, see the <b>Package Metadata for Executable Files</b>[5] document.</p><p>Added in version 249.</p> <p><i>MESSAGE=</i></p>
<p>The message generated by <b>systemd-coredump</b> that includes the backtrace if it was successfully generated. When <b>systemd-coredump</b> is invoked with <b>--backtrace</b>, this field is provided by the caller.</p><p>Added in version 248.</p> <p>Various other fields exist in the journal entry, but pertain to the logging process, i.e. <b>systemd-coredump</b>, not the crashed process. See <b><a href="/docs/linux/man/7-systemd-journal-fields/">systemd.journal-fields</a></b>(7).</p>
<p>The following fields are saved (if known) with the external file listed in <i>COREDUMP_FILENAME=</i> as extended attributes:</p>
<p><i>user.coredump.pid</i>, <i>user.coredump.uid</i>, <i>user.coredump.gid</i>, <i>user.coredump.signal</i>, <i>user.coredump.timestamp</i>, <i>user.coredump.rlimit</i>, <i>user.coredump.hostname</i>, <i>user.coredump.comm</i>, <i>user.coredump.exe</i></p>
<p>Those are the same as <i>COREDUMP_PID=</i>, <i>COREDUMP_UID=</i>, <i>COREDUMP_GID=</i>, <i>COREDUMP_SIGNAL=</i>, <i>COREDUMP_TIMESTAMP=</i>, <i>COREDUMP_RLIMIT=</i>, <i>COREDUMP_HOSTNAME=</i>, <i>COREDUMP_COMM=</i>, and <i>COREDUMP_EXE=</i>, described above.</p><p>Added in version 248.</p> <p>Those can be viewed using <b><a href="/docs/linux/man/1-getfattr/">getfattr</a></b>(1). For the core file described in the journal entry shown above:</p>
 <pre>$ getfattr --absolute-names -d /var/lib/systemd/coredump/core.Web....552351.....zst
# file: /var/lib/systemd/coredump/core.Web....552351.....zst
user.coredump.pid=&quot;552351&quot;
user.coredump.uid=&quot;1000&quot;
user.coredump.gid=&quot;1000&quot;
user.coredump.signal=&quot;11&quot;
user.coredump.timestamp=&quot;1614342930000000&quot;
user.coredump.comm=&quot;Web Content&quot;
user.coredump.exe=&quot;/usr/lib64/firefox/firefox&quot;
...</pre>  <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-coredump-conf/">coredump.conf</a></b>(5), <b><a href="/docs/linux/man/1-coredumpctl/">coredumpctl</a></b>(1), <b><a href="/docs/linux/man/8-systemd-journald-service/">systemd-journald.service</a></b>(8), <b><a href="/docs/linux/man/8-systemd-tmpfiles/">systemd-tmpfiles</a></b>(8), <b><a href="/docs/linux/man/5-core/">core</a></b>(5), <b><a href="/docs/linux/man/5-sysctl-d/">sysctl.d</a></b>(5), <b><a href="/docs/linux/man/8-systemd-sysctl-service/">systemd-sysctl.service</a></b>(8), <b>systemd Coredump Handling</b>[1]</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>systemd Coredump Handling</dd>
</dl>
<p>https://systemd.io/COREDUMP</p>
<dl> 
<dt> 2.</dt> 
<dd>Journal Export Format</dd>
</dl>
<p>https://systemd.io/JOURNAL_EXPORT_FORMATS#journal-export-format</p>
<dl> 
<dt> 3.</dt> 
<dd>systemd-coredump-python</dd>
</dl>
<p>https://github.com/systemd/systemd-coredump-python</p>
<dl> 
<dt> 4.</dt> 
<dd><b><a href="/docs/linux/man/1-kill/">kill</a></b>(1) expects signal names <i>without</i> the prefix; <b><a href="/docs/linux/man/2-kill/">kill</a></b>(2) uses the prefix; all systemd tools accept signal names both with and without the prefix.</dd> 
<dt> 5.</dt> 
<dd>Package Metadata for Executable Files</dd>
</dl>
<p>https://systemd.io/PACKAGE_METADATA_FOR_EXECUTABLE_FILES/</p>
