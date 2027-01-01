---
title: "errno(2)"
name: "errno"
section: "2"
letter: "e"
url: "/docs/linux/man/2-errno/"
description: "intro – introduction to system calls and error numbers"
---

<p><code>intro</code> – introduction to system calls and error numbers</p> <h2>LIBRARY</h2>
<p>Standard C Library (libc, -lc)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;errno.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This section provides an overview of the system calls, their error returns, and other common definitions and concepts.</p> <h2>RETURN VALUES</h2>
<p>Nearly all of the system calls provide an error number referenced via the external identifier errno. This identifier is defined in <code>&lt;sys/errno.h&gt;</code> as</p>

<p><code>extern int * __error();</code></p>
<p><code>#define errno (* __error())</code></p>
<p>The <var>__error()</var> function returns a pointer to a field in the thread specific structure for threads other than the initial thread. For the initial thread and non-threaded processes, <var>__error()</var> returns a pointer to a global <var>errno</var> variable that is compatible with the previous definition.</p>
<p>When a system call detects an error, it returns an integer value indicating failure (usually -1) and sets the variable <var>errno</var> accordingly. (This allows interpretation of the failure on receiving a -1 and to take action accordingly.) Successful calls never set <var>errno</var>; once set, it remains until another error occurs. It should only be examined after an error. Note that a number of system calls overload the meanings of these error numbers, and that the meanings must be interpreted according to the type and circumstances of the call.</p>
<p>The following is a complete list of the errors and their names as given in <code>&lt;sys/errno.h&gt;</code>.</p>
<dl> 
<dt><code>0</code> <i>Undefined error: 0</i>.</dt> 
<dd>Not used.</dd> 
<dt><code>1 EPERM</code> <i>Operation not permitted</i>.</dt> 
<dd>An attempt was made to perform an operation limited to processes with appropriate privileges or to the owner of a file or other resources.</dd> 
<dt><code>2 ENOENT</code> <i>No such file or directory</i>.</dt> 
<dd>A component of a specified pathname did not exist, or the pathname was an empty string.</dd> 
<dt><code>3 ESRCH</code> <i>No such process</i>.</dt> 
<dd>No process could be found corresponding to that specified by the given process ID.</dd> 
<dt><code>4 EINTR</code> <i>Interrupted system call</i>.</dt> 
<dd>An asynchronous signal (such as <code>SIGINT</code> or <code>SIGQUIT</code>) was caught by the process during the execution of an interruptible function. If the signal handler performs a normal return, the interrupted system call will seem to have returned the error condition.</dd> 
<dt><code>5 EIO</code> <i>Input/output error</i>.</dt> 
<dd>Some physical input or output error occurred. This error will not be reported until a subsequent operation on the same file descriptor and may be lost (over written) by any subsequent errors.</dd> 
<dt><code>6 ENXIO</code> <i>Device not configured</i>.</dt> 
<dd>Input or output on a special file referred to a device that did not exist, or made a request beyond the limits of the device. This error may also occur when, for example, a tape drive is not online or no disk pack is loaded on a drive.</dd> 
<dt><code>7 E2BIG</code> <i>Argument list too long</i>.</dt> 
<dd>The number of bytes used for the argument and environment list of the new process exceeded the current limit (<code>NCARGS</code> in <code>&lt;sys/param.h&gt;</code>).</dd> 
<dt><code>8 ENOEXEC</code> <i>Exec format error</i>.</dt> 
<dd>A request was made to execute a file that, although it has the appropriate permissions, was not in the format required for an executable file.</dd> 
<dt><code>9 EBADF</code> <i>Bad file descriptor</i>.</dt> 
<dd>A file descriptor argument was out of range, referred to no open file, or a read (write) request was made to a file that was only open for writing (reading).</dd> 
<dt><code>10 ECHILD</code> <i>No child processes</i>.</dt> 
<dd>A <a href="/docs/linux/man/2-wait/">wait</a>(2) or <a href="/docs/linux/man/2-waitpid/">waitpid</a>(2) function was executed by a process that had no existing or unwaited-for child processes.</dd> 
<dt><code>11 EDEADLK</code> <i>Resource deadlock avoided</i>.</dt> 
<dd>An attempt was made to lock a system resource that would have resulted in a deadlock situation.</dd> 
<dt><code>12 ENOMEM</code> <i>Cannot allocate memory</i>.</dt> 
<dd>The new process image required more memory than was allowed by the hardware or by system-imposed memory management constraints. A lack of swap space is normally temporary; however, a lack of core is not. Soft limits may be increased to their corresponding hard limits.</dd> 
<dt><code>13 EACCES</code> <i>Permission denied</i>.</dt> 
<dd>An attempt was made to access a file in a way forbidden by its file access permissions.</dd> 
<dt><code>14 EFAULT</code> <i>Bad address</i>.</dt> 
<dd>The system detected an invalid address in attempting to use an argument of a call.</dd> 
<dt><code>15 ENOTBLK</code> <i>Block device required</i>.</dt> 
<dd>A block device operation was attempted on a non-block device or file.</dd> 
<dt><code>16 EBUSY</code> <i>Device busy</i>.</dt> 
<dd>An attempt to use a system resource which was in use at the time in a manner which would have conflicted with the request.</dd> 
<dt><code>17 EEXIST</code> <i>File exists</i>.</dt> 
<dd>An existing file was mentioned in an inappropriate context, for instance, as the new link name in a <a href="/docs/linux/man/2-link/">link</a>(2) system call.</dd> 
<dt><code>18 EXDEV</code> <i>Cross-device link</i>.</dt> 
<dd>A hard link to a file on another file system was attempted.</dd> 
<dt><code>19 ENODEV</code> <i>Operation not supported by device</i>.</dt> 
<dd>An attempt was made to apply an inappropriate function to a device, for example, trying to read a write-only device such as a printer.</dd> 
<dt><code>20 ENOTDIR</code> <i>Not a directory</i>.</dt> 
<dd>A component of the specified pathname existed, but it was not a directory, when a directory was expected.</dd> 
<dt><code>21 EISDIR</code> <i>Is a directory</i>.</dt> 
<dd>An attempt was made to open a directory with write mode specified.</dd> 
<dt><code>22 EINVAL</code> <i>Invalid argument</i>.</dt> 
<dd>Some invalid argument was supplied. (For example, specifying an undefined signal to a <a href="/docs/linux/man/3-signal/">signal</a>(3) function or a <a href="/docs/linux/man/2-kill/">kill</a>(2) system call).</dd> 
<dt><code>23 ENFILE</code> <i>Too many open files in system</i>.</dt> 
<dd>Maximum number of open files allowable on the system has been reached and requests for an open cannot be satisfied until at least one has been closed.</dd> 
<dt><code>24 EMFILE</code> <i>Too many open files</i>.</dt> 
<dd>Maximum number of file descriptors allowable in the process has been reached and requests for an open cannot be satisfied until at least one has been closed. The <a href="/docs/linux/man/2-getdtablesize/">getdtablesize</a>(2) system call will obtain the current limit.</dd> 
<dt><code>25 ENOTTY</code> <i>Inappropriate ioctl for device</i>.</dt> 
<dd>A control function (see <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2)) was attempted for a file or special device for which the operation was inappropriate.</dd> 
<dt><code>26 ETXTBSY</code> <i>Text file busy</i>.</dt> 
<dd>The new process was a pure procedure (shared text) file which was open for writing by another process, or while the pure procedure file was being executed an <a href="/docs/linux/man/2-open/">open</a>(2) call requested write access.</dd> 
<dt><code>27 EFBIG</code> <i>File too large</i>.</dt> 
<dd>The size of a file exceeded the maximum.</dd> 
<dt><code>28 ENOSPC</code> <i>No space left on device</i>.</dt> 
<dd>A <a href="/docs/linux/man/2-write/">write</a>(2) to an ordinary file, the creation of a directory or symbolic link, or the creation of a directory entry failed because no more disk blocks were available on the file system, or the allocation of an inode for a newly created file failed because no more inodes were available on the file system.</dd> 
<dt><code>29 ESPIPE</code> <i>Illegal seek</i>.</dt> 
<dd>An <a href="/docs/linux/man/2-lseek/">lseek</a>(2) system call was issued on a socket, pipe or FIFO.</dd> 
<dt><code>30 EROFS</code> <i>Read-only file system</i>.</dt> 
<dd>An attempt was made to modify a file or directory on a file system that was read-only at the time.</dd> 
<dt><code>31 EMLINK</code> <i>Too many links</i>.</dt> 
<dd>Maximum allowable hard links to a single file has been exceeded (limit of 32767 hard links per file).</dd> 
<dt><code>32 EPIPE</code> <i>Broken pipe</i>.</dt> 
<dd>A write on a pipe, socket or FIFO for which there is no process to read the data.</dd> 
<dt><code>33 EDOM</code> <i>Numerical argument out of domain</i>.</dt> 
<dd>A numerical input argument was outside the defined domain of the mathematical function.</dd> 
<dt><code>34 ERANGE</code> <i>Result too large</i>.</dt> 
<dd>A numerical result of the function was too large to fit in the available space (perhaps exceeded precision).</dd> 
<dt><code>35 EAGAIN</code> <i>Resource temporarily unavailable</i>.</dt> 
<dd>This is a temporary condition and later calls to the same routine may complete normally.</dd> 
<dt><code>36 EINPROGRESS</code> <i>Operation now in progress</i>.</dt> 
<dd>An operation that takes a long time to complete (such as a <a href="/docs/linux/man/2-connect/">connect</a>(2)) was attempted on a non-blocking object (see <a href="/docs/linux/man/2-fcntl/">fcntl</a>(2)).</dd> 
<dt><code>37 EALREADY</code> <i>Operation already in progress</i>.</dt> 
<dd>An operation was attempted on a non-blocking object that already had an operation in progress.</dd> 
<dt><code>38 ENOTSOCK</code> <i>Socket operation on non-socket</i>.</dt> 
<dd>Self-explanatory.</dd> 
<dt><code>39 EDESTADDRREQ</code> <i>Destination address required</i>.</dt> 
<dd>A required address was omitted from an operation on a socket.</dd> 
<dt><code>40 EMSGSIZE</code> <i>Message too long</i>.</dt> 
<dd>A message sent on a socket was larger than the internal message buffer or some other network limit.</dd> 
<dt><code>41 EPROTOTYPE</code> <i>Protocol wrong type for socket</i>.</dt> 
<dd>A protocol was specified that does not support the semantics of the socket type requested. For example, you cannot use the ARPA Internet UDP protocol with type <code>SOCK_STREAM</code>.</dd> 
<dt><code>42 ENOPROTOOPT</code> <i>Protocol not available</i>.</dt> 
<dd>A bad option or level was specified in a <a href="/docs/linux/man/2-getsockopt/">getsockopt</a>(2) or <a href="/docs/linux/man/2-setsockopt/">setsockopt</a>(2) call.</dd> 
<dt><code>43 EPROTONOSUPPORT</code> <i>Protocol not supported</i>.</dt> 
<dd>The protocol has not been configured into the system or no implementation for it exists.</dd> 
<dt><code>44 ESOCKTNOSUPPORT</code> <i>Socket type not supported</i>.</dt> 
<dd>The support for the socket type has not been configured into the system or no implementation for it exists.</dd> 
<dt><code>45 EOPNOTSUPP</code> <i>Operation not supported</i>.</dt> 
<dd>The attempted operation is not supported for the type of object referenced. Usually this occurs when a file descriptor refers to a file or socket that cannot support this operation, for example, trying to <i>accept</i> a connection on a datagram socket.</dd> 
<dt><code>46 EPFNOSUPPORT</code> <i>Protocol family not supported</i>.</dt> 
<dd>The protocol family has not been configured into the system or no implementation for it exists.</dd> 
<dt><code>47 EAFNOSUPPORT</code> <i>Address family not supported by protocol family</i>.</dt> 
<dd>An address incompatible with the requested protocol was used. For example, you should not necessarily expect to be able to use NS addresses with ARPA Internet protocols.</dd> 
<dt><code>48 EADDRINUSE</code> <i>Address already in use</i>.</dt> 
<dd>Only one usage of each address is normally permitted.</dd> 
<dt><code>49 EADDRNOTAVAIL</code> <i>Can't assign requested address</i>.</dt> 
<dd>Normally results from an attempt to create a socket with an address not on this machine.</dd> 
<dt><code>50 ENETDOWN</code> <i>Network is down</i>.</dt> 
<dd>A socket operation encountered a dead network.</dd> 
<dt><code>51 ENETUNREACH</code> <i>Network is unreachable</i>.</dt> 
<dd>A socket operation was attempted to an unreachable network.</dd> 
<dt><code>52 ENETRESET</code> <i>Network dropped connection on reset</i>.</dt> 
<dd>The host you were connected to crashed and rebooted.</dd> 
<dt><code>53 ECONNABORTED</code> <i>Software caused connection abort</i>.</dt> 
<dd>A connection abort was caused internal to your host machine.</dd> 
<dt><code>54 ECONNRESET</code> <i>Connection reset by peer</i>.</dt> 
<dd>A connection was forcibly closed by a peer. This normally results from a loss of the connection on the remote socket due to a timeout or a reboot.</dd> 
<dt><code>55 ENOBUFS</code> <i>No buffer space available</i>.</dt> 
<dd>An operation on a socket or pipe was not performed because the system lacked sufficient buffer space or because a queue was full.</dd> 
<dt><code>56 EISCONN</code> <i>Socket is already connected</i>.</dt> 
<dd>A <a href="/docs/linux/man/2-connect/">connect</a>(2) request was made on an already connected socket; or, a <a href="/docs/linux/man/2-sendto/">sendto</a>(2) or <a href="/docs/linux/man/2-sendmsg/">sendmsg</a>(2) request on a connected socket specified a destination when already connected.</dd> 
<dt><code>57 ENOTCONN</code> <i>Socket is not connected</i>.</dt> 
<dd>An request to send or receive data was disallowed because the socket was not connected and (when sending on a datagram socket) no address was supplied.</dd> 
<dt><code>58 ESHUTDOWN</code> <i>Can't send after socket shutdown</i>.</dt> 
<dd>A request to send data was disallowed because the socket had already been shut down with a previous <a href="/docs/linux/man/2-shutdown/">shutdown</a>(2) call.</dd> 
<dt><code>60 ETIMEDOUT</code> <i>Operation timed out</i>.</dt> 
<dd>A <a href="/docs/linux/man/2-connect/">connect</a>(2) or <a href="/docs/linux/man/2-send/">send</a>(2) request failed because the connected party did not properly respond after a period of time. (The timeout period is dependent on the communication protocol.)</dd> 
<dt><code>61 ECONNREFUSED</code> <i>Connection refused</i>.</dt> 
<dd>No connection could be made because the target machine actively refused it. This usually results from trying to connect to a service that is inactive on the foreign host.</dd> 
<dt><code>62 ELOOP</code> <i>Too many levels of symbolic links</i>.</dt> 
<dd>A path name lookup involved more than 32 (<code>MAXSYMLINKS</code>) symbolic links.</dd> 
<dt><code>63 ENAMETOOLONG</code> <i>File name too long</i>.</dt> 
<dd>A component of a path name exceeded {<code>NAME_MAX</code>} characters, or an entire path name exceeded {<code>PATH_MAX</code>} characters. (See also the description of <code>_PC_NO_TRUNC</code> in pathconf(2).)</dd> 
<dt><code>64 EHOSTDOWN</code> <i>Host is down</i>.</dt> 
<dd>A socket operation failed because the destination host was down.</dd> 
<dt><code>65 EHOSTUNREACH</code> <i>No route to host</i>.</dt> 
<dd>A socket operation was attempted to an unreachable host.</dd> 
<dt><code>66 ENOTEMPTY</code> <i>Directory not empty</i>.</dt> 
<dd>A directory with entries other than ‘<code>.</code>’ and ‘<code>..</code>’ was supplied to a remove directory or rename call.</dd> 
<dt><code>67 EPROCLIM</code> <i>Too many processes</i>.</dt> 
 
