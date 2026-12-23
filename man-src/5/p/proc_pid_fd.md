---
title: "proc_pid_fd(5)"
name: "proc_pid_fd"
section: "5"
letter: "p"
url: "/docs/linux/man/5-proc_pid_fd/"
description: "/proc/pid/fd/ – file descriptors"
---

<p>/proc/pid/fd/ – file descriptors</p> <h2>DESCRIPTION</h2>
<dl> 
<dt><i>/proc/</i>pid<i>/fd/</i></dt> 
<dd>This is a subdirectory containing one entry for each file which the process has open, named by its file descriptor, and which is a symbolic link to the actual file. Thus, 0 is standard input, 1 standard output, 2 standard error, and so on.</dd>
<dd>For file descriptors for pipes and sockets, the entries will be symbolic links whose content is the file type with the inode. A <b><a href="/docs/linux/man/2-readlink/">readlink</a></b>(2) call on this file returns a string in the format:</dd> 
 
<dd><pre><i>type</i>:[<i>inode</i>]
    </pre> </dd> 
 
<dd>For example, <i>socket:[2248868]</i> will be a socket and its inode is 2248868. For sockets, that inode can be used to find more information in one of the files under <i>/proc/net/</i>.</dd> 
 
<dd>For file descriptors that have no corresponding inode (e.g., file descriptors produced by <b><a href="/docs/linux/man/2-bpf/">bpf</a></b>(2), <b><a href="/docs/linux/man/2-epoll_create/">epoll_create</a></b>(2), <b><a href="/docs/linux/man/2-eventfd/">eventfd</a></b>(2), <b><a href="/docs/linux/man/2-inotify_init/">inotify_init</a></b>(2), <b><a href="/docs/linux/man/2-perf_event_open/">perf_event_open</a></b>(2), <b><a href="/docs/linux/man/2-signalfd/">signalfd</a></b>(2), <b><a href="/docs/linux/man/2-timerfd_create/">timerfd_create</a></b>(2), and <b><a href="/docs/linux/man/2-userfaultfd/">userfaultfd</a></b>(2)), the entry will be a symbolic link with contents of the form</dd> 
 
<dd><pre>anon_inode:<i>file-type</i>
    </pre> </dd> 
 
<dd>In many cases (but not all), the <i>file-type</i> is surrounded by square brackets.</dd> 
 
<dd>For example, an epoll file descriptor will have a symbolic link whose content is the string <i>anon_inode:[eventpoll]</i>.</dd> 
 
<dd>In a multithreaded process, the contents of this directory are not available if the main thread has already terminated (typically by calling <b><a href="/docs/linux/man/3-pthread_exit/">pthread_exit</a></b>(3)).</dd> 
 
<dd>Programs that take a filename as a command-line argument, but don't take input from standard input if no argument is supplied, and programs that write to a file named as a command-line argument, but don't send their output to standard output if no argument is supplied, can nevertheless be made to use standard input or standard output by using <i>/proc/</i>pid<i>/fd</i> files as command-line arguments. For example, assuming that <i>-i</i> is the flag designating an input file and <i>-o</i> is the flag designating an output file:</dd> 
 
<dd><pre>$<b> foobar -i /proc/self/fd/0 -o /proc/self/fd/1 ...</b>
    </pre> </dd> 
 
<dd>and you have a working filter.</dd> 
 
<dd><i>/proc/self/fd/N</i> is approximately the same as <i>/dev/fd/N</i> in some UNIX and UNIX-like systems. Most Linux MAKEDEV scripts symbolically link <i>/dev/fd</i> to <i>/proc/self/fd</i>, in fact.</dd> 
 
<dd>Most systems provide symbolic links <i>/dev/stdin</i>, <i>/dev/stdout</i>, and <i>/dev/stderr</i>, which respectively link to the files <i>0</i>, <i>1</i>, and <i>2</i> in <i>/proc/self/fd</i>. Thus the example command above could be written as:</dd> 
 
<dd><pre>$<b> foobar -i /dev/stdin -o /dev/stdout ...</b>
    </pre> </dd> 
 
<dd>Permission to dereference or read (<b><a href="/docs/linux/man/2-readlink/">readlink</a></b>(2)) the symbolic links in this directory is governed by a ptrace access mode <b>PTRACE_MODE_READ_FSCREDS</b> check; see <b><a href="/docs/linux/man/2-ptrace/">ptrace</a></b>(2).</dd> 
 
<dd>Note that for file descriptors referring to inodes (pipes and sockets, see above), those inodes still have permission bits and ownership information distinct from those of the <i>/proc/</i>pid<i>/fd</i> entry, and that the owner may differ from the user and group IDs of the process. An unprivileged process may lack permissions to open them, as in this example:</dd> 
 
<dd><pre>$<b> echo test | sudo -u nobody cat</b>
test
$<b> echo test | sudo -u nobody cat /proc/self/fd/0</b>
cat: /proc/self/fd/0: Permission denied
    </pre> </dd> 
 
<dd>File descriptor 0 refers to the pipe created by the shell and owned by that shell's user, which is not <i>nobody</i>, so <b>cat</b> does not have permission to create a new file descriptor to read from that inode, even though it can still read from its existing file descriptor 0.</dd></dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-proc/">proc</a></b>(5)</p>
