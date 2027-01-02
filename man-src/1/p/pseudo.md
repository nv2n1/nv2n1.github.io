---
title: "pseudo(1)"
name: "pseudo"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pseudo/"
description: "pseudo – run a command in a virtual root environment"
---

<p>pseudo – run a command in a virtual root environment</p> <h2>SYNOPSIS</h2>
<p>pseudo [-dflv] [ -x flags ] [ -P prefix ] [ -rR root ] [ -t timeout ] [command]</p><p>pseudo -h</p><p>pseudo [-dflv] [ -x flags ] [ -P prefix ] [-BC] -i path</p><p>pseudo [-dflv] [ -x flags ] [ -P prefix ] [-BC] -m from -M to</p><p>pseudo [-dflv] [ -x flags ] [ -P prefix ] -S</p><p>pseudo [-dflv] [ -x flags ] [ -P prefix ] -V</p><h2>DESCRIPTION</h2>
<p>The <i>pseudo</i> utility provides a virtual root environment, hereafter referred to as the <i>pseudo environment</i>, allowing the creation of file system images and packages by users without root privileges. The pseudo environment is implemented by pushing a special library (<i>libpseudo.so</i>) into the <b>LD_PRELOAD</b> environment variable. This library intercepts a large number of common filesystem operations and some user-id related operations, and returns values that look as though the operations had been performed by a root user. This is in turn managed by a daemon program which keeps a list of virtualized file ownership and permissions; this daemon program itself is <i>pseudo</i>.</p>
<p>The <i>pseudo</i> program itself can also be used as a program launcher. The launcher is used to automatically configure a working environment, then execute processes within that environment. Alternatively, you can bypass this by setting up certain environment variables (see the <b>ENVIRONMENT</b> section below). The <i>pseudo</i> client library (<i>libpseudo.so</i>) can then start the server automatically.</p>
<p>The <i>pseudo</i> command can be invoked in one of several possible modes:</p>

<dl> 
<dt><b>-B</b></dt> 
<dd>The <b>-B</b> option causes <i>pseudo</i> to scan its database, as with the <b>-C</b> option, but instead of reporting mismatches, <i>pseudo</i> attempts to repair them. Specifically, device and inode number mismatches are corrected, and symlink or directory mismatches result in deletion of database entries.</dd> 
<dt><b>-C</b></dt> 
<dd>The <b>-C</b> option causes <i>pseudo</i> to scan its database, comparing against the filesystem, and reporting likely errors. This may be unreliable when the server is actively running.</dd> 
<dt><b>-h</b></dt> 
<dd>The <b>-h</b> option causes <i>pseudo</i> to print a usage message and exit.</dd> 
<dt><b>-i</b></dt> 
<dd>The <b>-i</b> option causes <i>pseudo</i> to attempt to correct device number mismatches by checking inodes; if <i>path</i> has the same inode number as recorded in the database, but a different device number, all instances of the device number recorded in the database are updated to the device number in the live filesystem for <i>path</i>. This is intended to handle the mismatches that can occur when remounting an NFS filesystem. The <b>-i</b> option implies the <b>-C</b> option. You can also specify the <b>-B</b> option to request that the database be rebuilt.</dd> 
<dt><b>-m</b></dt> 
<dd>The <b>-m</b> and <b>-M</b> options cause <i>pseudo</i> to rename files, replacing the string <i>from</i> with the string <i>to.</i> The <b>-m</b> option pair implies the <b>-C</b> option. You can also specify the <b>-B</b> option to request that the database be rebuilt.</dd> 
<dt><b>-V</b></dt> 
<dd>The <b>-V</b> option causes <i>pseudo</i> to print configuration information and exit immediately.</dd> 
<dt><b>-S</b></dt> 
<dd>The <b>-S</b> option causes <i>pseudo</i> to try to find an existing server, and if it finds one, instructs that server to shut down as soon as all clients are detached from it. Note that the server will not shut down while clients are connected to it; in this case, <i>pseudo</i> will print a list of the remaining client PIDs.</dd> 
<dt><b>-d</b></dt> 
<dd>The <b>-d</b> option causes pseudo to immediately detach and run in the background as a daemon. This is rarely useful except for debugging.</dd>
</dl>
<p>Finally, invoked without any of these options, <i>pseudo</i> sets up an emulated root environment, then invokes <i>command</i> if it was provided, otherwise a shell (using the <b>SHELL</b> environment variable if it is set, or <i>/bin/sh</i> otherwise).</p>
<p>The following options modify the behavior of <i>pseudo</i>:</p>