<dt><code>68 EUSERS</code> <i>Too many users</i>.</dt> 
<dd>The quota system ran out of table entries.</dd> 
<dt><code>69 EDQUOT</code> <i>Disc quota exceeded</i>.</dt> 
<dd>A <a href="/docs/linux/man/2-write/">write</a>(2) to an ordinary file, the creation of a directory or symbolic link, or the creation of a directory entry failed because the user's quota of disk blocks was exhausted, or the allocation of an inode for a newly created file failed because the user's quota of inodes was exhausted.</dd> 
<dt><code>70 ESTALE</code> <i>Stale NFS file handle</i>.</dt> 
<dd>An attempt was made to access an open file (on an NFS file system) which is now unavailable as referenced by the file descriptor. This may indicate the file was deleted on the NFS server or some other catastrophic event occurred.</dd> 
<dt><code>72 EBADRPC</code> <i>RPC struct is bad</i>.</dt> 
<dd>Exchange of RPC information was unsuccessful.</dd> 
<dt><code>73 ERPCMISMATCH</code> <i>RPC version wrong</i>.</dt> 
<dd>The version of RPC on the remote peer is not compatible with the local version.</dd> 
<dt><code>74 EPROGUNAVAIL</code> <i>RPC prog. not avail</i>.</dt> 
<dd>The requested program is not registered on the remote host.</dd> 
<dt><code>75 EPROGMISMATCH</code> <i>Program version wrong</i>.</dt> 
<dd>The requested version of the program is not available on the remote host (RPC).</dd> 
<dt><code>76 EPROCUNAVAIL</code> <i>Bad procedure for program</i>.</dt> 
<dd>An RPC call was attempted for a procedure which does not exist in the remote program.</dd> 
<dt><code>77 ENOLCK</code> <i>No locks available</i>.</dt> 
<dd>A system-imposed limit on the number of simultaneous file locks was reached.</dd> 
<dt><code>78 ENOSYS</code> <i>Function not implemented</i>.</dt> 
<dd>Attempted a system call that is not available on this system.</dd> 
<dt><code>79 EFTYPE</code> <i>Inappropriate file type or format</i>.</dt> 
<dd>The file was the wrong type for the operation, or a data file had the wrong format.</dd> 
<dt><code>80 EAUTH</code> <i>Authentication error</i>.</dt> 
<dd>Attempted to use an invalid authentication ticket to mount a NFS file system.</dd> 
<dt><code>81 ENEEDAUTH</code> <i>Need authenticator</i>.</dt> 
<dd>An authentication ticket must be obtained before the given NFS file system may be mounted.</dd> 
<dt><code>82 EIDRM</code> <i>Identifier removed</i>.</dt> 
<dd>An IPC identifier was removed while the current process was waiting on it.</dd> 
<dt><code>83 ENOMSG</code> <i>No message of desired type</i>.</dt> 
<dd>An IPC message queue does not contain a message of the desired type, or a message catalog does not contain the requested message.</dd> 
<dt><code>84 EOVERFLOW</code> <i>Value too large to be stored in data type</i>.</dt> 
<dd>A numerical result of the function was too large to be stored in the caller provided space.</dd> 
<dt><code>85 ECANCELED</code> <i>Operation canceled</i>.</dt> 
<dd>The scheduled operation was canceled.</dd> 
<dt><code>86 EILSEQ</code> <i>Illegal byte sequence</i>.</dt> 
<dd>While decoding a multibyte character the function came along an invalid or an incomplete sequence of bytes or the given wide character is invalid.</dd> 
<dt><code>87 ENOATTR</code> <i>Attribute not found</i>.</dt> 
<dd>The specified extended attribute does not exist.</dd> 
<dt><code>88 EDOOFUS</code> <i>Programming error</i>.</dt> 
<dd>A function or API is being abused in a way which could only be detected at run-time.</dd> 
<dt><code>89 EBADMSG</code> <i>Bad message</i>.</dt> 
<dd>A corrupted message was detected.</dd> 
<dt><code>90 EMULTIHOP</code> <i>Multihop attempted</i>.</dt> 
<dd>This error code is unused, but present for compatibility with other systems.</dd> 
<dt><code>91 ENOLINK</code> <i>Link has been severed</i>.</dt> 
<dd>This error code is unused, but present for compatibility with other systems.</dd> 
<dt><code>92 EPROTO</code> <i>Protocol error</i>.</dt> 
<dd>A device or socket encountered an unrecoverable protocol error.</dd> 
<dt><code>93 ENOTCAPABLE</code> <i>Capabilities insufficient</i>.</dt> 
<dd>An operation on a capability file descriptor requires greater privilege than the capability allows.</dd> 
<dt><code>94 ECAPMODE</code> <i>Not permitted in capability mode</i>.</dt> 
<dd>The system call or operation is not permitted for capability mode processes.</dd> 
<dt><code>95 ENOTRECOVERABLE</code> <i>State not recoverable</i>.</dt> 
<dd>The state protected by a robust mutex is not recoverable.</dd> 
<dt><code>96 EOWNERDEAD</code> <i>Previous owner died</i>.</dt> 
<dd>The owner of a robust mutex terminated while holding the mutex lock.</dd> 
<dt><code>97 EINTEGRITY</code> <i>Integrity check failed</i>.</dt> 
<dd>An integrity check such as a check-hash or a cross-correlation failed. The integrity error falls between <code>EINVAL</code> that identifies errors in parameters to a system call and <code>EIO</code> that identifies errors with the underlying storage media. It is typically raised by intermediate kernel layers such as a filesystem or an in-kernel GEOM subsystem when they detect inconsistencies. Uses include allowing the <a href="/docs/linux/man/8-mount/">mount</a>(8) command to return a different exit value to automate the running of <a href="/docs/linux/man/8-fsck/">fsck</a>(8) during a system boot.</dd>
</dl> <h2>DEFINITIONS</h2>
<dl> 
<dt>Process ID.</dt> 
<dd>Each active process in the system is uniquely identified by a non-negative integer called a process ID. The range of this ID is from 0 to 99999.</dd> 
<dt>Parent process ID</dt> 
<dd>A new process is created by a currently active process (see <a href="/docs/linux/man/2-fork/">fork</a>(2)). The parent process ID of a process is initially the process ID of its creator. If the creating process exits, the parent process ID of each child is set to the ID of the calling process's reaper (see procctl(2)), normally <a href="/docs/linux/man/8-init/">init</a>(8).</dd> 
<dt>Process Group</dt> 
<dd>Each active process is a member of a process group that is identified by a non-negative integer called the process group ID. This is the process ID of the group leader. This grouping permits the signaling of related processes (see termios(4)) and the job control mechanisms of <a href="/docs/linux/man/1-csh/">csh</a>(1).</dd> 
<dt>Session</dt> 
<dd>A session is a set of one or more process groups. A session is created by a successful call to <a href="/docs/linux/man/2-setsid/">setsid</a>(2), which causes the caller to become the only member of the only process group in the new session.</dd> 
<dt>Session leader</dt> 
<dd>A process that has created a new session by a successful call to <a href="/docs/linux/man/2-setsid/">setsid</a>(2), is known as a session leader. Only a session leader may acquire a terminal as its controlling terminal (see termios(4)).</dd> 
<dt>Controlling process</dt> 
<dd>A session leader with a controlling terminal is a controlling process.</dd> 
<dt>Controlling terminal</dt> 
<dd>A terminal that is associated with a session is known as the controlling terminal for that session and its members.</dd> 
<dt>Terminal Process Group ID</dt> 
<dd>A terminal may be acquired by a session leader as its controlling terminal. Once a terminal is associated with a session, any of the process groups within the session may be placed into the foreground by setting the terminal process group ID to the ID of the process group. This facility is used to arbitrate between multiple jobs contending for the same terminal; (see <a href="/docs/linux/man/1-csh/">csh</a>(1) and <a href="/docs/linux/man/4-tty/">tty</a>(4)).</dd> 
<dt>Orphaned Process Group</dt> 
<dd>A process group is considered to be <i>orphaned</i> if it is not under the control of a job control shell. More precisely, a process group is orphaned when none of its members has a parent process that is in the same session as the group, but is in a different process group. Note that when a process exits, the parent process for its children is normally changed to be <a href="/docs/linux/man/8-init/">init</a>(8), which is in a separate session. Not all members of an orphaned process group are necessarily orphaned processes (those whose creating process has exited). The process group of a session leader is orphaned by definition.</dd> 
<dt>Real User ID and Real Group ID</dt> 
<dd>Each user on the system is identified by a positive integer termed the real user ID. <p>Each user is also a member of one or more groups. One of these groups is distinguished from others and used in implementing accounting facilities. The positive integer corresponding to this distinguished group is termed the real group ID.</p> <p>All processes have a real user ID and real group ID. These are initialized from the equivalent attributes of the process that created it.</p> </dd> 
<dt>Effective User Id, Effective Group Id, and Group Access List</dt> 
<dd>Access to system resources is governed by two values: the effective user ID, and the group access list. The first member of the group access list is also known as the effective group ID. (In POSIX.1, the group access list is known as the set of supplementary group IDs, and it is unspecified whether the effective group ID is a member of the list.) <p>The effective user ID and effective group ID are initially the process's real user ID and real group ID respectively. Either may be modified through execution of a set-user-ID or set-group-ID file (possibly by one its ancestors) (see <a href="/docs/linux/man/2-execve/">execve</a>(2)). By convention, the effective group ID (the first member of the group access list) is duplicated, so that the execution of a set-group-ID program does not result in the loss of the original (real) group ID.</p> <p>The group access list is a set of group IDs used only in determining resource accessibility. Access checks are performed as described below in ``File Access Permissions''.</p> </dd> 
<dt>Saved Set User ID and Saved Set Group ID</dt> 
<dd>When a process executes a new file, the effective user ID is set to the owner of the file if the file is set-user-ID, and the effective group ID (first element of the group access list) is set to the group of the file if the file is set-group-ID. The effective user ID of the process is then recorded as the saved set-user-ID, and the effective group ID of the process is recorded as the saved set-group-ID. These values may be used to regain those values as the effective user or group ID after reverting to the real ID (see <a href="/docs/linux/man/2-setuid/">setuid</a>(2)). (In POSIX.1, the saved set-user-ID and saved set-group-ID are optional, and are used in setuid and setgid, but this does not work as desired for the super-user.)</dd> 
<dt>Super-user</dt> 
<dd>A process is recognized as a <i>super-user</i> process and is granted special privileges if its effective user ID is 0.</dd> 
<dt>Descriptor</dt> 
<dd>An integer assigned by the system when a file is referenced by <a href="/docs/linux/man/2-open/">open</a>(2) or <a href="/docs/linux/man/2-dup/">dup</a>(2), or when a socket is created by <a href="/docs/linux/man/2-pipe/">pipe</a>(2), <a href="/docs/linux/man/2-socket/">socket</a>(2) or <a href="/docs/linux/man/2-socketpair/">socketpair</a>(2), which uniquely identifies an access path to that file or socket from a given process or any of its children.</dd> 
<dt>File Name</dt> 
<dd>Names consisting of up to {<code>NAME_MAX</code>} characters may be used to name an ordinary file, special file, or directory. <p>These characters may be arbitrary eight-bit values, excluding <code>NUL</code> (ASCII 0) and the ‘<code>/</code>’ character (slash, ASCII 47).</p> <p>Note that it is generally unwise to use ‘<code>*</code>’, ‘<code>?</code>’, ‘<code>[</code>’ or ‘<code>]</code>’ as part of file names because of the special meaning attached to these characters by the shell.</p> </dd> 
<dt>Path Name</dt> 
<dd>A path name is a <code>NUL</code>-terminated character string starting with an optional slash ‘<code>/</code>’, followed by zero or more directory names separated by slashes, optionally followed by a file name. The total length of a path name must be less than {<code>PATH_MAX</code>} characters. (On some systems, this limit may be infinite.) <p>If a path name begins with a slash, the path search begins at the <i>root</i> directory. Otherwise, the search begins from the current working directory. A slash by itself names the root directory. An empty pathname refers to the current directory.</p> </dd> 
<dt>Directory</dt> 
<dd>A directory is a special type of file that contains entries that are references to other files. Directory entries are called links. By convention, a directory contains at least two links, ‘<code>.</code>’ and ‘<code>..</code>’, referred to as <i>dot</i> and <i>dot-dot</i> respectively. Dot refers to the directory itself and dot-dot refers to its parent directory.</dd> 
<dt>Root Directory and Current Working Directory</dt> 
<dd>Each process has associated with it a concept of a root directory and a current working directory for the purpose of resolving path name searches. A process's root directory need not be the root directory of the root file system.</dd> 
<dt>File Access Permissions</dt> 
<dd>Every file in the file system has a set of access permissions. These permissions are used in determining whether a process may perform a requested operation on the file (such as opening a file for writing). Access permissions are established at the time a file is created. They may be changed at some later time through the <a href="/docs/linux/man/2-chmod/">chmod</a>(2) call. <p>File access is broken down according to whether a file may be: read, written, or executed. Directory files use the execute permission to control if the directory may be searched.</p> <p>File access permissions are interpreted by the system as they apply to three different classes of users: the owner of the file, those users in the file's group, anyone else. Every file has an independent set of access permissions for each of these classes. When an access check is made, the system decides if permission should be granted by checking the access information applicable to the caller.</p> <p>Read, write, and execute/search permissions on a file are granted to a process if:</p> <p>The process's effective user ID is that of the super-user. (Note: even the super-user cannot execute a non-executable file.)</p> <p>The process's effective user ID matches the user ID of the owner of the file and the owner permissions allow the access.</p> <p>The process's effective user ID does not match the user ID of the owner of the file, and either the process's effective group ID matches the group ID of the file, or the group ID of the file is in the process's group access list, and the group permissions allow the access.</p> <p>Neither the effective user ID nor effective group ID and group access list of the process match the corresponding user ID and group ID of the file, but the permissions for ``other users'' allow access.</p> <p>Otherwise, permission is denied.</p> </dd> 
<dt>Sockets and Address Families</dt> 
<dd>A socket is an endpoint for communication between processes. Each socket has queues for sending and receiving data. <p>Sockets are typed according to their communications properties. These properties include whether messages sent and received at a socket require the name of the partner, whether communication is reliable, the format used in naming message recipients, etc.</p> <p>Each instance of the system supports some collection of socket types; consult <a href="/docs/linux/man/2-socket/">socket</a>(2) for more information about the types available and their properties.</p> <p>Each instance of the system supports some number of sets of communications protocols. Each protocol set supports addresses of a certain format. An Address Family is the set of addresses for a specific group of protocols. Each socket has an address chosen from the address family in which the socket was created.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-intro/">intro</a>(3), <a href="/docs/linux/man/3-perror/">perror</a>(3)</p>
