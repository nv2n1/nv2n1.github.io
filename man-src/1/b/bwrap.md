---

title: "bwrap(1)"
name: "bwrap"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bwrap/"
description: "bwrap – container setup utility"
---

<p>bwrap – container setup utility</p> <h2>SYNOPSIS</h2>
<pre><code>bwrap [OPTION...] [COMMAND]</code></pre><h2>DESCRIPTION</h2>
<p><b>bwrap</b> is an unprivileged low-level sandboxing tool. You are unlikely to use it directly from the commandline, although that is possible.</p>
<p>It works by creating a new, completely empty, filesystem namespace where the root is on a tmpfs that is invisible from the host, and which will be automatically cleaned up when the last process exits. You can then use commandline options to construct the root filesystem and process environment for the command to run in the namespace.</p>
<p>By default, <b>bwrap</b> creates a new mount namespace for the sandbox. Optionally it also sets up new user, ipc, pid, network and uts namespaces (but note the user namespace is required if bwrap is not run as root). The application in the sandbox can be made to run with a different UID and GID.</p>
<p>If needed (e.g. when using a PID namespace) <b>bwrap</b> is running a minimal pid 1 process in the sandbox that is responsible for reaping zombies. It also detects when the initial application process (pid 2) dies and reports its exit status back to the original spawner. The pid 1 process exits to clean up the sandbox when there are no other processes in the sandbox left.</p> <h2>OPTIONS</h2>
<p>When options are used multiple times, the last option wins, unless otherwise specified.</p>
<p>General options:</p>
<p><b>--help</b></p>
<p>Print help and exit</p>
<p><b>--version</b></p>
<p>Print version</p>
<p><b>--args </b><b>FD</b></p>
<p>Parse nul-separated arguments from the given file descriptor. This option can be used multiple times to parse options from multiple sources.</p>
<p><b>--argv0 </b><b>VALUE</b></p>
<p>Set argv[0] to the value VALUE before running the program</p>
<p><b>--level-prefix</b></p>
<p>Prefix each line of diagnostic output with a numeric severity level enclosed in angle brackets. The severity levels used are based on the constants used by <b><a href="/docs/linux/man/3-syslog/">syslog</a></b>(3): for example, &lt;4&gt; indicates a warning, because LOG_WARNING has numeric value 4. Numbers smaller than 4 indicate fatal errors, and numbers larger than 4 indicate informational messages. These prefixes can be parsed by tools compatible with logger --prio-prefix (see <b><a href="/docs/linux/man/1-logger/">logger</a></b>(1)) or systemd-cat --level-prefix=1 (see <b><a href="/docs/linux/man/1-systemd-cat/">systemd-cat</a></b>(1)).</p>
<p>Options related to kernel namespaces:</p>
<p><b>--unshare-user</b></p>
<p>Create a new user namespace</p>
<p><b>--unshare-user-try</b></p>
<p>Create a new user namespace if possible else skip it</p>
<p><b>--unshare-ipc</b></p>
<p>Create a new ipc namespace</p>
<p><b>--unshare-pid</b></p>
<p>Create a new pid namespace</p>
<p><b>--unshare-net</b></p>
<p>Create a new network namespace</p>
<p><b>--unshare-uts</b></p>
<p>Create a new uts namespace</p>
<p><b>--unshare-cgroup</b></p>
<p>Create a new cgroup namespace</p>
<p><b>--unshare-cgroup-try</b></p>
<p>Create a new cgroup namespace if possible else skip it</p>
<p><b>--unshare-all</b></p>
<p>Unshare all possible namespaces. Currently equivalent with: <b>--unshare-user-try</b> <b>--unshare-ipc</b> <b>--unshare-pid</b> <b>--unshare-net</b> <b>--unshare-uts</b> <b>--unshare-cgroup-try</b></p>
<p><b>--share-net</b></p>
<p>Retain the network namespace, overriding an earlier <b>--unshare-all</b> or <b>--unshare-net</b></p>
<p><b>--userns </b><b>FD</b></p>
<p>Use an existing user namespace instead of creating a new one. The namespace must fulfil the permission requirements for setns(), which generally means that it must be a descendant of the currently active user namespace, owned by the same user.</p>
<p><b>--userns2 </b><b>FD</b></p>
<p>After setting up the new namespace, switch into the specified namespace. For this to work the specified namespace must be a descendant of the user namespace used for the setup, so this is only useful in combination with --userns.</p><p>This is useful because sometimes bubblewrap itself creates nested user namespaces (to work around some kernel issues) and --userns2 can be used to enter these.</p> <p><b>--disable-userns</b></p>
<p>Prevent the process in the sandbox from creating further user namespaces, so that it cannot rearrange the filesystem namespace or do other more complex namespace modification. This is currently implemented by setting the user.max_user_namespaces sysctl to 1, and then entering a nested user namespace which is unable to raise that limit in the outer namespace. This option requires <b>--unshare-user</b>.</p>
<p><b>--assert-userns-disabled</b></p>
<p>Confirm that the process in the sandbox has been prevented from creating further user namespaces, but without taking any particular action to prevent that. For example, this can be combined with <b>--userns</b> to check that the given user namespace has already been set up to prevent the creation of further user namespaces.</p>
<p><b>--pidns </b><b>FD</b></p>
<p>Use an existing pid namespace instead of creating one. This is often used with --userns, because the pid namespace must be owned by the same user namespace that bwrap uses.</p><p>Note that this can be combined with --unshare-pid, and in that case it means that the sandbox will be in its own pid namespace, which is a child of the passed in one.</p> <p><b>--uid </b><b>UID</b></p>
<p>Use a custom user id in the sandbox (requires <b>--unshare-user</b>)</p>
<p><b>--gid </b><b>GID</b></p>
<p>Use a custom group id in the sandbox (requires <b>--unshare-user</b>)</p>
<p><b>--hostname </b><b>HOSTNAME</b></p>
<p>Use a custom hostname in the sandbox (requires <b>--unshare-uts</b>)</p>
<p>Options about environment setup:</p>
<p><b>--chdir </b><b>DIR</b></p>
<p>Change directory to DIR</p>
<p><b>--setenv </b><b>VAR</b><b> </b><b>VALUE</b></p>
<p>Set an environment variable</p>
<p><b>--unsetenv </b><b>VAR</b></p>
<p>Unset an environment variable</p>
<p><b>--clearenv</b></p>
<p>Unset all environment variables, except for <b>PWD</b> and any that are subsequently set by <b>--setenv</b></p>
<p>Options for monitoring the sandbox from the outside:</p>
<p><b>--lock-file </b><b>DEST</b></p>
<p>Take a lock on DEST while the sandbox is running. This option can be used multiple times to take locks on multiple files.</p>
<p><b>--sync-fd </b><b>FD</b></p>
<p>Keep this file descriptor open while the sandbox is running</p>
<p>Filesystem related options. These are all operations that modify the filesystem directly, or mounts stuff in the filesystem. These are applied in the order they are given as arguments.</p>
<p>Any missing parent directories that are required to create a specified destination are automatically created as needed. Their permissions are normally set to 0755 (rwxr-xr-x). However, if a <b>--perms</b> option is in effect, and it sets the permissions for group or other to zero, then newly-created parent directories will also have their corresponding permission set to zero. <b>--size</b> modifies the size of the created mount when preceding a <b>--tmpfs</b> action; <b>--perms</b> and <b>--size</b> can be combined.</p>
<p><b>--perms </b><b>OCTAL</b></p>
<p>This option does nothing on its own, and must be followed by one of the options that it affects. It sets the permissions for the next operation to OCTAL. Subsequent operations are not affected: for example, --perms 0700 --tmpfs /a --tmpfs /b will mount /a with permissions 0700, then return to the default permissions for /b. Note that <b>--perms</b> and <b>--size</b> can be combined: --perms 0700 --size 10485760 --tmpfs /s will apply permissions as well as a maximum size to the created tmpfs.</p>
<p><b>--size </b><b>BYTES</b></p>
<p>This option does nothing on its own, and must be followed by --tmpfs. It sets the size in bytes for the next tmpfs. For example, --size 10485760 --tmpfs /tmp will create a tmpfs at /tmp of size 10MiB. Subsequent operations are not affected: for example, --size 10485760 --tmpfs /a --tmpfs /b will mount /a with size 10MiB, then return to the default size for /b. Note that <b>--perms</b> and <b>--size</b> can be combined: --size 10485760 --perms 0700 --tmpfs /s will apply permissions as well as a maximum size to the created tmpfs.</p>
<p><b>--bind </b><b>SRC</b><b> </b><b>DEST</b></p>
<p>Bind mount the host path SRC on DEST</p>
<p><b>--bind-try </b><b>SRC</b><b> </b><b>DEST</b></p>
<p>Equal to <b>--bind</b> but ignores non-existent SRC</p>
<p><b>--dev-bind </b><b>SRC</b><b> </b><b>DEST</b></p>
<p>Bind mount the host path SRC on DEST, allowing device access</p>
<p><b>--dev-bind-try </b><b>SRC</b><b> </b><b>DEST</b></p>
<p>Equal to <b>--dev-bind</b> but ignores non-existent SRC</p>
<p><b>--ro-bind </b><b>SRC</b><b> </b><b>DEST</b></p>
<p>Bind mount the host path SRC readonly on DEST</p>
<p><b>--ro-bind-try </b><b>SRC</b><b> </b><b>DEST</b></p>
<p>Equal to <b>--ro-bind</b> but ignores non-existent SRC</p>
<p><b>--remount-ro </b><b>DEST</b></p>
<p>Remount the path DEST as readonly. It works only on the specified mount point, without changing any other mount point under the specified path</p>
<p><b>--overlay-src </b><b>SRC</b></p>
<p>This option does nothing on its own, and must be followed by one of the other overlay options. It specifies a host path from which files should be read if they aren't present in a higher layer.</p><p>This option can be used multiple times to provide multiple sources. The sources are overlaid in the order given, with the first source on the command line at the bottom of the stack: if a given path to be read exists in more than one source, the file is read from the last such source specified.</p>
<p>(For readers familiar with overlayfs, note that this is the reverse of the order used by the kernel's lowerdir mount option.)</p> <p><b>--overlay </b><b>RWSRC</b><b> </b><b>WORKDIR</b><b> </b><b>DEST</b></p>

<p><b>--tmp-overlay </b><b>DEST</b></p>

<p><b>--ro-overlay </b><b>DEST</b></p>
<p>Use overlayfs to mount the host paths specified by RWSRC and all immediately preceding <b>--overlay-src</b> on DEST. DEST will contain the union of all the files in all the layers.</p><p>With --overlay all writes will go to RWSRC. Reads will come preferentially from RWSRC, and then from any <b>--overlay-src</b> paths. WORKDIR must be an empty directory on the same filesystem as RWSRC, and is used internally by the kernel.</p>
<p>With --tmp-overlay all writes will go to the tmpfs that hosts the sandbox root, in a location not accessible from either the host or the child process. Writes will therefore not be persisted across multiple runs.</p>
<p>With --ro-overlay the filesystem will be mounted read-only. This option requires at least two <b>--overlay-src</b> to precede it.</p>
<p>Using --ro-overlay or providing more than one <b>--overlay-src</b> requires a Linux kernel version of 4.0 or later.</p>
<p>Due to limitations of overlayfs, no host directory given via --overlay-src or --overlay may be an ancestor of another, after resolving symlinks. Depending on version, the Linux kernel may or may not enforce this, but if not then overlayfs's behavior is undefined.</p>
<p>For more information see the Overlay Filesystem documentation in the Linux kernel at https://www.kernel.org/doc/Documentation/filesystems/overlayfs.txt</p> <p><b>--proc </b><b>DEST</b></p>
<p>Mount procfs on DEST</p>
<p><b>--dev </b><b>DEST</b></p>
<p>Mount new devtmpfs on DEST</p>
<p><b>--tmpfs </b><b>DEST</b></p>
<p>Mount new tmpfs on DEST. If the previous option was <b>--perms</b>, it sets the mode of the tmpfs. Otherwise, the tmpfs has mode 0755. If the previous option was <b>--size</b>, it sets the size in bytes of the tmpfs. Otherwise, the tmpfs has the default size.</p>
<p><b>--mqueue </b><b>DEST</b></p>
<p>Mount new mqueue on DEST</p>
<p><b>--dir </b><b>DEST</b></p>
<p>Create a directory at DEST. If the directory already exists, its permissions are unmodified, ignoring <b>--perms</b> (use <b>--chmod</b> if the permissions of an existing directory need to be changed). If the directory is newly created and the previous option was <b>--perms</b>, it sets the mode of the directory. Otherwise, newly-created directories have mode 0755.</p>
<p><b>--file </b><b>FD</b><b> </b><b>DEST</b></p>
<p>Copy from the file descriptor FD to DEST. If the previous option was <b>--perms</b>, it sets the mode of the new file. Otherwise, the file has mode 0666 (note that this is not the same as <b>--bind-data</b>).</p>
<p><b>--bind-data </b><b>FD</b><b> </b><b>DEST</b></p>
<p>Copy from the file descriptor FD to a file which is bind-mounted on DEST. If the previous option was <b>--perms</b>, it sets the mode of the new file. Otherwise, the file has mode 0600 (note that this is not the same as <b>--file</b>).</p>
<p><b>--ro-bind-data </b><b>FD</b><b> </b><b>DEST</b></p>
<p>Copy from the file descriptor FD to a file which is bind-mounted read-only on DEST. If the previous option was <b>--perms</b>, it sets the mode of the new file. Otherwise, the file has mode 0600 (note that this is not the same as <b>--file</b>).</p>
<p><b>--symlink </b><b>SRC</b><b> </b><b>DEST</b></p>
<p>Create a symlink at DEST with target SRC.</p><p>Since version 0.9.0, it is not considered to be an error if DEST already exists as a symbolic link and its target is exactly SRC.</p>
<p>Before version 0.9.0, if DEST already existed, this would be treated as an error (even if its target was identical to SRC).</p> <p><b>--chmod </b><b>OCTAL</b><b> </b><b>PATH</b></p>
<p>Set the permissions of PATH, which must already exist, to OCTAL.</p>
<p>Lockdown options:</p>
<p><b>--seccomp </b><b>FD</b></p>
<p>Load and use seccomp rules from FD. The rules need to be in the form of a compiled cBPF program, as generated by seccomp_export_bpf. If this option is given more than once, only the last one is used. Use <b>--add-seccomp-fd</b> if multiple seccomp programs are needed.</p>
<p><b>--add-seccomp-fd </b><b>FD</b></p>
<p>Load and use seccomp rules from FD. The rules need to be in the form of a compiled cBPF program, as generated by seccomp_export_bpf. This option can be repeated, in which case all the seccomp programs will be loaded in the order given (note that the kernel will evaluate them in reverse order, so the last program on the bwrap command-line is evaluated first). All of them, except possibly the last, must allow use of the PR_SET_SECCOMP prctl. This option cannot be combined with <b>--seccomp</b>.</p>
<p><b>--exec-label </b><b>LABEL</b></p>
<p>Exec Label from the sandbox. On an SELinux system you can specify the SELinux context for the sandbox process(s).</p>
<p><b>--file-label </b><b>LABEL</b></p>
<p>File label for temporary sandbox content. On an SELinux system you can specify the SELinux context for the sandbox content.</p>
<p><b>--block-fd </b><b>FD</b></p>
<p>Block the sandbox on reading from FD until some data is available.</p>
<p><b>--userns-block-fd </b><b>FD</b></p>
<p>Do not initialize the user namespace but wait on FD until it is ready. This allow external processes (like newuidmap/newgidmap) to setup the user namespace before it is used by the sandbox process.</p>
<p><b>--info-fd </b><b>FD</b></p>
<p>Write information in JSON format about the sandbox to FD.</p>
<p><b>--json-status-fd </b><b>FD</b></p>
<p>Multiple JSON documents are written to FD, one per line (<b>&quot;JSON lines&quot; format</b>[1]). Each line is a single JSON object. After <b>bwrap</b> has started the child process inside the sandbox, it writes an object with a child-pid member to the <b>--json-status-fd</b> (this duplicates the older <b>--info-fd</b>). The corresponding value is the process ID of the child process in the pid namespace from which <b>bwrap</b> was run. If available, the namespace IDs are also included in the object with the child-pid; again, this duplicates the older <b>--info-fd</b>. When the child process inside the sandbox exits, <b>bwrap</b> writes an object with an exit-code member, and then closes the <b>--json-status-fd</b>. The value corresponding to exit-code is the exit status of the child, in the usual shell encoding (n if it exited normally with status n, or 128+n if it was killed by signal n). Other members may be added to those objects in future versions of <b>bwrap</b>, and other JSON objects may be added before or after the current objects, so readers must ignore members and objects that they do not understand.</p>
<p><b>--new-session</b></p>
<p>Create a new terminal session for the sandbox (calls setsid()). This disconnects the sandbox from the controlling terminal which means the sandbox can't for instance inject input into the terminal.</p><p>Note: In a general sandbox, if you don't use --new-session, it is recommended to use seccomp to disallow the TIOCSTI ioctl, otherwise the application can feed keyboard input to the terminal which can e.g. lead to out-of-sandbox command execution (see CVE-2017-5226).</p> <p><b>--die-with-parent</b></p>
<p>Ensures child process (COMMAND) dies when bwrap's parent dies. Kills (SIGKILL) all bwrap sandbox processes in sequence from parent to child including COMMAND process when bwrap or bwrap's parent dies. See prctl, PR_SET_PDEATHSIG.</p>
<p><b>--as-pid-1</b></p>
<p>Do not create a process with PID=1 in the sandbox to reap child processes.</p>
<p><b>--cap-add </b><b>CAP</b></p>
<p>Add the specified capability CAP, e.g. CAP_DAC_READ_SEARCH, when running as privileged user. It accepts the special value ALL to add all the permitted caps.</p>
<p><b>--cap-drop </b><b>CAP</b></p>
<p>Drop the specified capability when running as privileged user. It accepts the special value ALL to drop all the caps. By default no caps are left in the sandboxed process. The <b>--cap-add</b> and <b>--cap-drop</b> options are processed in the order they are specified on the command line. Please be careful to the order they are specified.</p>
<p><b>--not-a-security-boundary</b></p>
<p>Declare that this invocation of <b>bwrap</b> is not intended to create a security boundary between the sandbox and the host system. When this option is given, certain non-fatal sandbox setup failures (such as a subdirectory remount failing because an automounter did not respond in time) will produce a warning and will be skipped, rather than causing <b>bwrap</b> to exit with an error. In future releases of bubblewrap the effect of this option might be extended to make other sandbox setup operations non-fatal</p><p>This option is intended for callers such as xdg-dbus-proxy or Steam that use <b>bwrap</b> to adjust the filesystem layout for a process, but do not rely on it to create a security boundary.</p>
<p>Other operations that are fundamental to establishing the sandbox (creating namespaces, <b>pivot_root</b>, dropping capabilities) will still cause a hard failure regardless of this option.</p> <h2>ENVIRONMENT</h2>
<p><b>HOME</b></p>
<p>Used as the cwd in the sandbox if <b>--chdir</b> has not been explicitly specified and the current cwd is not present inside the sandbox. The <b>--setenv</b> option can be used to override the value that is used here.</p> <h2>EXIT STATUS</h2>
<p>The <b>bwrap</b> command returns the exit status of the initial application process (pid 2 in the sandbox).</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>&quot;JSON lines&quot; format</dd>
</dl>
<p>https://jsonlines.org/</p>
