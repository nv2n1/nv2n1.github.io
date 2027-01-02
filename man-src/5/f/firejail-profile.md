---
title: "firejail-profile(5)"
name: "firejail-profile"
section: "5"
letter: "f"
url: "/docs/linux/man/5-firejail-profile/"
description: "profile – Security profile file syntax, and information about building new application profiles."
---

<p>profile – Security profile file syntax, and information about building new application profiles.</p>
 <h2>SYNOPSIS</h2>
<p>Using a specific profile:</p><dl> 
<dt><b>firejail --profile=filename.profile</b></dt> 
<dd> <p>Example: <br/> $ firejail --appimage --profile=/etc/firejail/kdenlive.profile kdenlive.appimage</p>  </dd> 
<dt><b>firejail --profile=profile_name</b></dt> 
<dd> <p>Example: <br/> $ firejail --appimage --profile=kdenlive kdenlive.appimage</p>  </dd>
</dl><p>Building a profile manually:</p><p>Start with the template in /usr/share/doc/firejail/profile.template and modify it in a text editor. To integrate the program in your desktop environment copy the profile file in ~/.config/firejail directory and run "sudo firecfg".</p><p>Aliases and redirections:</p><p>In some cases the same profile can be used for several applications. One such example is LibreOffice. Build a regular profile for the main application, and for the rest use /usr/share/doc/firejail/redirect_alias-profile.template.</p><p>Running the profile builder:</p><dl> 
<dt><b>firejail --build=appname.profile appname</b></dt> 
<dd> <p>Example: <br/> $ firejail --build=blobby.profile /usr/bin/blobby</p> <p>Run the program in &quot;firejail --build&quot; and try to exercise as many program features as possible. The profile is extracted and saved in the current directory. Open it in a text editor and add or remove sandboxing options as necessary. Test again after modifying the profile. To integrate the program in your desktop environment copy the profile file in ~/.config/firejail directory and run &quot;sudo firecfg&quot;.</p> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Several command line options can be passed to the program using profile files. Firejail chooses the profile file as follows:</p>
<p><b>1.</b> If a profile file is provided by the user with --profile option, the profile file is loaded. If a profile name is given, it is searched for first in the ~/.config/firejail directory and if not found then in /etc/firejail directory. Profile names do not include the .profile suffix. Example:</p>

<p>$ firejail --profile=/home/netblue/icecat.profile /usr/bin/icecat
<br/>
Reading profile /home/netblue/icecat.profile
<br/>
[...]</p>

<p>$ firejail --profile=icecat /usr/bin/icecat-wrapper.sh
<br/>
Reading profile /etc/firejail/icecat.profile
<br/>
[...]</p>
<p><b>2.</b> If a profile file with the same name as the application is present in ~/.config/firejail directory or in /etc/firejail, the profile is loaded. ~/.config/firejail takes precedence over /etc/firejail. Example:</p>

<p>$ firejail /usr/bin/icecat
<br/>
Command name #icecat#
<br/>
Found icecat profile in /home/netblue/.config/firejail directory
<br/>
Reading profile /home/netblue/.config/firejail/icecat.profile
<br/>
[...]</p>
<p><b>3.</b> Use a default.profile file if the sandbox is started by a regular user, or a server.profile file if the sandbox is started by root. Firejail looks for these files in ~/.config/firejail directory, followed by /etc/firejail directory. To disable default profile loading, use --noprofile command option. Example:</p>

<p>$ firejail
<br/>
Reading profile /etc/firejail/default.profile
<br/>
Parent pid 8553, child pid 8554
<br/>
Child process initialized
<br/>
[...]</p><p>$ firejail --noprofile <br/> Parent pid 8553, child pid 8554 <br/> Child process initialized <br/> [...]</p>  <h2>Templates</h2>
<p>In /usr/share/doc/firejail there are two templates to write new profiles.</p>
<p>profile.template - for regular profiles
<br/>
redirect_alias-profile.template - for aliasing/redirecting profiles</p>

 <h2>Scripting</h2>
<p>Scripting commands:</p>