<dl> 
<dt><b>-d </b><i>(daemonize)</i></dt> 
<dd>Run as a daemon; <i>pseudo</i> detaches from the calling environment and runs as a daemon. The command returns successfully if this appears to have succeeded, otherwise it produces an error message and returns a failure status.  </dd> 
<dt><b>-f </b><i>(foreground)</i></dt> 
<dd>Run in the foreground; <i>pseudo</i> runs as a server, and does not try to start other commands. This mode is useful for debugging.  </dd> 
<dt><b>-l </b><i>(log)</i></dt> 
<dd>Enable logging. The <i>pseudo</i> daemon will log every filesystem transaction in the log database.  </dd> 
<dt><b>-r </b><i>root</i></dt> 
 
<dt><b>-R </b><i>root</i></dt> 
<dd>Set the <b>PSEUDO_CHROOT</b> environment variable, running as though the program had called <i><a href="/docs/linux/man/2-chroot/">chroot</a>(2)</i> on the specified path. With <b>-r</b>, this implies changing the working directory to the specified directory; with <b>-R</b>, it does not.  </dd> 
<dt><b>-t timeout</b></dt> 
<dd>Set the timeout of the <i>pseudo</i> daemon, in seconds. The default is currently 30 seconds. After this long with no attached clients, the <i>pseudo</i> daemon shuts down automatically. The server never shuts down while it has attached clients. Note that this does not prevent continued use; new clients can restart the daemon if they need it.  </dd> 
<dt><b>-v </b><i>(verbose)</i></dt> 
<dd>Increase the verbosity of the <i>pseudo</i> daemon, and the client library for any programs started by this invocation of <i>pseudo</i>. This is equivalent to the numeric form of the <b>PSEUDO_DEBUG</b> environment variable; multiple <b>-v</b> options increase the debugging level.  </dd> 
<dt><b>-x </b><i>(debug)</i></dt> 
<dd>Set specific debugging flags (the <i>pseudo</i> utility's help message lists them). This is equivalent to the string form of the <b>PSEUDO_DEBUG</b> environment variable.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>The two most common usages of <i>pseudo</i> are using it to run specific commands, and setting up an environment manually for running various other commands.</p>
<p>For the first case, the usage is reasonably simple:</p>

<p>$ <i>/path/to/pseudo</i> <br/> # <i>commands which require root privileges</i></p>
<p>You may have to use the <b>-P</b><i>prefix</i> option to tell <i>pseudo</i> where to look for its database and server. If you specify a full path, <i>pseudo</i> assumes that <b>PSEUDO_PREFIX</b> should be the path to the directory containing the <i>pseudo</i> program, or to the <i>/bin</i> directory containing the <i>pseudo</i> program.</p>
<p>The other way to use <i>pseudo</i> is by setting up an environment. This is suitable for use in <i>Makefiles</i> or similar environments, where you want to run a series of commands in the <i>pseudo</i> environment, but not to keep invoking the <i>pseudo</i> command. To do this, set up the <b>PSEUDO_PREFIX</b>, <b>LD_PRELOAD</b>, and LD_LIBRARY_PATH environment variables, then run programs normally. You do not need to separately invoke the <i>pseudo</i> daemon; the client library starts it as needed.</p>
<p>If you have moved a directory which <i>pseudo</i> was tracking, you may be able to get the database reattached using the <b>-m</b> option. A typical usage might be:</p>

<p>$ <i>/path/to/pseudo</i> <b>-B -m</b> <i>oldpath</i> <b>-M</b> <i>newpath</i></p>
<p>This requests that <i>pseudo</i> replace the string <i>oldpath</i> with the string <i>newpath</i> at the beginnings of filenames, then regenerate the database, correcting any device/inode numbers.</p>
 <h2>DIAGNOSTICS</h2>
<p>Depending on invocation, diagnostic messages usually go either to standard error or to the file <b>PSEUDO_PREFIX</b> <i>/var/pseudo/pseudo.log</i>. By default, <i>pseudo</i> daemon messages go into the log file, but messages generated by the client code go to standard error. These can be changed using the <b>PSEUDO_DEBUG_FILE</b> environment variable, documented in <b>ENVIRONMENT</b>. At the default logging level, only critical messages are displayed. If you have raised the logging level (using the <i>-v</i> option or the <b>PSEUDO_DEBUG</b> environment variable), additional messages are displayed. Levels higher than 2 are very unlikely to be useful outside of <i>pseudo</i> development.</p>
<p>Diagnostic messages seen by default are those which are believed to indicate either a serious internal flaw in <i>pseudo</i> or a completely unexpected failure from the underlying operating system. In normal use, you should see no diagnostic messages.</p>
 <h2>ENVIRONMENT</h2>
<p>The most significant environment variables for <i>pseudo</i> are <b>LD_PRELOAD</b> and <b>LD_LIBRARY_PATH</b>. However, these variables have no special meaning to <i>pseudo</i>; rather, they are used in the standard way to manipulate the dynamic linker into loading the <i>libpseudo</i> library so that it can intercept calls into the underlying C library.</p>
<p>The following environment variables are used directly by <i>pseudo</i>:</p>

<dl> 
<dt><b>PSEUDO_BINDIR</b></dt> 
<dd>This directory holds the path to the <i>pseudo</i> binary; by default, it is the <i>bin</i> directory under <b>PSEUDO_PREFIX.</b></dd> 
<dt><b>PSEUDO_CHROOT</b></dt> 
<dd>This variable holds the current emulated <i><a href="/docs/linux/man/2-chroot/">chroot</a>(2)</i> path. Paths that are relative to this are treated as though they were instead relative to the filesystem root.</dd> 
<dt><b>PSEUDO_DEBUG</b></dt> 
<dd>This variable holds either a numeric &quot;debug level&quot; for <i>pseudo</i> to run at, or a set of specific debugging flags, generally letters. Use <b>pseudo -h</b> to see the available flags. In general, this is useful only for debugging <i>pseudo</i> itself.</dd> 
<dt><b>PSEUDO_DEBUG_FILE</b></dt> 
<dd>The name of a file to use for debugging messages from the pseudo client; the default is to log to standard error. If the string contains a single <b>%s</b>, that string is replaced with the short program name, and if it contains a single <b>%d</b>, that string is replaced with the process ID. Other format specifiers (other than '%%') are not allowed. By default, the <i>pseudo</i> server logs to the file <i>pseudo.log</i> in the <i>var/pseudo</i> directory, while clients log to standard error.</dd> 
<dt><b>PSEUDO_DISABLED</b></dt> 
<dd>If this variable is set to a value that doesn't look like f, F, n, N, s, S, or a numeric zero, the <i>pseudo</i> client library does not modify the behavior of called functions, though it continues to intercept them and block signals while processing them. This variable is reevaluated on every call to <i><a href="/docs/linux/man/2-fork/">fork</a>(2)</i>, <i><a href="/docs/linux/man/2-clone/">clone</a>(2)</i> or related functions. If the value starts with a lowercase or uppercase <i>s</i> , the pseudo client disables all server spawning and communications, but still operates locally. This means that no filesystem mode or permissions changes are actually recorded or reported, but functions like <i>chown()</i> will still report success, even though nothing happens. This function is intended for debugging of issues which are complicated by the server's involvement.</dd> 
<dt><b>PSEUDO_ALLOW_FSYNC</b></dt> 
<dd>If this variable is set, pseudo will allow <i>fsync()</i> and related system calls, even it was configured with the <i>--enable-force-async</i> option. Otherwise, that option results in all such calls being discarded silently, even when <b>PSEUDO_DISABLED</b> is set. The value specified doesn't matter.</dd> 
<dt><b>PSEUDO_ENOSYS_ABORT</b></dt> 
<dd>If this variable is set, the <i>pseudo</i> client library calls <i>abort()</i> rather than setting <i>errno</i> to <b>ENOSYS</b> in the event of a call to a missing underlying function. This variable has no function outside of debugging <i>pseudo</i> itself.</dd> 
<dt><b>PSEUDO_LIBDIR</b></dt> 
<dd>This directory holds the path to the <i>pseudo</i> shared libraries; by default, it is the <i>lib</i> directory under <b>PSEUDO_PREFIX</b>. (On 64-bit hosts, <i>lib64</i> is also used.)</dd> 
<dt><b>PSEUDO_LOCALSTATEDIR</b></dt> 
<dd>This directory holds the <i>pseudo</i> database files and log files; by default, it is the <i>var/pseudo</i> directory under <b>PSEUDO_PREFIX</b>.</dd> 
<dt><b>PSEUDO_NOSYMLINKEXP</b></dt> 
<dd>By default, when chrooted, <i>pseudo</i> prepends the chroot directory to the paths used for absolute symlinks; this behavior ensures that opening symlinks produces expected results in most cases. In some cases you may want to suppress this. If this variable is unset, or set to any value other than 0, <i>pseudo</i> expands symlink paths like this. If this variable is set to 0, the behavior is disabled.</dd> 
<dt><b>PSEUDO_OPTS</b></dt> 
<dd>This variable holds options to be passed to any new <i>pseudo</i> servers started. Typically, when <i>pseudo</i> is used as a launcher, this will be set automatically; however, you can also use it to pass options when using <b>LD_PRELOAD</b> to manually run things in the <i>pseudo</i> environment.</dd> 
<dt><b>PSEUDO_PASSWD</b></dt> 
<dd>This variable holds the path to a directory containing password and group files to use for emulation of various password and group routines. It should be the path to a directory containing the <i>etc</i> directory containing files named <i>passwd</i> and <i>group</i>. When <i>pseudo</i> is emulating a <i>chroot</i> environment, the chroot directory is used by preference. The parallelism between these cases is why this variable points at the parent directory of <i>etc</i> rather than the directory containing the files. If there is no <i>chroot</i> environment, and this variable is also unset, <i>pseudo</i> falls back to a directory specified at configure time, with the default being the root directory. This is controlled by the <b>PSEUDO_PASSWD_FALLBACK</b> definition.</dd> 
<dt><b>PSEUDO_PREFIX</b></dt> 
<dd>If set, the variable <b>PSEUDO_PREFIX</b> is used to determine the path to use to find the <i>pseudo</i> server, in <b>PSEUDO_PREFIX</b>/bin, and the <i>pseudo</i> data files, in <b>PSEUDO_PREFIX</b>/var/pseudo. This variable is automatically set by the <i>pseudo</i> program when it is used as a launcher.</dd> 
<dt><b>PSEUDO_PROFILE_PATH</b></dt> 
<dd>If <i>pseudo</i> was configured with profiling enabled, specifies a path in which to write client profiling information for use with the <i>pseudo_profile</i> utility (not built by default).</dd> 
<dt><b>PSEUDO_TAG</b></dt> 
<dd>If this variable is set in a client's environment, its value is communicated to the server at the beginning of each client session, and recorded in the log database if any logging occurs related to a specific client. Note that different clients may have different tags associated with them; the tag value is per-client, not per-server.</dd> 
<dt><b>PSEUDO_UIDS</b>, <b>PSEUDO_GIDS</b></dt> 
<dd>These variables are used internally to pass information about the current emulated user and group identity from one process to another.</dd> 
<dt><b>PSEUDO_UNLOAD</b></dt> 
<dd>This variable is reevaluated on every call to <i><a href="/docs/linux/man/2-fork/">fork</a>(2)</i>, <a href="/docs/linux/man/3-exec/">exec</a>(3) or related functions. If the variable exists libpseudo.so will be removed from <b>LD_PRELOAD</b> and <b>PSEUDO_DISABLED</b> behavior will also be triggered. For processes that simply <i><a href="/docs/linux/man/2-fork/">fork</a>(2),</i> the behavior will be the same as if <b>PSEUDO_DISABLED</b> was set. For new processes, after a call to <i><a href="/docs/linux/man/3-exec/">exec</a>(3) or <a href="/docs/linux/man/3-system/">system</a>(3)</i> pseudo will not be loaded in the new process.</dd> 
<dt><b>SHELL</b></dt> 
<dd>If set, this will be used when <i>pseudo</i> is invoked without either a command or one of the options which directs it to do something other than run a command. Otherwise, <i>pseudo</i> defaults to <i>/bin/sh .</i></dd>
</dl> <h2>BUGS</h2>
<p>The <i>pseudo</i> database is not particularly robust in the face of whole directory trees being moved, or changes in the underlying device and inode numbers. It has a reasonable chance of recovering if only the path or the device numbers have changed, but it is not particularly designed to address this. A future release is expected to have improved resilience in these cases.</p>
<p>The filesystem on which <i>pseudo</i> keeps its database and files must at a minimum support UNIX domain sockets and reasonable file locking semantics. Note that <i>pseudo</i> relies on <i><a href="/docs/linux/man/2-flock/">flock</a>(2)</i> locking semantics; a lock has to persist into a child process. This should probably eventually be fixed.</p>
<p>The <i>pseudo</i> client library is probably thread-safe, but has not been adequately tested or debugged in that context.</p>
<p>Filesystem performance is noticably worse under <i>pseudo</i> than it is otherwise. This is probably because nearly every operation (other than reads and writes) involves at least one round-trip network communication with the server, and probably some kind of database activity.</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-fakeroot/">fakeroot</a>(1), <a href="/docs/linux/man/8-ld-so/">ld.so</a>(8), pseudolog(1), <a href="/docs/linux/man/1-sqlite3/">sqlite3</a>(1)</p> <h2>FURTHER READING</h2>
<p>Documentation of the internals of <i>pseudo</i> may be found in the <i>doc</i> subdirectory of the pseudo source tree.</p>
