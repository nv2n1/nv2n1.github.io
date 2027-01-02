---
title: "mkosi-sandbox(1)"
name: "mkosi-sandbox"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mkosi-sandbox/"
description: "mkosi-sandbox – Run commands in a custom sandbox"
---

<p>mkosi-sandbox – Run commands in a custom sandbox</p> <h2>SYNOPSIS</h2>
<pre><code>mkosi-sandbox [options...] command [arguments]</code></pre><h2>DESCRIPTION</h2>
<p><b>mkosi-sandbox</b> runs the given command in a custom sandbox. The sandbox is configured by specifying command line options that configure individual parts of the sandbox.</p>
<p>If no command is specified, <b>mkosi-sandbox</b> will start <b>bash</b> in the sandbox.</p>
<p>Note that this sandbox is not designed to be a security boundary. Its intended purpose is to allow running commands in an isolated environment so they are not affected by the host system.</p>
<p>It is possible to use <b>mkosi-sandbox</b> to create an in process sandbox for python applications by importing it as a module and invoking its <b>enter</b> function with only options. No command line to execute is needed in this case. As an example:</p>
<dl> 
 
<dd> <pre><b>import</b> mkosi.sandbox
mkosi.sandbox.enter([&quot;--become-root&quot;])
print(os.getuid())
    </pre> </dd>