<dl> 
<dt><b>File and directory names</b></dt> 
<dd>File and directory names containing spaces are supported. The space character ' ' should not be escaped. <p>Example: &quot;blacklist ~/My Virtual Machines&quot;</p>  </dd> 
<dt><b># this is a comment</b></dt> 
<dd>Example: <p># disable networking <br/> net none # this command creates an empty network namespace</p>  </dd> 
<dt><b>?CONDITIONAL: profile line</b></dt> 
<dd>Conditionally add profile line. <p>Example: &quot;?HAS_APPIMAGE: whitelist ${HOME}/special/appimage/dir&quot;</p> <p>This example will load the whitelist profile line only if the --appimage option has been specified on the command line.</p> <p>Currently the only conditionals supported this way are HAS_APPIMAGE, HAS_NET, HAS_NODBUS, HAS_NOSOUND, HAS_PRIVATE and HAS_X11. The conditionals ALLOW_TRAY, BROWSER_DISABLE_U2F and BROWSER_ALLOW_DRM can be enabled or disabled globally in Firejail's configuration file.</p> <p>The profile line may be any profile line that you would normally use in a profile <b>except</b> for &quot;quiet&quot; and &quot;include&quot; lines.</p> <p>Note: When using one or more conditionals and <b>--profile</b>, it is recommended that the relevant option(s) (such as <b>--appimage</b>) be specified before <b>--profile</b>, so that their respective conditional(s) (such as <b>?HAS_APPIMAGE</b>) inside of the profile evaluate to true.</p>  </dd> 
<dt><b>include other.profile</b></dt> 
<dd>Include other.profile file. <p>Example: &quot;include /etc/firejail/disable-common.inc&quot;</p> <p>The file name can be prefixed with a macro such as ${HOME} or ${CFG}. ${HOME} is expanded as user home directory, and ${CFG} is expanded as Firejail system configuration directory - in most cases /etc/firejail or /usr/local/etc/firejail.</p> <p>Example: &quot;include ${HOME}/myprofiles/profile1&quot; will load &quot;~/myprofiles/profile1&quot; file.</p> <p>Example: &quot;include ${CFG}/firefox.profile&quot; will load &quot;/etc/firejail/firefox.profile&quot; file.</p> <p>The file name may also be just the name without the leading directory components. In this case, first the user config directory (${HOME}/.config/firejail) is searched for the file name and if not found then the system configuration directory is search for the file name. Note: Unlike the --profile option which takes a profile name without the '.profile' suffix, include must be given the full file name.</p> <p>Example: &quot;include firefox.profile&quot; will load &quot;${HOME}/.config/firejail/firefox.profile&quot; file and if it does not exist &quot;${CFG}/firefox.profile&quot; will be loaded.</p> <p>System configuration files in ${CFG} are overwritten during software installation. Persistent configuration at system level is handled in &quot;.local&quot; files. For every profile file in ${CFG} directory, the user can create a corresponding .local file storing modifications to the persistent configuration. Persistent .local files are included at the start of regular profile files.</p>  </dd> 
<dt><b>noblacklist file_name</b></dt> 
<dd>If the file name matches file_name, the file will not be blacklisted in any blacklist commands that follow. <p>Example: &quot;noblacklist ${HOME}/.mozilla&quot;</p>  </dd> 
<dt><b>nowhitelist file_name</b></dt> 
<dd>If the file name matches file_name, the file will not be whitelisted in any whitelist commands that follow. <p>Example: &quot;nowhitelist ~/.config&quot;</p>  </dd> 
<dt><b>ignore</b></dt> 
<dd>Ignore command. <p>Example: &quot;ignore seccomp&quot; <br/> Example: &quot;ignore net eth0&quot;</p> </dd> 
<dt><b>quiet</b></dt> 
<dd>Disable Firejail's output. This should be the first uncommented command in the profile file. <p>Example: &quot;quiet&quot;</p> </dd> 
<dt><b>warn message</b></dt> 
<dd>Print a warning message to stderr. Everything after the command is printed in a warning message as is (that is, without macro expansion). <p>Example: &quot;warn This file is deprecated; use foo instead.&quot;</p>  </dd>
</dl> <h2>Filesystem</h2>
<p>These profile entries define a chroot filesystem built on top of the existing host filesystem. Each line describes a file/directory that is inaccessible (<b>blacklist</b>), a read-only file or directory (<b>read-only</b>), a tmpfs mounted on top of an existing directory (<b>tmpfs</b>), or mount-bind a directory or file on top of another directory or file (<b>bind</b>). Use <b>private</b> to set private mode. File globbing is supported, and PATH and HOME directories are searched, see the <b>firejail</b>(1) <b>FILE GLOBBING</b> section for more details. Examples:</p>
<dl> 
<dt><b>blacklist file_or_directory</b></dt> 
<dd>Blacklist directory or file. This makes a file or directory completely inaccessible. All other files and directories are unaffected. The blacklisted file or directory is still visible on the filesystem, even if it's inaccessible. <p>Symbolic link handling: Blacklisting a path that is a symbolic link will also blacklist the path that it points to. For example, if ~/foo is blacklisted and it points to /bar, then /bar will also be blacklisted.</p> <p>Examples:</p> <p>blacklist /usr/bin <br/> blacklist /usr/bin/gcc* <br/> blacklist ${PATH}/ifconfig <br/> blacklist ${HOME}/.ssh</p>  </dd> 
<dt><b>blacklist-nolog file_or_directory</b></dt> 
<dd>When --tracelog flag is set, blacklisting generates syslog messages if the sandbox tries to access the file or directory. blacklist-nolog command disables syslog messages for this particular file or directory. Examples: <p>blacklist-nolog /usr/bin <br/> blacklist-nolog /usr/bin/gcc*</p>  </dd> 
<dt><b>bind directory1,directory2</b></dt> 
<dd>Mount-bind directory1 on top of directory2. This option is only available when running as root.</dd> 
<dt><b>bind file1,file2</b></dt> 
<dd>Mount-bind file1 on top of file2. This option is only available when running as root.</dd> 
<dt><b>disable-mnt</b></dt> 
<dd>Disable /mnt, /media, /run/mount and /run/media access.</dd> 
<dt><b>keep-config-pulse</b></dt> 
<dd>Disable automatic ~/.config/pulse init, for complex setups such as remote pulse servers or non-standard socket paths.</dd> 
<dt><b>keep-dev-ntsync</b></dt> 
<dd>Allow access to the /dev/ntsync character device (even with <b>private-dev</b>), which is blocked by default. This device is mostly intended to increase performance and compatibility when running certain programs through Wine.</dd> 
<dt><b>keep-dev-shm</b></dt> 
<dd>/dev/shm directory is untouched (even with private-dev).</dd> 
<dt><b>keep-dev-tpm</b></dt> 
<dd>Allow access to Trusted Cryptography Module (TCM) and Trusted Platform Module (TPM) devices (even with <b>private-dev</b>), which are blocked by default.</dd> 
<dt><b>keep-shell-rc</b></dt> 
<dd>Do not copy shell rc files (such as ~/.bashrc and ~/.zshrc) from /etc/skel.</dd> 
<dt><b>keep-var-tmp</b></dt> 
<dd>/var/tmp directory is untouched.</dd> 
<dt><b>mkdir directory</b></dt> 
<dd>Create a directory in user home, under /tmp, or under /run/user/&lt;UID&gt; before the sandbox is started. The directory is created if it doesn't already exist. <p>Use this command for whitelisted directories you need to preserve when the sandbox is closed. Without it, the application will create the directory, and the directory will be deleted when the sandbox is closed. Subdirectories are recursively created. Example from firefox profile:</p> <p>mkdir ~/.mozilla <br/> whitelist ~/.mozilla <br/> mkdir ~/.cache/mozilla/firefox <br/> whitelist ~/.cache/mozilla/firefox</p> <p>For files in /run/user/&lt;PID&gt; use ${RUNUSER} macro:</p> <p>mkdir ${RUNUSER}/firejail-testing</p> </dd> 
<dt><b>mkfile file</b></dt> 
<dd>Similar to mkdir, this command creates an empty file in user home, or /tmp, or under /run/user/&lt;UID&gt; before the sandbox is started. The file is created if it doesn't already exist.</dd> 
<dt><b>noexec file_or_directory</b></dt> 
<dd>Remount the file or the directory noexec, nodev and nosuid.</dd> 
<dt><b>private</b></dt> 
<dd>Mount new /root and /home/user directories in temporary filesystems. All modifications are discarded when the sandbox is closed.</dd> 
<dt><b>private directory</b></dt> 
<dd>Use directory as user home. --private and --private=directory cannot be used together. <p>Bug: Even with this enabled, some firejail commands (such as <b>mkdir</b>, <b>mkfile</b> and <b>private-cache</b>) will still operate on the original home directory. Workaround: Disable the incompatible commands, such as by using &quot;ignore mkdir&quot; and &quot;ignore mkfile&quot;. For details, see <a href="https://github.com/netblue30/firejail/issues/903">#903</a>.</p> </dd> 
<dt><b>private-bin file,file</b></dt> 
<dd>Build a new /bin in a temporary filesystem, and copy the programs in the list. The files in the list must be expressed as relative to the /bin, /sbin, /usr/bin, /usr/sbin, or /usr/local/bin directories. The same directory is also bind-mounted over /sbin, /usr/bin and /usr/sbin. Multiple private-bin commands are allowed and they accumulate.</dd> 
<dt><b>private-cache</b></dt> 
<dd>Mount an empty temporary filesystem on top of the .cache directory in user home. All modifications are discarded when the sandbox is closed.</dd> 
<dt><b>private-cwd</b></dt> 
<dd>Set working directory inside jail to the home directory, and failing that, the root directory.</dd> 
<dt><b>private-cwd directory</b></dt> 
<dd>Set working directory inside the jail. Full directory path is required. Symbolic links are not allowed.</dd> 
<dt><b>private-dev</b></dt> 
<dd>Create a new /dev directory. Only disc, dri, dvb, full, hidraw, log, null, ptmx, pts, random, shm, snd, tty, urandom, usb, video and zero devices are available. Use the options no3d, nodvd, nosound, notv, nou2f and novideo for additional restrictions.</dd> 
<dt><b>private-etc file,directory</b></dt> 
<dd>Build a new /etc in a temporary filesystem, and copy the files and directories in the list. The files and directories in the list must be expressed as relative to the /etc directory, and must not contain the / character (e.g., /etc/foo must be expressed as foo, but /etc/foo/bar -- expressed as foo/bar -- is disallowed). All modifications are discarded when the sandbox is closed. Multiple private-etc commands are allowed and they accumulate.</dd> 
<dt><b>private-home file,directory</b></dt> 
<dd>Build a new user home in a temporary filesystem, and copy the files and directories in the list in the new home. The files and directories in the list must be expressed as relative to the current user's home directory. All modifications are discarded when the sandbox is closed.</dd> 
<dt><b>private-opt file,directory</b></dt> 
<dd>Build a new /opt in a temporary filesystem, and copy the files and directories in the list. The files and directories in the list must be expressed as relative to the /opt directory, and must not contain the / character (e.g., /opt/foo must be expressed as foo, but /opt/foo/bar -- expressed as foo/bar -- is disallowed). All modifications are discarded when the sandbox is closed.</dd> 
<dt><b>private-srv file,directory</b></dt> 
<dd>Build a new /srv in a temporary filesystem, and copy the files and directories in the list. The files and directories in the list must be expressed as relative to the /srv directory, and must not contain the / character (e.g., /srv/foo must be expressed as foo, but /srv/foo/bar -- expressed as foo/bar -- is disallowed). All modifications are discarded when the sandbox is closed.</dd> 
<dt><b>private-tmp</b></dt> 
<dd>Mount an empty temporary filesystem on top of /tmp directory whitelisting /tmp/.X11-unix.</dd> 
<dt><b>read-only file_or_directory</b></dt> 
<dd>Make directory or file read-only.</dd> 
<dt><b>read-write file_or_directory</b></dt> 
<dd>Make directory or file read-write.</dd> 
<dt><b>tmpfs directory</b></dt> 
<dd>Mount an empty tmpfs filesystem on top of directory. Directories outside user home or not owned by the user are not allowed. Sandboxes running as root are exempt from these restrictions.</dd> 
<dt><b>tracelog</b></dt> 
<dd>Blacklist violations logged to syslog.</dd> 
<dt><b>whitelist file_or_directory</b></dt> 
<dd>Whitelist directory or file. A temporary file system is mounted on the top directory. In the context of firejail, top directory means, if the whitelisted file's path is for example /etc/somedir/somefile, then the top directory would be /etc. All other top directories like /opt, /usr and so on, haven't changed, so all files there are still accessible, unless a file or directory inside them is also whitelisted. This is why sometimes it's beneficial to use blacklist in combination with whitelist, if used for different top directories. <p>The whitelisted files are mount-binded inside. Modifications to whitelisted files are persistent, everything else in the same top directory is discarded when the sandbox is closed.</p> <p>The top directory can be most directories in /, but there are some special cases. The /proc and /sys top directories aren't allowed, but /sys/module is allowed. Also /run/user/$UID, $HOME and all directories in /usr are treated as a top directory.</p> <p>Symbolic link handling: Whitelisting a path that is a symbolic link will also whitelist the path that it points to. For example, if ~/foo is whitelisted and it points to ~/bar, then ~/bar will also be whitelisted. <br/> Restrictions: With the exception of the user home directory, both the link and the real file should be in the same top directory. For symbolic links in the user home directory, both the link and the real file should be owned by the user.</p>  </dd> 
<dt><b>whitelist-ro file_or_directory</b></dt> 
<dd>Equivalent to &quot;whitelist file_or_directory&quot; followed by &quot;read-only file_or_directory&quot;  </dd> 
<dt><b>writable-etc</b></dt> 
<dd>Mount /etc directory read-write.</dd> 
<dt><b>writable-run-user</b></dt> 
<dd>Disable the default blacklisting of run/user/$UID/systemd and /run/user/$UID/gnupg.</dd> 
<dt><b>writable-var</b></dt> 
<dd>Mount /var directory read-write.</dd> 
<dt><b>writable-var-log</b></dt> 
<dd>Use the real /var/log directory, not a clone. By default, a tmpfs is mounted on top of /var/log directory, and a skeleton filesystem is created based on the original /var/log.  </dd>
</dl> <h2>Security filters</h2>
<p>The following security filters are currently implemented:</p>

