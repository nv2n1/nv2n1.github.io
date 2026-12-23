---
title: "proc_pid_root(5)"
name: "proc_pid_root"
section: "5"
letter: "p"
url: "/docs/linux/man/5-proc_pid_root/"
description: "/proc/pid/root/ – symbolic link to root directory"
---

<p>/proc/pid/root/ – symbolic link to root directory</p> <h2>DESCRIPTION</h2>
<dl> 
<dt><i>/proc/</i>pid<i>/root/</i></dt> 
<dd>UNIX and Linux support the idea of a per-process root of the filesystem, set by the <b><a href="/docs/linux/man/2-chroot/">chroot</a></b>(2) system call. This file is a symbolic link that points to the process's root directory, and behaves in the same way as <i>exe</i>, and <i>fd/*</i>.</dd>
<dd>Note however that this file is not merely a symbolic link. It provides the same view of the filesystem (including namespaces and the set of per-process mounts) as the process itself. An example illustrates this point. In one terminal, we start a shell in new user and mount namespaces, and in that shell we create some new mounts:</dd> 
 
<dd><pre>$<b> PS1='sh1# ' unshare -Urnm</b>;
sh1#<b> mount -t tmpfs tmpfs /etc</b>;  # Mount empty tmpfs at /etc
sh1#<b> mount --bind /usr /dev</b>;     # Mount /usr at /dev
sh1#<b> echo $$</b>;
27123
    </pre> </dd> 
 
<dd>In a second terminal window, in the initial mount namespace, we look at the contents of the corresponding mounts in the initial and new namespaces:</dd> 
 
<dd><pre>$<b> PS1='sh2# ' sudo sh</b>;
sh2#<b> ls /etc | wc -l</b>;                  # In initial NS
309
sh2#<b> ls /proc/27123/root/etc | wc -l</b>;  # /etc in other NS
0                                     # The empty tmpfs dir
sh2#<b> ls /dev | wc -l</b>;                  # In initial NS
205
sh2#<b> ls /proc/27123/root/dev | wc -l</b>;  # /dev in other NS
11                                    # Actually bind
                                      # mounted to /usr
sh2#<b> ls /usr | wc -l</b>;                  # /usr in initial NS
11
    </pre> </dd> 
 
<dd>In a multithreaded process, the contents of the <i>/proc/</i>pid<i>/root</i> symbolic link are not available if the main thread has already terminated (typically by calling <b><a href="/docs/linux/man/3-pthread_exit/">pthread_exit</a></b>(3)).</dd> 
 
<dd>Permission to dereference or read (<b><a href="/docs/linux/man/2-readlink/">readlink</a></b>(2)) this symbolic link is governed by a ptrace access mode <b>PTRACE_MODE_READ_FSCREDS</b> check; see <b><a href="/docs/linux/man/2-ptrace/">ptrace</a></b>(2).</dd></dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-proc/">proc</a></b>(5)</p>
