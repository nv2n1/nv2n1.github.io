---
title: "linux(4)"
name: "linux"
section: "4"
letter: "l"
url: "/docs/linux/man/4-linux/"
description: "linux – Linux ABI support"
---

<p><code>linux</code> – Linux ABI support</p> <h2>SYNOPSIS</h2>
<p>To compile support for this ABI into an i386 kernel place the following line in your kernel configuration file:</p><p>options COMPAT_LINUX</p><p>for an amd64 kernel use:</p><p>options COMPAT_LINUX32</p><p>Alternatively, to load the ABI as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>linux_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>linux</code> module provides limited Linux ABI (application binary interface) compatibility, making it possible to run many unmodified Linux applications and libraries without the need for virtualization or emulation. Some of the facilities provided are:</p>
<ul> <li>An image activator for correctly branded <a href="/docs/linux/man/5-elf/">elf</a>(5) executable images</li> <li>Special signal handling for activated images</li> <li>Linux to native system call translation</li> <li>Linux-specific system calls</li>
</ul>
<p>Note that dynamically linked Linux executables will require a suitable environment in /compat/linux. This includes native Linux shared libraries, and Linux-specific virtual filesystems. To set it up, install the emulators/linux_base-c7 port or the linux_base-c7 package, and add the following line to the rc.conf(5) file:</p>

<p><code>linux_enable=&quot;YES&quot;</code></p>
<p>To avoid mounting Linux-specific filesystems at startup, also add the following line:</p>

<p><code>linux_mounts_enable=&quot;NO&quot;</code></p> <h2>SYSCTL VARIABLES</h2>
<p>The following variables are available as both <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) variables and loader(8) tunables:</p>
<dl> 
<dt><var>compat.linux.debug</var></dt> 
<dd>Enable debugging messages. Set to 0 to silence them. Defaults to 1.</dd> 
<dt><var>compat.linux.default_openfiles</var></dt> 
<dd>Default soft openfiles resource limit for Linux applications. Set to -1 to disable the limit. Defaults to 1024.</dd> 
<dt><var>compat.linux.emul_path</var></dt> 
<dd>Path to the Linux run-time environment. Defaults to /compat/linux.</dd> 
<dt><var>compat.linux.osname</var></dt> 
<dd>Linux kernel operating system name.</dd> 
<dt><var>compat.linux.osrelease</var></dt> 
<dd>Linux kernel operating system release. Changing this to something else is discouraged on non-development systems, because it may change the way Linux programs work. Recent versions of GNU libc are known to use different syscalls depending on the value of this sysctl.</dd> 
<dt><var>compat.linux.oss_version</var></dt> 
<dd>Linux Open Sound System version.</dd> 
<dt><var>compat.linux.preserve_vstatus</var></dt> 
<dd>When set to 1, it prevents Linux applications from resetting the termios(4) VSTATUS setting. From a user perspective, this makes <var>SIGINFO</var> work for Linux executables. Defaults to 0.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/compat/linux</dt> 
<dd>minimal Linux run-time environment</dd> 
<dt>/compat/linux/dev</dt> 
<dd>device file system, see devfs(5)</dd> 
<dt>/compat/linux/dev/fd</dt> 
<dd>file descriptor file system mounted with the <code>linrdlnk</code> option, see fdescfs(5)</dd> 
<dt>/compat/linux/dev/shm</dt> 
<dd>in-memory file system, see <a href="/docs/linux/man/5-tmpfs/">tmpfs</a>(5)</dd> 
<dt>/compat/linux/proc</dt> 
<dd>Linux process file system, see linprocfs(5)</dd> 
<dt>/compat/linux/sys</dt> 
<dd>Linux kernel objects file system, see linsysfs(5)</dd>
</dl> <h2>SEE ALSO</h2>
<p>brandelf(1), pty(4), <a href="/docs/linux/man/5-elf/">elf</a>(5), fdescfs(5), linprocfs(5), linsysfs(5), <a href="/docs/linux/man/5-tmpfs/">tmpfs</a>(5)</p> <h2>HISTORY</h2>
<p>Linux ABI support first appeared in FreeBSD 2.1.</p> <h2>BUGS</h2>
<p>Support for some of the Linux-specific system calls and system call arguments is missing.</p>