<dl> 
<dt><b>allow-bwrap</b></dt> 
<dd>Allow bubblewrap sandbox inside Firejail sandbox. By default Firejail replaces /usr/bin/bwrap executable with a do-nothing program.</dd> 
<dt><b>allow-debuggers</b></dt> 
<dd>Allow tools such as strace and gdb inside the sandbox by whitelisting system calls ptrace and process_vm_readv.</dd> 
<dt><b>apparmor</b></dt> 
<dd>Enable AppArmor confinement with the &quot;firejail-default&quot; AppArmor profile.</dd> 
<dt><b>apparmor profile_name</b></dt> 
<dd>Enable AppArmor confinement with a custom AppArmor profile. Note that the profile in question must already be loaded into the kernel.</dd> 
<dt><b>caps</b></dt> 
<dd>Enable default Linux capabilities filter. See <a href="/docs/linux/man/7-capabilities/">capabilities</a>(7) for details.</dd> 
<dt><b>caps.drop capability,capability,capability</b></dt> 
<dd>Blacklist given Linux capabilities.</dd> 
<dt><b>caps.drop all</b></dt> 
<dd>Blacklist all Linux capabilities.</dd> 
<dt><b>caps.keep capability,capability,capability</b></dt> 
<dd>Whitelist given Linux capabilities.</dd> 
<dt><b>landlock.enforce</b> (experimental)</dt> 
<dd>Enforce the Landlock ruleset. Without it, the other Landlock commands have no effect.</dd> 
<dt><b>landlock.fs.read path</b> (experimental)</dt> 
<dd>Create a Landlock ruleset (if it doesn't already exist) and add a read access rule for path.</dd> 
<dt><b>landlock.fs.write path</b> (experimental)</dt> 
<dd>Create a Landlock ruleset (if it doesn't already exist) and add a write access rule for path.</dd> 
<dt><b>landlock.fs.makeipc path</b> (experimental)</dt> 
<dd>Create a Landlock ruleset (if it doesn't already exist) and add a rule that allows the creation of named pipes (FIFOs) and Unix domain sockets beneath the given path.</dd> 
<dt><b>landlock.fs.makedev path</b> (experimental)</dt> 
<dd>Create a Landlock ruleset (if it doesn't already exist) and add a rule that allows the creation of block devices and character devices beneath the given path.</dd> 
<dt><b>landlock.fs.execute path</b> (experimental)</dt> 
<dd>Create a Landlock ruleset (if it doesn't already exist) and add an execution permission rule for path.</dd> 
<dt><b>memory-deny-write-execute</b></dt> 
<dd>Install a seccomp filter to block attempts to create memory mappings that are both writable and executable, to change mappings to be executable or to create executable shared memory.</dd> 
<dt><b>nonewprivs</b></dt> 
<dd>Sets the NO_NEW_PRIVS prctl. This ensures that child processes cannot acquire new privileges using <a href="/docs/linux/man/2-execve/">execve</a>(2); in particular, this means that calling a suid binary (or one with file capabilities) does not result in an increase of privilege.</dd> 
<dt><b>noprinters</b></dt> 
<dd>Disable printers.</dd> 
<dt><b>noroot</b></dt> 
<dd>Use this command to enable an user namespace. The namespace has only one user, the current user. There is no root account (uid 0) defined in the namespace.</dd> 
<dt><b>protocol protocol1,protocol2,protocol3</b></dt> 
<dd>Enable protocol filter. The filter is based on seccomp and checks the first argument to socket system call. Recognized values: <b>unix</b>, <b>inet</b>, <b>inet6</b>, <b>netlink</b>, <b>packet</b>, and <b>bluetooth</b>. Multiple protocol commands are allowed and they accumulate.</dd> 
<dt><b>restrict-namespaces</b></dt> 
<dd>Install a seccomp filter that blocks attempts to create new cgroup, ipc, net, mount, pid, time, user or uts namespaces.</dd> 
<dt><b>restrict-namespaces cgroup,ipc,net,mnt,pid,time,user,uts</b></dt> 
<dd>Install a seccomp filter that blocks attempts to create any of the specified namespaces.</dd> 
<dt><b>seccomp</b></dt> 
<dd>Enable seccomp filter and blacklist the syscalls in the default list. See man 1 firejail for more details.</dd> 
<dt><b>seccomp.32</b></dt> 
<dd>Enable seccomp filter and blacklist the syscalls in the default list for 32 bit system calls on a 64 bit architecture system.</dd> 
<dt><b>seccomp syscall,syscall,syscall</b></dt> 
<dd>Enable seccomp filter and blacklist the system calls in the list on top of default seccomp filter.</dd> 
<dt><b>seccomp.32 syscall,syscall,syscall</b></dt> 
<dd>Enable seccomp filter and blacklist the system calls in the list on top of default seccomp filter for 32 bit system calls on a 64 bit architecture system.</dd> 
<dt><b>seccomp.block-secondary</b></dt> 
<dd>Enable seccomp filter and filter system call architectures so that only the native architecture is allowed.</dd> 
<dt><b>seccomp.drop syscall,syscall,syscall</b></dt> 
<dd>Enable seccomp filter and blacklist the system calls in the list.</dd> 
<dt><b>seccomp.32.drop syscall,syscall,syscall</b></dt> 
<dd>Enable seccomp filter and blacklist the system calls in the list for 32 bit system calls on a 64 bit architecture system.</dd> 
<dt><b>seccomp.keep syscall,syscall,syscall</b></dt> 
<dd>Enable seccomp filter and whitelist the system calls in the list.</dd> 
<dt><b>seccomp.32.keep syscall,syscall,syscall</b></dt> 
<dd>Enable seccomp filter and whitelist the system calls in the list for 32 bit system calls on a 64 bit architecture system.</dd> 
<dt><b>seccomp-error-action kill | log | ERRNO</b></dt> 
<dd>Return a different error instead of EPERM to the process, kill it when an attempt is made to call a blocked system call, or allow but log the attempt.</dd> 
<dt><b>x11</b></dt> 
<dd>Enable X11 sandboxing.</dd> 
<dt><b>x11 none</b></dt> 
<dd>Blacklist /tmp/.X11-unix directory, ${HOME}/.Xauthority and file specified in ${XAUTHORITY} environment variable. Remove DISPLAY and XAUTHORITY environment variables. Stop with error message if X11 abstract socket will be accessible in jail.</dd> 
<dt><b>x11 xephyr</b></dt> 
<dd>Enable X11 sandboxing with Xephyr server.</dd> 
<dt><b>x11 xorg</b></dt> 
<dd>Enable X11 sandboxing with X11 security extension.</dd> 
<dt><b>x11 xpra</b></dt> 
<dd>Enable X11 sandboxing with Xpra server.</dd> 
<dt><b>x11 xvfb</b></dt> 
<dd>Enable X11 sandboxing with Xvfb server.</dd> 
<dt><b>xephyr-extra-params OPTIONS</b></dt> 
<dd>Set Xephyr server command extra parameters for x11 xephyr. This command should be included in the profile file before x11 xephyr command. <p>Example:</p> <p>xephyr-extra-params -grayscale <br/> x11 xephyr</p> </dd> 
<dt><b>xephyr-screen WIDTHxHEIGHT</b></dt> 
<dd>Set screen size for x11 xephyr. This command should be included in the profile file before x11 xephyr command. <p>Example:</p> <p>xephyr-screen 640x480 <br/> x11 xephyr</p>  </dd>
</dl> <h2>DBus filtering</h2>
<p>Access to the session and system DBus UNIX sockets can be allowed, filtered or disabled. To disable the abstract sockets (and force applications to use the filtered UNIX socket) you would need to request a new network namespace using --net command. Another option is to remove unix from the --protocol set.</p>
<p>Filtering requires installing the xdg-dbus-proxy utility. Filter rules can be specified for well-known DBus names, but they are also propagated to the owning unique name, too. The permissions are &quot;sticky&quot; and are kept even if the corresponding well-known name is released (however, applications rarely release well-known names in practice). Names may have a .* suffix to match all names underneath them, including themselves (e.g. &quot;foo.bar.*&quot; matches &quot;foo.bar&quot;, &quot;foo.bar.baz&quot; and &quot;foo.bar.baz.quux&quot;, but not &quot;foobar&quot;). For more information, see <a href="/docs/linux/man/1-xdg-dbus-proxy/">xdg-dbus-proxy</a>(1).</p>
<p>Examples:</p>

<dl> 
<dt><b>dbus-system filter</b></dt> 
<dd>Enable filtered access to the system DBus. Filters can be specified with the dbus-system.talk and dbus-system.own commands.</dd> 
<dt><b>dbus-system none</b></dt> 
<dd>Disable access to the system DBus. Once access is disabled, it cannot be relaxed to filtering.</dd> 
<dt><b>dbus-system.broadcast org.freedesktop.Notifications=org.freedesktop.Notifications.*@/org/freedesktop/Notifications</b></dt> 
<dd>Allow the application to receive broadcast signals from the interface org.freedesktop.Notifications of the object exposed at the path /org/freedesktop/Notifications by the client owning the bus name org.freedesktop.Notifications on the system DBus.</dd> 
<dt><b>dbus-system.call org.freedesktop.Notifications=org.freedesktop.Notifications.*@/org/freedesktop/Notifications</b></dt> 
<dd>Allow the application to call methods of the interface org.freedesktop.Notifications of the object exposed at the path /org/freedesktop/Notifications by the client owning the bus name org.freedesktop.Notifications on the system DBus.</dd> 
<dt><b>dbus-system.own org.gnome.ghex.*</b></dt> 
<dd>Allow the application to own the name org.gnome.ghex and all names underneath in on the system DBus.</dd> 
<dt><b>dbus-system.see org.freedesktop.Notifications</b></dt> 
<dd>Allow the application to see but not talk to the name org.freedesktop.Notifications on the system DBus.</dd> 
<dt><b>dbus-system.talk org.freedesktop.Notifications</b></dt> 
<dd>Allow the application to talk to the name org.freedesktop.Notifications on the system DBus.</dd> 
<dt><b>dbus-user filter</b></dt> 
<dd>Enable filtered access to the session DBus. Filters can be specified with the dbus-user.talk and dbus-user.own commands.</dd> 
<dt><b>dbus-user none</b></dt> 
<dd>Disable access to the session DBus. Once access is disabled, it cannot be relaxed to filtering.</dd> 
<dt><b>dbus-user.broadcast org.freedesktop.Notifications=org.freedesktop.Notifications.*@/org/freedesktop/Notifications</b></dt> 
<dd>Allow the application to receive broadcast signals from the the interface org.freedesktop.Notifications of the object exposed at the path /org/freedesktop/Notifications by the client owning the bus name org.freedesktop.Notifications on the session DBus.</dd> 
<dt><b>dbus-user.call org.freedesktop.Notifications=org.freedesktop.Notifications.*@/org/freedesktop/Notifications</b></dt> 
<dd>Allow the application to call methods of the interface org.freedesktop.Notifications of the object exposed at the path /org/freedesktop/Notifications by the client owning the bus name org.freedesktop.Notifications on the session DBus.</dd> 
<dt><b>dbus-user.own org.gnome.ghex.*</b></dt> 
<dd>Allow the application to own the name org.gnome.ghex and all names underneath in on the session DBus.</dd> 
<dt><b>dbus-user.see org.freedesktop.Notifications</b></dt> 
<dd>Allow the application to see but not talk to the name org.freedesktop.Notifications on the session DBus.</dd> 
<dt><b>dbus-user.talk org.freedesktop.Notifications</b></dt> 
<dd>Allow the application to talk to the name org.freedesktop.Notifications on the session DBus.</dd> 
<dt><b>nodbus</b> (deprecated)</dt> 
<dd>Disable D-Bus access (both system and session buses). Equivalent to dbus-system none and dbus-user none.</dd>
</dl>
<p>Individual filters can be overridden via the --ignore command. Supposing a profile has <br/> [...] <br/> dbus-user filter <br/> dbus-user.own org.mozilla.firefox.* <br/> dbus-user.talk org.freedesktop.Notifications <br/> dbus-system none <br/> [...]</p>
<p>and the user wants to disable notifications, this can be achieved by putting the below in a local override file: <br/> [...] <br/> ignore dbus-user.talk org.freedesktop.Notifications <br/> [...]</p> <h2>Resource limits, CPU affinity</h2>
<p>These profile entries define the limits on system resources (rlimits) for the processes inside the sandbox. The limits can be modified inside the sandbox using the regular <b>ulimit</b> command. <b>cpu</b> command configures the CPU cores available.</p>
<p>Examples:</p>

<dl> 
<dt><b>cpu 0,1,2</b></dt> 
<dd>Use only CPU cores 0, 1 and 2.</dd> 
<dt><b>nice -5</b></dt> 
<dd>Set a nice value of -5 to all processes running inside the sandbox.</dd> 
<dt><b>rlimit-as 123456789012</b></dt> 
<dd>Set the maximum size of the process's virtual memory to 123456789012 bytes.</dd> 
<dt><b>rlimit-cpu 123</b></dt> 
<dd>Set the maximum CPU time in seconds.</dd> 
<dt><b>rlimit-fsize 1024</b></dt> 
<dd>Set the maximum file size that can be created by a process to 1024 bytes.</dd> 
<dt><b>rlimit-nproc 1000</b></dt> 
<dd>Set the maximum number of processes that can be created for the real user ID of the calling process to 1000.</dd> 
<dt><b>rlimit-nofile 500</b></dt> 
<dd>Set the maximum number of files that can be opened by a process to 500.</dd> 
<dt><b>rlimit-sigpending 200</b></dt> 
<dd>Set the maximum number of processes that can be created for the real user ID of the calling process to 200.</dd> 
<dt><b>timeout hh:mm:ss</b></dt> 
<dd>Kill the sandbox automatically after the time has elapsed. The time is specified in hours/minutes/seconds format.  </dd>
</dl> <h2>User Environment</h2>
<dl> 
<dt><b>allusers</b></dt> 
<dd>All user home directories are visible inside the sandbox. By default, only current user home directory is visible.  </dd> 
<dt><b>env name=value</b></dt> 
<dd>Set environment variable. Examples: <p>env LD_LIBRARY_PATH=/opt/test/lib <br/> env CFLAGS=&quot;-W -Wall -Werror&quot;</p>  </dd> 
<dt><b>ipc-namespace</b></dt> 
<dd>Enable a new IPC namespace if the sandbox was started as a regular user. IPC namespace is enabled by default for sandboxes started as root. <p>Note: This only affects the IPC resources that are mentioned in <b><a href="/docs/linux/man/7-ipc_namespaces/">ipc_namespaces</a></b>(7). It does not affect other IPC resources, such as Unix sockets (see <b><a href="/docs/linux/man/7-unix/">unix</a></b>(7)).</p>  </dd> 
<dt><b>keep-fd</b></dt> 
<dd>Inherit open file descriptors to sandbox.  </dd> 
<dt><b>name sandboxname</b></dt> 
<dd>Set sandbox name. Example: <p>name browser</p>  </dd> 
<dt><b>no3d</b></dt> 
<dd>Disable 3D hardware acceleration.</dd> 
<dt><b>noautopulse</b> (deprecated)</dt> 
<dd>See keep-config-pulse.</dd> 
<dt><b>nodvd</b></dt> 
<dd>Disable DVD and audio CD devices.</dd> 
<dt><b>nogroups</b></dt> 
<dd>Disable supplementary user groups</dd> 
<dt><b>noinput</b></dt> 
<dd>Disable input devices.</dd> 
<dt><b>nosound</b></dt> 
<dd>Disable sound system.</dd> 
<dt><b>notpm</b> (deprecated)</dt> 
<dd>Ignored for compatibility. <br/> TPM devices are now blocked by default, see <b>keep-dev-tpm</b>.</dd> 
<dt><b>notv</b></dt> 
<dd>Disable DVB (Digital Video Broadcasting) TV devices.</dd> 
<dt><b>nou2f</b></dt> 
<dd>Disable U2F devices.</dd> 
<dt><b>novideo</b></dt> 
<dd>Disable video capture devices.</dd> 
<dt><b>machine-id</b></dt> 
<dd>Spoof id number in /etc/machine-id file - a new random id is generated inside the sandbox.</dd>
</dl> <h2>Networking</h2>
<p>Networking features available in profile files.</p>

<dl> 
<dt><b>defaultgw address</b></dt> 
<dd>Use this address as default gateway in the new network namespace.  </dd> 
<dt><b>dns address</b></dt> 
<dd>Set a DNS server for the sandbox. Up to three DNS servers can be defined.  </dd> 
<dt><b>hostname name</b></dt> 
<dd>Set a hostname for the sandbox.  </dd> 
<dt><b>hostname-randomize</b></dt> 
<dd>Set sandbox hostname to a random value generated by firejail.  </dd> 
<dt><b>hosts-file file</b></dt> 
<dd>Use file as /etc/hosts.  </dd> 
<dt><b>ip address</b></dt> 
<dd>Assign IP addresses to the last network interface defined by a net command. A default gateway is assigned by default. <p>Example: <br/> net eth0 <br/> ip 10.10.20.56</p>  </dd> 
<dt><b>ip dhcp</b></dt> 
<dd>Acquire an IP address and default gateway for the last interface defined by a net command, as well as set the DNS servers according to the DHCP response. This command requires the ISC dhclient DHCP client to be installed and will start it automatically inside the sandbox. <p>Example: <br/> net br0 <br/> ip dhcp</p> <p>This command should not be used in conjunction with the dns command if the DHCP server is set to configure DNS servers for the clients, because the manually specified DNS servers will be overwritten.</p> <p>The DHCP client will NOT release the DHCP lease when the sandbox terminates. If your DHCP server requires leases to be explicitly released, consider running a DHCP client and releasing the lease manually in conjunction with the net none command.</p>  </dd> 
<dt><b>ip none</b></dt> 
<dd>No IP address and no default gateway are configured for the last interface defined by a net command. Use this option in case you intend to start an external DHCP client in the sandbox. <p>Example: <br/> net eth0 <br/> ip none</p>  </dd> 
<dt><b>ip6 address</b></dt> 
<dd>Assign IPv6 addresses to the last network interface defined by a net command. <p>Example: <br/> net eth0 <br/> ip6 2001:0db8:0:f101::1/64</p>  </dd> 
<dt><b>ip6 dhcp</b></dt> 
<dd>Acquire an IPv6 address and default gateway for the last interface defined by a net command, as well as set the DNS servers according to the DHCP response. This command requires the ISC dhclient DHCP client to be installed and will start it automatically inside the sandbox. <p>Example: <br/> net br0 <br/> ip6 dhcp</p> <p>This command should not be used in conjunction with the dns command if the DHCP server is set to configure DNS servers for the clients, because the manually specified DNS servers will be overwritten.</p> <p>The DHCP client will NOT release the DHCP lease when the sandbox terminates. If your DHCP server requires leases to be explicitly released, consider running a DHCP client and releasing the lease manually.</p>  </dd> 
<dt><b>iprange address,address</b></dt> 
<dd>Assign an IP address in the provided range to the last network interface defined by a net command. A default gateway is assigned by default. <p>Example:</p> <p>net eth0 <br/> iprange 192.168.1.150,192.168.1.160</p>  </dd> 
<dt><b>mac address</b></dt> 
<dd>Assign MAC addresses to the last network interface defined by a net command.  </dd> 
<dt><b>mtu number</b></dt> 
<dd>Assign a MTU value to the last network interface defined by a net command.  </dd> 
<dt><b>net bridge_interface</b></dt> 
<dd>Enable a new network namespace and connect it to this bridge interface. Unless specified with option --ip and --defaultgw, an IP address and a default gateway will be assigned automatically to the sandbox. The IP address is verified using ARP before assignment. The address configured as default gateway is the bridge device IP address. Up to four --net bridge devices can be defined. Mixing bridge and macvlan devices is allowed.  </dd> 
<dt><b>net ethernet_interface|wireless_interface</b></dt> 
<dd>Enable a new network namespace and connect it to this ethernet interface using the standard Linux macvlan or ipvlan driver. Unless specified with option --ip and --defaultgw, an IP address and a default gateway will be assigned automatically to the sandbox. The IP address is verified using ARP before assignment. The address configured as default gateway is the default gateway of the host. Up to four --net devices can be defined. Mixing bridge and macvlan devices is allowed.  </dd> 
<dt><b>net none</b></dt> 
<dd>Enable a new, unconnected network namespace. The only interface available in the new namespace is a new loopback interface (lo). Use this option to deny network access to programs that don't really need network access.  </dd> 
<dt><b>net tap_interface</b></dt> 
<dd>Enable a new network namespace and connect it to this ethernet tap interface using the standard Linux macvlan driver. If the tap interface is not configured, the sandbox will not try to configure the interface inside the sandbox. Please use ip, netmask and defaultgw to specify the configuration.  </dd> 
<dt><b>netfilter</b></dt> 
<dd>If a new network namespace is created, enabled default network filter.  </dd> 
<dt><b>netfilter filename</b></dt> 
<dd>If a new network namespace is created, enabled the network filter in filename.  </dd> 
<dt><b>netlock</b></dt> 
<dd>Generate a custom network filter and enable it.   </dd> 
<dt><b>netmask address</b></dt> 
<dd>Use this option when you want to assign an IP address in a new namespace and the parent interface specified by --net is not configured. An IP address and a default gateway address also have to be added.  </dd> 
<dt><b>netns namespace</b></dt> 
<dd>Run the program in a named, persistent network namespace. These can be created and configured using &quot;ip netns&quot;.  </dd> 
<dt><b>veth-name name</b></dt> 
<dd>Use this name for the interface connected to the bridge for --net=bridge_interface commands, instead of the default one.  </dd>
</dl> <h2>Other</h2>
<dl> 
<dt><b>deterministic-exit-code</b></dt> 
<dd>Always exit firejail with the first child's exit status. The default behavior is to use the exit status of the final child to exit, which can be nondeterministic.  </dd> 
<dt><b>deterministic-shutdown</b></dt> 
<dd>Always shut down the sandbox after the first child has terminated. The default behavior is to keep the sandbox alive as long as it contains running processes.  </dd> 
<dt><b>join-or-start sandboxname</b></dt> 
<dd>Join the sandbox identified by name or start a new one. Same as &quot;firejail --join=sandboxname&quot; command if sandbox with specified name exists, otherwise same as &quot;name sandboxname&quot;.  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>/etc/firejail/appname.profile</b></dt> 
<dd>Global Firejail configuration consisting mainly of profiles for each application supported by default.  </dd> 
<dt><b>$HOME/.config/firejail/appname.profile</b></dt> 
<dd>User application profiles, will take precedence over the global profiles.  </dd> 
<dt><b>/usr/share/doc/firejail/profile.template</b></dt> 
<dd>Template for building new profiles.  </dd> 
<dt><b>/usr/share/doc/firejail/redirect_alias-profile.template</b></dt> 
<dd>Template for aliasing/redirecting profiles.  </dd>
</dl> <h2>LICENSE</h2>
<p>Firejail is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>Homepage: <a href="https://firejail.wordpress.com">https://firejail.wordpress.com</a></p> <h2>SEE ALSO</h2>
<p><b>firejail</b>(1), <b>firemon</b>(1), <b>firecfg</b>(1), <b>firejail-login</b>(5), <b>firejail-users</b>(5), <b>jailcheck</b>(1)</p>
<p><a href="https://github.com/netblue30/firejail/wiki/Creating-Profiles">https://github.com/netblue30/firejail/wiki/Creating-Profiles</a></p>