</dl>
<p>Only the <b>enter</b> function can be invoked. Invoking any other functions from <b>mkosi.sandbox</b> is not supported and may break in future versions.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--tmpfs DST</b></dt> 
<dd>Mounts a new tmpfs at <b>DST</b> in the sandbox.</dd> 
<dt><b>--dev DST</b></dt> 
<dd>Sets up a private <b>/dev</b> at <b>DST</b> in the sandbox. This private <b>/dev</b> will only contain the basic device nodes required for a functioning sandbox (e.g. <b>/dev/null</b>) and no actual devices.</dd> 
<dt><b>--dir DST</b></dt> 
<dd>Creates a directory and all missing parent directories at <b>DST</b> in the sandbox. All directories are created with mode 755 unless the path ends with <b>/tmp</b> or <b>/var/tmp</b> in which case it is created with mode 1777.</dd> 
<dt><b>--bind SRC DST</b></dt> 
<dd>The source path <b>SRC</b> is recursively bind mounted to <b>DST</b> in the sandbox. The mountpoint is created in the sandbox if it does not yet exist. Any missing parent directories in the sandbox are created as well. The source path may optionally be prefixed with a <b>+</b> character. If so, the source path is interpreted relative to the sandbox root directory instead of the host root directory.</dd> 
<dt><b>--bind-try SRC DST</b></dt> 
<dd>Like <b>--bind</b>, but doesn’t fail if the source path doesn’t exist.</dd> 
<dt><b>--ro-bind SRC DST</b></dt> 
<dd>Like <b>--bind</b>, but does a recursive readonly bind mount.</dd> 
<dt><b>--ro-bind-try SRC DST</b></dt> 
<dd>Like <b>--bind-try</b>, but does a recursive readonly bind mount.</dd> 
<dt><b>--bind-foreign SRC DST</b></dt> 
<dd>Like <b>--bind</b>, but <b>mkosi-sandbox</b> will allocate a user namespace and provision it with a transient UID range using <b>systemd-nsresourced</b> and then idmap the foreign UID range to this transient UID range using <b>systemd-mountfsd</b> for each <b>--bind-foreign</b> mount. Finally, <b>mkosi-sandbox</b> will join the user namespace just before executing the configure command in the sandbox.</dd>
</dl>
<p>Using this option requires <b>systemd-nsresourced</b> and <b>systemd-mountfsd</b> v260 or newer.</p>
<dl> 
<dt><b>--ro-bind-foreign SRC DST</b></dt> 
<dd>Like <b>--bind-foreign</b>, but does a readonly mount.</dd> 
<dt><b>--bind-nofollow SRC DST</b></dt> 
<dd>Like <b>--bind</b>, but does not follow symlinks for <b>SRC</b>. If <b>SRC</b> is itself a symlink, the symlink is bind mounted as-is rather than its target.</dd> 
<dt><b>--ro-bind-nofollow SRC DST</b></dt> 
<dd>Like <b>--bind-nofollow</b>, but does a readonly mount.</dd> 
<dt><b>--symlink SRC DST</b></dt> 
<dd>Creates a symlink at <b>DST</b> in the sandbox pointing to <b>SRC</b>. If <b>DST</b> already exists and is a file or symlink, a temporary symlink is created and mounted on top of <b>DST</b>.</dd> 
<dt><b>--write DATA DST</b></dt> 
<dd>Writes the string from <b>DATA</b> to <b>DST</b> in the sandbox.</dd> 
<dt><b>--overlay-lowerdir DIR</b></dt> 
<dd>Adds <b>DIR</b> from the host as a new lower directory for the next overlayfs mount.</dd> 
<dt><b>--overlay-upperdir DIR</b></dt> 
<dd>Sets the upper directory for the next overlayfs mount to <b>DIR</b> from the host. If set to <b>tmpfs</b>, the upperdir and workdir will be subdirectories of a fresh tmpfs mount.</dd> 
<dt><b>--overlay-workdir DIR</b></dt> 
<dd>Sets the working directory for the next overlayfs mount to <b>DIR</b> from the host.</dd> 
<dt><b>--overlay DST</b></dt> 
<dd>Mounts a new overlay filesystem at <b>DST</b> in the sandbox. The lower directories, upper directory and working directory are specified using the <b>--overlay-lowerdir</b>, <b>--overlay-upperdir</b> and <b>--overlay-workdir</b> options respectively. After each <b>--overlay</b> option is parsed, the other overlay options are reset.</dd> 
<dt><b>--unsetenv NAME</b></dt> 
<dd>Unsets the <b>NAME</b> environment variable in the sandbox.</dd> 
<dt><b>--setenv NAME VALUE</b></dt> 
<dd>Sets the <b>NAME</b> environment variable to <b>VALUE</b> in the sandbox</dd> 
<dt><b>--chdir DIR</b></dt> 
<dd>Changes the working directory to <b>DIR</b> in the sandbox.</dd> 
<dt><b>--same-dir</b></dt> 
<dd>Changes to the working directory in the sandbox to the current working directory that <b>mkosi-sandbox</b> is invoked in on the host.</dd> 
<dt><b>--become-root</b></dt> 
<dd>Maps the current user to the root user in the sandbox. If this option is not specified, the current user is mapped to itself in the sandbox. Regardless of whether this option is specified or not, the current user will have a full set of ambient capabilities in the sandbox. This includes <b>CAP_SYS_ADMIN</b> which means that the invoked process in the sandbox will be able to do bind mounts and other operations.</dd>
</dl>
<p>If <b>mkosi-sandbox</b> is invoked as the root user, this option won’t do anything.</p>
<dl> 
<dt><b>--map-foreign</b></dt> 
<dd>Map the foreign UID range in the sandbox. For more information on the foreign UID range, see <a href="https://systemd.io/UIDS-GIDS/">Users, Groups, UIDs and GIDs on systemd Systems</a>.</dd>
</dl>
<p>When running <b>mkosi-sandbox</b> unprivileged, this option requires <b>systemd-nsresourced</b> v260 or newer.</p>
<dl> 
<dt><b>--map-delegate N</b></dt> 
<dd>Map N additional 64K UID/GID ranges in the sandbox.</dd>
</dl>
<p>This is needed to execute <b>systemd-nspawn</b> or any program that tries to allocate a transient UID range via <b>systemd-nsresourced</b> from within the <b>mkosi-sandbox</b> environment. This option requires <b>systemd-nsresourced</b> v260 or newer.</p>
<dl> 
<dt><b>--suppress-chown</b></dt> 
<dd>Specifying this option causes all calls to <b>chown()</b> or similar system calls to become a noop in the sandbox. This is primarily useful when invoking package managers in the sandbox which might try to <b>chown()</b> files to different users or groups which would fail unless <b>mkosi-sandbox</b> is invoked by a privileged user.</dd> 
<dt><b>--suppress-sync</b></dt> 
<dd>Specifying this option causes all calls to <b>sync()</b> or similar system calls to become a noop in the sandbox. This is primarily useful when invoking package managers in the sandbox which might try to <b>sync()</b> files when extracting packages which is unnecessary when building images and slows down execution time significantly.</dd> 
<dt><b>--unshare-net</b></dt> 
<dd>Specifying this option makes <b>mkosi-sandbox</b> unshare a network namespace if possible.</dd> 
<dt><b>--unshare-ipc</b></dt> 
<dd>Specifying this option makes <b>mkosi-sandbox</b> unshare an IPC namespace if possible.</dd> 
<dt><b>--pack-fds</b></dt> 
<dd>Pack inherited file descriptors together starting at file descriptor number 3 and set <b>$LISTEN_FDS</b> to the number of packed file descriptors and <b>$LISTEN_PID</b> to the current process pid.</dd> 
<dt><b>--debug</b></dt> 
<dd>Log various messages describing how the sandbox is set up.</dd> 
<dt><b>--version</b></dt> 
<dd>Show package version.</dd> 
<dt><b>--help</b>, <b>-h</b></dt> 
<dd>Show brief usage information.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Start <b>bash</b> in the current working directory in its own network namespace as the current user.</p>
<dl> 
 
<dd> <pre>mkosi-sandbox --bind / / --same-dir --unshare-net
    </pre> </dd>
</dl>
<p>Run <b>id</b> as the root user in a sandbox with only <b>/usr</b> from the host plus the necessary symlinks to be able to run commands.</p>
<dl> 
 
<dd> <pre>mkosi-sandbox \
    --ro-bind /usr /usr \
    --symlink usr/bin /bin \
    --symlink usr/lib /lib \
    --symlink usr/lib64 /lib64 \
    --symlink usr/sbin /sbin \
    --dev /dev \
    --bind /proc /proc \
    --tmpfs /tmp \
    --become-root \
    id
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>mkosi(1)</b></p>
