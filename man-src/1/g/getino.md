---
title: "getino(1)"
name: "getino"
section: "1"
letter: "g"
url: "/docs/linux/man/1-getino/"
description: "getino – print the unique inode number associated to a process file descriptor or namespace for a given PID"
---

<p>getino – print the unique inode number associated to a process file descriptor or namespace for a given PID</p> <h2>SYNOPSIS</h2>
<p>getino [--pidfs|--cgroupns|--ipcns|--netns|--mntns|--pidns|--timens|--userns|--utsns] [--print-pid|-p] PID[:inode]...</p><p>getino [--print-pid|-p] PID[:inode]...</p><p>getino PID[:inode]...</p><h2>DESCRIPTION</h2>
<p><b>getino</b> is a simple command that prints the inode numbers associated with the process file descriptor (pidfd) or namespace for all PIDs passed to it as arguments.</p>
<p>The kernel guarantees that the inode number associated with a process’s file descriptor is exempt from reuse during the current boot cycle; therefore, a process can be uniquely identified by its PID and the inode number, conveniently so with the format '<i>PID:inode</i>'. As an example, this enables race-free signalling of processes with <b><a href="/docs/linux/man/1-kill/">kill</a></b>(1), which accepts the aforementioned <i>PID</i> format.</p>
<p>Inode numbers associated with a namespace for a given process are essentially namespace IDs, identical to the inode number reported by /proc/pid/ns/<i>nstype</i>, see <b><a href="/docs/linux/man/7-namespaces/">namespaces</a></b>(7) for more details.</p> <h2>OPTIONS</h2>
<p><b>-p</b>, <b>--print-pid</b></p>
<p>Print both the PID and pidfd/namespace inode separated by a colon ':', in respective order. This format convention can be used to address processes in a race-free manner, e.g. for signalling with the <b><a href="/docs/linux/man/1-kill/">kill</a></b>(1) command.</p>
<p><b>--pidfs</b></p>
<p>Print the unique inode number for a process’s pidfs file descriptor.</p>
<p><b>--cgroupns</b></p>
<p>Print the unique cgroup namespace inode number. See <b><a href="/docs/linux/man/7-cgroup_namespaces/">cgroup_namespaces</a></b>(7)</p>
<p><b>--ipcns</b></p>
<p>Print the unique ipc namespace inode number. See <b><a href="/docs/linux/man/7-ipc_namespaces/">ipc_namespaces</a></b>(7)</p>
<p><b>--netns</b></p>
<p>Print the unique network namespace inode number. See <b><a href="/docs/linux/man/7-network_namespaces/">network_namespaces</a></b>(7)</p>
<p><b>--mntns</b></p>
<p>Print the unique mount namespace inode number. See <b><a href="/docs/linux/man/7-mount_namespaces/">mount_namespaces</a></b>(7)</p>
<p><b>--pidns</b></p>
<p>Print the unique pid namespace inode number. See <b><a href="/docs/linux/man/7-pid_namespaces/">pid_namespaces</a></b>(7)</p>
<p><b>--timens</b></p>
<p>Print the unique time namespace inode number. See <b><a href="/docs/linux/man/7-time_namespaces/">time_namespaces</a></b>(7)</p>
<p><b>--userns</b></p>
<p>Print the unique user namespace inode number. See <b><a href="/docs/linux/man/7-user_namespaces/">user_namespaces</a></b>(7)</p>
<p><b>--utsns</b></p>
<p>Print the unique uts namespace inode number. See <b><a href="/docs/linux/man/7-uts_namespaces/">uts_namespaces</a></b>(7)</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Display help text and exit.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Display version and exit.</p> <h2>EXIT STATUS</h2>
<p><b>getino</b> has the following exit status values:</p>
<p><b>0</b></p>
<p>success</p>
<p><b>1</b></p>
<p>unspecified failure</p> <h2>NOTES</h2>
<p><b>getino</b> requires support for the pidfs pseudo-filesystem (introduced in Linux version 6.9), to retrieve a valid inode for a process file descriptor.</p> <h2>AUTHORS</h2>
<p><i>Christian Goeschel Ndjomouo</i> &lt;cgoesc2@wgu.edu&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-kill/">kill</a></b>(1) <b><a href="/docs/linux/man/2-pidfd_open/">pidfd_open</a>(2)</b> <b><a href="/docs/linux/man/7-namespaces/">namespaces</a>(7)</b></p> <h2>REPORTING BUGS</h2>
<p>For bug reports, use the <i>issue tracker</i> &lt;https://github.com/util-linux/util-linux/issues&gt;.</p> <h2>AVAILABILITY</h2>
<p>The <b>getino</b> command is part of the util-linux package which can be downloaded from <i>Linux Kernel Archive</i> &lt;https://www.kernel.org/pub/linux/utils/util-linux/&gt;.</p>
