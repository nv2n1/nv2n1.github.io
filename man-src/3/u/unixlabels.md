---
title: "UnixLabels(3)"
name: "unixlabels"
section: "3"
letter: "u"
url: "/docs/linux/man/3-unixlabels/"
description: "UnixLabels – Interface to the Unix system."
---

<p>UnixLabels – Interface to the Unix system.</p> <h2>Module</h2>
<p>Module UnixLabels</p> <h2>Documentation</h2>
<p>Module <b>UnixLabels</b> <br/> : <b>sig end</b></p>

<p>Interface to the Unix system.</p>
<p>To use the labeled version of this module, add <b>module Unix</b> <b>=</b> <b>UnixLabels</b> in your implementation.</p>
<p>Note: all the functions of this module (except <b>UnixLabels.error_message</b> and <b>UnixLabels.handle_unix_error</b> ) are liable to raise the <b>UnixLabels.Unix_error</b> exception whenever the underlying system call signals an error.</p>

 <h3>Error report</h3>
<p><i>type error</i> = <b>Unix.error</b> = <br/> | E2BIG (* Argument list too long <br/> *) <br/> | EACCES (* Permission denied <br/> *) <br/> | EAGAIN (* Resource temporarily unavailable; try again <br/> *) <br/> | EBADF (* Bad file descriptor <br/> *) <br/> | EBUSY (* Resource unavailable <br/> *) <br/> | ECHILD (* No child process <br/> *) <br/> | EDEADLK (* Resource deadlock would occur <br/> *) <br/> | EDOM (* Domain error for math functions, etc. <br/> *) <br/> | EEXIST (* File exists <br/> *) <br/> | EFAULT (* Bad address <br/> *) <br/> | EFBIG (* File too large <br/> *) <br/> | EINTR (* Function interrupted by signal <br/> *) <br/> | EINVAL (* Invalid argument <br/> *) <br/> | EIO (* Hardware I/O error <br/> *) <br/> | EISDIR (* Is a directory <br/> *) <br/> | EMFILE (* Too many open files by the process <br/> *) <br/> | EMLINK (* Too many links <br/> *) <br/> | ENAMETOOLONG (* Filename too long <br/> *) <br/> | ENFILE (* Too many open files in the system <br/> *) <br/> | ENODEV (* No such device <br/> *) <br/> | ENOENT (* No such file or directory <br/> *) <br/> | ENOEXEC (* Not an executable file <br/> *) <br/> | ENOLCK (* No locks available <br/> *) <br/> | ENOMEM (* Not enough memory <br/> *) <br/> | ENOSPC (* No space left on device <br/> *) <br/> | ENOSYS (* Function not supported <br/> *) <br/> | ENOTDIR (* Not a directory <br/> *) <br/> | ENOTEMPTY (* Directory not empty <br/> *) <br/> | ENOTTY (* Inappropriate I/O control operation <br/> *) <br/> | ENXIO (* No such device or address <br/> *) <br/> | EPERM (* Operation not permitted <br/> *) <br/> | EPIPE (* Broken pipe <br/> *) <br/> | ERANGE (* Result too large <br/> *) <br/> | EROFS (* Read-only file system <br/> *) <br/> | ESPIPE (* Invalid seek e.g. on a pipe <br/> *) <br/> | ESRCH (* No such process <br/> *) <br/> | EXDEV (* Invalid link <br/> *) <br/> | EWOULDBLOCK (* Operation would block <br/> *) <br/> | EINPROGRESS (* Operation now in progress <br/> *) <br/> | EALREADY (* Operation already in progress <br/> *) <br/> | ENOTSOCK (* Socket operation on non-socket <br/> *) <br/> | EDESTADDRREQ (* Destination address required <br/> *) <br/> | EMSGSIZE (* Message too long <br/> *) <br/> | EPROTOTYPE (* Protocol wrong type for socket <br/> *) <br/> | ENOPROTOOPT (* Protocol not available <br/> *) <br/> | EPROTONOSUPPORT (* Protocol not supported <br/> *) <br/> | ESOCKTNOSUPPORT (* Socket type not supported <br/> *) <br/> | EOPNOTSUPP (* Operation not supported on socket <br/> *) <br/> | EPFNOSUPPORT (* Protocol family not supported <br/> *) <br/> | EAFNOSUPPORT (* Address family not supported by protocol family <br/> *) <br/> | EADDRINUSE (* Address already in use <br/> *) <br/> | EADDRNOTAVAIL (* Can't assign requested address <br/> *) <br/> | ENETDOWN (* Network is down <br/> *) <br/> | ENETUNREACH (* Network is unreachable <br/> *) <br/> | ENETRESET (* Network dropped connection on reset <br/> *) <br/> | ECONNABORTED (* Software caused connection abort <br/> *) <br/> | ECONNRESET (* Connection reset by peer <br/> *) <br/> | ENOBUFS (* No buffer space available <br/> *) <br/> | EISCONN (* Socket is already connected <br/> *) <br/> | ENOTCONN (* Socket is not connected <br/> *) <br/> | ESHUTDOWN (* Can't send after socket shutdown <br/> *) <br/> | ETOOMANYREFS (* Too many references: can't splice <br/> *) <br/> | ETIMEDOUT (* Connection timed out <br/> *) <br/> | ECONNREFUSED (* Connection refused <br/> *) <br/> | EHOSTDOWN (* Host is down <br/> *) <br/> | EHOSTUNREACH (* No route to host <br/> *) <br/> | ELOOP (* Too many levels of symbolic links <br/> *) <br/> | EOVERFLOW (* File size or position not representable <br/> *) <br/> | EUNKNOWNERR <b>of</b> <b>int</b> <i> </i> <br/> (* Unknown error <br/> *)</p>

<p>The type of error codes. Errors defined in the POSIX standard and additional errors from UNIX98 and BSD. All other errors are mapped to EUNKNOWNERR.</p>

<p><i>exception Unix_error</i> <b>of</b> <b>error * string * string</b></p>

<p>Raised by the system calls below when an error is encountered. The first component is the error code; the second component is the function name; the third component is the string parameter to the function, if it has one, or the empty string otherwise.</p>

<p><b>UnixLabels.Unix_error</b> and <b>Unix.Unix_error</b> are the same, and catching one will catch the other.</p>

<p><i>val error_message</i> : <b>error -&gt; string</b></p>
<p>Return a string describing the given error code.</p>

<p><i>val handle_unix_error</i> : <b>('a -&gt; 'b) -&gt; 'a -&gt; 'b</b></p>

<p><b>handle_unix_error f x</b> applies <b>f</b> to <b>x</b> and returns the result. If the exception <b>UnixLabels.Unix_error</b> is raised, it prints a message describing the error and exits with code 2.</p>

 <h3>Access to the process environment</h3>
<p><i>val environment</i> : <b>unit -&gt; string array</b></p>
<p>Return the process environment, as an array of strings with the format ``variable=value''. The returned array is empty if the process has special privileges.</p>

<p><i>val unsafe_environment</i> : <b>unit -&gt; string array</b></p>
<p>Return the process environment, as an array of strings with the format ``variable=value''. Unlike <b>UnixLabels.environment</b> , this function returns a populated array even if the process has special privileges. See the documentation for <b>UnixLabels.unsafe_getenv</b> for more details.</p>

<p><b>Since</b> 4.12</p>

<p><i>val getenv</i> : <b>string -&gt; string</b></p>
<p>Return the value associated to a variable in the process environment, unless the process has special privileges.</p>

<p><b>Raises Not_found</b> if the variable is unbound or the process has special privileges.</p>
<p>This function is identical to <b>Sys.getenv</b> .</p>

<p><i>val unsafe_getenv</i> : <b>string -&gt; string</b></p>
<p>Return the value associated to a variable in the process environment.</p>
<p>Unlike <b>UnixLabels.getenv</b> , this function returns the value even if the process has special privileges. It is considered unsafe because the programmer of a setuid or setgid program must be careful to avoid using maliciously crafted environment variables in the search path for executables, the locations for temporary files or logs, and the like.</p>

<p><b>Since</b> 4.06</p>

<p><b>Raises Not_found</b> if the variable is unbound.</p>

<p><i>val putenv</i> : <b>string -&gt; string -&gt; unit</b></p>

<p><b>putenv name value</b> sets the value associated to a variable in the process environment. <b>name</b> is the name of the environment variable, and <b>value</b> its new associated value.</p>

 <h3>Process handling</h3>
<p><i>type process_status</i> = <b>Unix.process_status</b> = <br/> | WEXITED <b>of</b> <b>int</b> <i> </i> <br/> (* The process terminated normally by <b>exit</b> ; the argument is the return code. <br/> *) <br/> | WSIGNALED <b>of</b> <b>Sys.signal</b> <i> </i> <br/> (* The process was killed by a signal; the argument is the signal number. <br/> *) <br/> | WSTOPPED <b>of</b> <b>Sys.signal</b> <i> </i> <br/> (* The process was stopped by a signal; the argument is the signal number. <br/> *)</p>

<p>The termination status of a process. See <b>Sys.signal</b> for the definitions of the standard signal numbers.</p>
<p>On Windows: only <b>WEXITED</b> is used (as there are no inter-process signals) but with specific return codes to indicate special termination causes. Look for <b>NTSTATUS</b> values in the Windows documentation to decode such error return codes. In particular, <b>STATUS_ACCESS_VIOLATION</b> error code is the 32-bit <b>0xC0000005</b> : as <b>Int32.of_int 0xC0000005</b> is <b>-1073741819</b> , <b>WEXITED -1073741819</b> is the Windows equivalent of <b>WSIGNALED Sys.sigsegv</b> .</p>

<p><i>type wait_flag</i> = <b>Unix.wait_flag</b> = <br/> | WNOHANG (* Do not block if no child has died yet, but immediately return with a pid equal to 0. <br/> *) <br/> | WUNTRACED (* Report also the children that receive stop signals. <br/> *)</p>

<p>Flags for <b>UnixLabels.waitpid</b> .</p>

<p><i>val execv</i> : <b>prog:string -&gt; args:string array -&gt; 'a</b></p>

<p><b>execv prog args</b> execute the program in file <b>prog</b> , with the arguments <b>args</b> , and the current process environment. Note that the first argument, <b>args.(0)</b> , is by convention the filename of the program being executed, just like <b>Sys.argv.(0)</b> . These <b>execv*</b> functions never return: on success, the current program is replaced by the new one.</p>
<p>On Windows: the CRT simply spawns a new process and exits the current one. This will have unwanted consequences if e.g. another process is waiting on the current one. Using <b>UnixLabels.create_process</b> or one of the <b>open_process_*</b> functions instead is recommended.</p>

<p><b>Raises Unix_error</b> on failure</p>

<p><i>val execve</i> : <b>prog:string -&gt; args:string array -&gt; env:string array -&gt; 'a</b></p>
<p>Same as <b>UnixLabels.execv</b> , except that the third argument provides the environment to the program executed.</p>

<p><i>val execvp</i> : <b>prog:string -&gt; args:string array -&gt; 'a</b></p>
<p>Same as <b>UnixLabels.execv</b> , except that the program is searched in the path.</p>

<p><i>val execvpe</i> : <b>prog:string -&gt; args:string array -&gt; env:string array -&gt; 'a</b></p>
<p>Same as <b>UnixLabels.execve</b> , except that the program is searched in the path.</p>

<p><i>val fork</i> : <b>unit -&gt; int</b></p>
<p>Fork a new process. The returned integer is 0 for the child process, the pid of the child process for the parent process. It fails if the OCaml process is multi-core (any domain has been spawned). In addition, if any thread from the Thread module has been spawned, then the child process might be in a corrupted state.</p>

<p><b>Raises Invalid_argument</b> on Windows. Use <b>UnixLabels.create_process</b> or threads instead.</p>

<p><b>Raises Failure</b> if any domain has been spawned.</p>

<p><i>val wait</i> : <b>unit -&gt; int * process_status</b></p>
<p>Wait until one of the children processes die, and return its pid and termination status.</p>

<p><b>Raises Invalid_argument</b> on Windows. Use <b>UnixLabels.waitpid</b> instead.</p>

<p><i>val waitpid</i> : <b>mode:wait_flag list -&gt; int -&gt; int * process_status</b></p>
<p>Same as <b>UnixLabels.wait</b> , but waits for the child process whose pid is given. A pid of <b>-1</b> means wait for any child. A pid of <b>0</b> means wait for any child in the same process group as the current process. Negative pid arguments represent process groups. The list of options indicates whether <b>waitpid</b> should return immediately without waiting, and whether it should report stopped children.</p>
<p>On Windows: can only wait for a given PID, not any child process.</p>

<p><i>val system</i> : <b>string -&gt; process_status</b></p>
<p>Execute the given command, wait until it terminates, and return its termination status. The string is interpreted by the shell <b>/bin/sh</b> (or the command interpreter <b>cmd.exe</b> on Windows) and therefore can contain redirections, quotes, variables, etc. To properly quote whitespace and shell special characters occurring in file names or command arguments, the use of <b>Filename.quote_command</b> is recommended. The result <b>WEXITED 127</b> indicates that the shell couldn't be executed.</p>

<p><i>val _exit</i> : <b>int -&gt; 'a</b></p>
<p>Terminate the calling process immediately, returning the given status code to the operating system: usually 0 to indicate no errors, and a small positive integer to indicate failure. Unlike <b>exit</b> , <b>Unix._exit</b> performs no finalization whatsoever: functions registered with <b>at_exit</b> are not called, input/output channels are not flushed, and the C run-time system is not finalized either.</p>
<p>The typical use of <b>Unix._exit</b> is after a <b>Unix.fork</b> operation, when the child process runs into a fatal error and must exit. In this case, it is preferable to not perform any finalization action in the child process, as these actions could interfere with similar actions performed by the parent process. For example, output channels should not be flushed by the child process, as the parent process may flush them again later, resulting in duplicate output.</p>

<p><b>Since</b> 4.12</p>

<p><i>val getpid</i> : <b>unit -&gt; int</b></p>
<p>Return the pid of the process.</p>

<p><i>val getppid</i> : <b>unit -&gt; int</b></p>
<p>Return the pid of the parent process.</p>

<p><b>Raises Invalid_argument</b> on Windows (because it is meaningless)</p>

<p><i>val nice</i> : <b>int -&gt; int</b></p>
<p>Change the process priority. The integer argument is added to the ``nice'' value. (Higher values of the ``nice'' value mean lower priorities.) Return the new nice value.</p>

<p><b>Raises Invalid_argument</b> on Windows</p>

 <h3>Basic file input/output</h3>
<p><i>type file_descr</i> = <b>Unix.file_descr</b></p>

<p>The abstract type of file descriptors.</p>

<p><i>val stdin</i> : <b>file_descr</b></p>
<p>File descriptor for standard input.</p>

<p><i>val stdout</i> : <b>file_descr</b></p>
<p>File descriptor for standard output.</p>

<p><i>val stderr</i> : <b>file_descr</b></p>
<p>File descriptor for standard error.</p>

<p><i>type open_flag</i> = <b>Unix.open_flag</b> = <br/> | O_RDONLY (* Open for reading <br/> *) <br/> | O_WRONLY (* Open for writing <br/> *) <br/> | O_RDWR (* Open for reading and writing <br/> *) <br/> | O_NONBLOCK (* Open in non-blocking mode <br/> *) <br/> | O_APPEND (* Open for append <br/> *) <br/> | O_CREAT (* Create if nonexistent <br/> *) <br/> | O_TRUNC (* Truncate to 0 length if existing <br/> *) <br/> | O_EXCL (* Fail if existing <br/> *) <br/> | O_NOCTTY (* Don't make this dev a controlling tty <br/> *) <br/> | O_DSYNC (* Writes complete as `Synchronised I/O data integrity completion' <br/> *) <br/> | O_SYNC (* Writes complete as `Synchronised I/O file integrity completion' <br/> *) <br/> | O_RSYNC (* Reads complete as writes (depending on O_SYNC/O_DSYNC) <br/> *) <br/> | O_SHARE_DELETE (* Windows only: allow the file to be deleted while still open <br/> *) <br/> | O_CLOEXEC (* Set the close-on-exec flag on the descriptor returned by <b>UnixLabels.openfile</b> . See <b>UnixLabels.set_close_on_exec</b> for more information. <br/> *) <br/> | O_KEEPEXEC (* Clear the close-on-exec flag. This is currently the default. <br/> *)</p>

<p>The flags to <b>UnixLabels.openfile</b> .</p>

<p><i>type file_perm</i> = <b>int</b></p>

<p>The type of file access rights, e.g. <b>0o640</b> is read and write for user, read for group, none for others</p>

<p><i>val openfile</i> : <b>string -&gt;</b> <b>mode:open_flag list -&gt;</b> <b>perm:file_perm -&gt; file_descr</b></p>
<p>Open the named file with the given flags. Third argument is the permissions to give to the file if it is created (see <b>UnixLabels.umask</b> ). Return a file descriptor on the named file.</p>

<p><i>val close</i> : <b>file_descr -&gt; unit</b></p>
<p>Close a file descriptor.</p>

<p><i>val fsync</i> : <b>file_descr -&gt; unit</b></p>
<p>Flush file buffers to disk.</p>

<p><b>Since</b> 4.12</p>

<p><i>val read</i> : <b>file_descr -&gt; buf:bytes -&gt; pos:int -&gt; len:int -&gt; int</b></p>

<p><b>read fd ~buf ~pos ~len</b> reads <b>len</b> bytes from descriptor <b>fd</b> , storing them in byte sequence <b>buf</b> , starting at position <b>pos</b> in <b>buf</b> . Return the number of bytes actually read.</p>

<p><i>val read_bigarray</i> : <b>file_descr -&gt;</b> <b>buf:('a, Bigarray.int8_unsigned_elt, Bigarray.c_layout)</b> <b>Bigarray.Array1.t -&gt;</b> <b>pos:int -&gt; len:int -&gt; int</b></p>
<p>Same as <b>UnixLabels.read</b> , but read the data into a bigarray.</p>

<p><b>Since</b> 5.2</p>

<p><i>val write</i> : <b>file_descr -&gt; buf:bytes -&gt; pos:int -&gt; len:int -&gt; int</b></p>

<p><b>write fd ~buf ~pos ~len</b> writes <b>len</b> bytes to descriptor <b>fd</b> , taking them from byte sequence <b>buf</b> , starting at position <b>pos</b> in <b>buff</b> . Return the number of bytes actually written. <b>write</b> repeats the writing operation until all bytes have been written or an error occurs.</p>

<p><i>val write_bigarray</i> : <b>file_descr -&gt;</b> <b>buf:('a, Bigarray.int8_unsigned_elt, Bigarray.c_layout)</b> <b>Bigarray.Array1.t -&gt;</b> <b>pos:int -&gt; len:int -&gt; int</b></p>
<p>Same as <b>UnixLabels.write</b> , but take the data from a bigarray.</p>

<p><b>Since</b> 5.2</p>

<p><i>val single_write</i> : <b>file_descr -&gt; buf:bytes -&gt; pos:int -&gt; len:int -&gt; int</b></p>
<p>Same as <b>UnixLabels.write</b> , but attempts to write only once. Thus, if an error occurs, <b>single_write</b> guarantees that no data has been written.</p>

<p><i>val write_substring</i> : <b>file_descr -&gt; buf:string -&gt; pos:int -&gt; len:int -&gt; int</b></p>
<p>Same as <b>UnixLabels.write</b> , but take the data from a string instead of a byte sequence.</p>

<p><b>Since</b> 4.02</p>

<p><i>val single_write_substring</i> : <b>file_descr -&gt; buf:string -&gt; pos:int -&gt; len:int -&gt; int</b></p>
<p>Same as <b>UnixLabels.single_write</b> , but take the data from a string instead of a byte sequence.</p>

<p><b>Since</b> 4.02</p>

<p><i>val single_write_bigarray</i> : <b>file_descr -&gt;</b> <b>buf:('a, Bigarray.int8_unsigned_elt, Bigarray.c_layout)</b> <b>Bigarray.Array1.t -&gt;</b> <b>pos:int -&gt; len:int -&gt; int</b></p>
<p>Same as <b>UnixLabels.single_write</b> , but take the data from a bigarray.</p>

<p><b>Since</b> 5.2</p>

 <h3>Interfacing with the standard input/output library</h3>
<p><i>val in_channel_of_descr</i> : <b>file_descr -&gt; in_channel</b></p>
<p>Create an input channel reading from the given descriptor. The channel is initially in binary mode; use <b>set_binary_mode_in ic false</b> if text mode is desired. Text mode is supported only if the descriptor refers to a file or pipe, but is not supported if it refers to a socket.</p>
<p>On Windows: <b>set_binary_mode_in</b> always fails on channels created with this function.</p>
<p>Beware that input channels are buffered, so more characters may have been read from the descriptor than those accessed using channel functions. Channels also keep a copy of the current position in the file.</p>
<p>Closing the channel <b>ic</b> returned by <b>in_channel_of_descr fd</b> using <b>close_in ic</b> also closes the underlying descriptor <b>fd</b> . It is incorrect to close both the channel <b>ic</b> and the descriptor <b>fd</b> .</p>
<p>If several channels are created on the same descriptor, one of the channels must be closed, but not the others. Consider for example a descriptor <b>s</b> connected to a socket and two channels <b>ic = in_channel_of_descr s</b> and <b>oc = out_channel_of_descr s</b> . The recommended closing protocol is to perform <b>close_out oc</b> , which flushes buffered output to the socket then closes the socket. The <b>ic</b> channel must not be closed and will be collected by the GC eventually.</p>

<p><i>val out_channel_of_descr</i> : <b>file_descr -&gt; out_channel</b></p>
<p>Create an output channel writing on the given descriptor. The channel is initially in binary mode; use <b>set_binary_mode_out oc false</b> if text mode is desired. Text mode is supported only if the descriptor refers to a file or pipe, but is not supported if it refers to a socket.</p>
<p>On Windows: <b>set_binary_mode_out</b> always fails on channels created with this function.</p>
<p>Beware that output channels are buffered, so you may have to call <b>flush</b> to ensure that all data has been sent to the descriptor. Channels also keep a copy of the current position in the file.</p>
<p>Closing the channel <b>oc</b> returned by <b>out_channel_of_descr fd</b> using <b>close_out oc</b> also closes the underlying descriptor <b>fd</b> . It is incorrect to close both the channel <b>ic</b> and the descriptor <b>fd</b> .</p>
<p>See <b>Unix.in_channel_of_descr</b> for a discussion of the closing protocol when several channels are created on the same descriptor.</p>

<p><i>val descr_of_in_channel</i> : <b>in_channel -&gt; file_descr</b></p>
<p>Return the descriptor corresponding to an input channel.</p>

<p><i>val descr_of_out_channel</i> : <b>out_channel -&gt; file_descr</b></p>
<p>Return the descriptor corresponding to an output channel.</p>

 <h3>Seeking and truncating</h3>
<p><i>type seek_command</i> = <b>Unix.seek_command</b> = <br/> | SEEK_SET (* indicates positions relative to the beginning of the file <br/> *) <br/> | SEEK_CUR (* indicates positions relative to the current position <br/> *) <br/> | SEEK_END (* indicates positions relative to the end of the file <br/> *)</p>

<p>Positioning modes for <b>UnixLabels.lseek</b> .</p>

<p><i>val lseek</i> : <b>file_descr -&gt; int -&gt; mode:seek_command -&gt; int</b></p>
<p>Set the current position for a file descriptor, and return the resulting offset (from the beginning of the file).</p>

<p><i>val truncate</i> : <b>string -&gt; len:int -&gt; unit</b></p>
<p>Truncates the named file to the given size.</p>

<p><i>val ftruncate</i> : <b>file_descr -&gt; len:int -&gt; unit</b></p>
<p>Truncates the file corresponding to the given descriptor to the given size.</p>

 <h3>File status</h3>
<p><i>type file_kind</i> = <b>Unix.file_kind</b> = <br/> | S_REG (* Regular file <br/> *) <br/> | S_DIR (* Directory <br/> *) <br/> | S_CHR (* Character device <br/> *) <br/> | S_BLK (* Block device <br/> *) <br/> | S_LNK (* Symbolic link <br/> *) <br/> | S_FIFO (* Named pipe <br/> *) <br/> | S_SOCK (* Socket <br/> *)</p>

<p><i>type stats</i> = <b>Unix.stats</b> = { <br/> st_dev : <b>int</b> ; (* Device number <br/> *) <br/> st_ino : <b>int</b> ; (* Inode number <br/> *) <br/> st_kind : <b>file_kind</b> ; (* Kind of the file <br/> *) <br/> st_perm : <b>file_perm</b> ; (* Access rights <br/> *) <br/> st_nlink : <b>int</b> ; (* Number of links <br/> *) <br/> st_uid : <b>int</b> ; (* User id of the owner <br/> *) <br/> st_gid : <b>int</b> ; (* Group ID of the file's group <br/> *) <br/> st_rdev : <b>int</b> ; (* Device ID (if special file) <br/> *) <br/> st_size : <b>int</b> ; (* Size in bytes <br/> *) <br/> st_atime : <b>float</b> ; (* Last access time <br/> *) <br/> st_mtime : <b>float</b> ; (* Last modification time <br/> *) <br/> st_ctime : <b>float</b> ; (* Last status change time <br/> *) <br/> }</p>

<p>The information returned by the <b>UnixLabels.stat</b> calls.</p>

<p><i>val stat</i> : <b>string -&gt; stats</b></p>
<p>Return the information for the named file.</p>

<p><i>val lstat</i> : <b>string -&gt; stats</b></p>
<p>Same as <b>UnixLabels.stat</b> , but in case the file is a symbolic link, return the information for the link itself.</p>

<p><i>val fstat</i> : <b>file_descr -&gt; stats</b></p>
<p>Return the information for the file associated with the given descriptor.</p>

<p><i>val isatty</i> : <b>file_descr -&gt; bool</b></p>
<p>Return <b>true</b> if the given file descriptor refers to a terminal or console window, <b>false</b> otherwise.</p>

 <h3>File operations on large files</h3>
<p><i>module LargeFile :</i> <b>sig end</b></p>

<p>File operations on large files. This sub-module provides 64-bit variants of the functions <b>UnixLabels.LargeFile.lseek</b> (for positioning a file descriptor), <b>UnixLabels.LargeFile.truncate</b> and <b>UnixLabels.LargeFile.ftruncate</b> (for changing the size of a file), and <b>UnixLabels.LargeFile.stat</b> , <b>UnixLabels.LargeFile.lstat</b> and <b>UnixLabels.LargeFile.fstat</b> (for obtaining information on files). These alternate functions represent positions and sizes by 64-bit integers (type <b>int64</b> ) instead of regular integers (type <b>int</b> ), thus allowing operating on files whose sizes are greater than <b>max_int</b> .</p>

 <h3>Mapping files into memory</h3>
<p><i>val map_file</i> : <b>file_descr -&gt;</b> <b>?pos:int64 -&gt;</b> <b>kind:('a, 'b) Bigarray.kind -&gt;</b> <b>layout:'c Bigarray.layout -&gt;</b> <b>shared:bool -&gt; dims:int array -&gt; ('a, 'b, 'c) Bigarray.Genarray.t</b></p>
<p>Memory mapping of a file as a Bigarray. <b>map_file fd ~kind ~layout ~shared ~dims</b> returns a Bigarray of kind <b>kind</b> , layout <b>layout</b> , and dimensions as specified in <b>dims</b> . The data contained in this Bigarray are the contents of the file referred to by the file descriptor <b>fd</b> (as opened previously with <b>UnixLabels.openfile</b> , for example). The optional <b>pos</b> parameter is the byte offset in the file of the data being mapped; it defaults to 0 (map from the beginning of the file).</p>
<p>If <b>shared</b> is <b>true</b> , all modifications performed on the array are reflected in the file. This requires that <b>fd</b> be opened with write permissions. If <b>shared</b> is <b>false</b> , modifications performed on the array are done in memory only, using copy-on-write of the modified pages; the underlying file is not affected.</p>

<p><b>UnixLabels.map_file</b> is much more efficient than reading the whole file in a Bigarray, modifying that Bigarray, and writing it afterwards.</p>
<p>To adjust automatically the dimensions of the Bigarray to the actual size of the file, the major dimension (that is, the first dimension for an array with C layout, and the last dimension for an array with Fortran layout) can be given as <b>-1</b> . <b>UnixLabels.map_file</b> then determines the major dimension from the size of the file. The file must contain an integral number of sub-arrays as determined by the non-major dimensions, otherwise <b>Failure</b> is raised.</p>
<p>If all dimensions of the Bigarray are given, the file size is matched against the size of the Bigarray. If the file is larger than the Bigarray, only the initial portion of the file is mapped to the Bigarray. If the file is smaller than the big array, the file is automatically grown to the size of the Bigarray. This requires write permissions on <b>fd</b> .</p>
<p>Array accesses are bounds-checked, but the bounds are determined by the initial call to <b>map_file</b> . Therefore, you should make sure no other process modifies the mapped file while you're accessing it, or a SIGBUS signal may be raised. This happens, for instance, if the file is shrunk.</p>

<p><b>Invalid_argument</b> or <b>Failure</b> may be raised in cases where argument validation fails.</p>

<p><b>Since</b> 4.06</p>

 <h3>Operations on file names</h3>
<p><i>val unlink</i> : <b>string -&gt; unit</b></p>
<p>Removes the named file.</p>
<p>If the named file is a directory, raises:</p>
<p>- <b>EPERM</b> on POSIX compliant system</p>
<p>- <b>EISDIR</b> on Linux &gt;= 2.1.132</p>
<p>- <b>EACCESS</b> on Windows</p>

<p><i>val rename</i> : <b>src:string -&gt; dst:string -&gt; unit</b></p>

<p><b>rename ~src ~dst</b> changes the name of a file from <b>src</b> to <b>dst</b> , moving it between directories if needed. If <b>dst</b> already exists, its contents will be replaced with those of <b>src</b> . Depending on the operating system, the metadata (permissions, owner, etc) of <b>dst</b> can either be preserved or be replaced by those of <b>src</b> .</p>

<p><i>val link</i> : <b>?follow:bool -&gt; src:string -&gt; dst:string -&gt; unit</b></p>

<p><b>link ?follow ~src ~dst</b> creates a hard link named <b>dst</b> to the file named <b>src</b> .</p>

<p><b>Raises ENOSYS</b> On Unix if <b>~follow:_</b> is requested, but linkat is unavailable.</p>

<p><b>Raises ENOSYS</b> On Windows if <b>~follow:false</b> is requested.</p>

<p><i>val realpath</i> : <b>string -&gt; string</b></p>

<p><b>realpath p</b> is an absolute pathname for <b>p</b> obtained by resolving all extra <b>/</b> characters, relative path segments and symbolic links.</p>

<p><b>Since</b> 4.13</p>

 <h3>File permissions and ownership</h3>
<p><i>type access_permission</i> = <b>Unix.access_permission</b> = <br/> | R_OK (* Read permission <br/> *) <br/> | W_OK (* Write permission <br/> *) <br/> | X_OK (* Execution permission <br/> *) <br/> | F_OK (* File exists <br/> *)</p>

<p>Flags for the <b>UnixLabels.access</b> call.</p>

<p><i>val chmod</i> : <b>string -&gt; perm:file_perm -&gt; unit</b></p>
<p>Change the permissions of the named file.</p>

<p><i>val fchmod</i> : <b>file_descr -&gt; perm:file_perm -&gt; unit</b></p>
<p>Change the permissions of an opened file.</p>

<p><b>Raises Invalid_argument</b> on Windows</p>

<p><i>val chown</i> : <b>string -&gt; uid:int -&gt; gid:int -&gt; unit</b></p>
<p>Change the owner uid and owner gid of the named file.</p>

<p><b>Raises Invalid_argument</b> on Windows</p>

<p><i>val fchown</i> : <b>file_descr -&gt; uid:int -&gt; gid:int -&gt; unit</b></p>
<p>Change the owner uid and owner gid of an opened file.</p>

<p><b>Raises Invalid_argument</b> on Windows</p>

<p><i>val umask</i> : <b>file_perm -&gt; file_perm</b></p>
<p>Set the process's file mode creation mask, and return the previous mask.</p>

<p><b>Raises Invalid_argument</b> on Windows</p>

<p><i>val access</i> : <b>string -&gt; perm:access_permission list -&gt; unit</b></p>
<p>Check that the process has the given permissions over the named file.</p>
<p>On Windows: execute permission <b>X_OK</b> cannot be tested, just tests for read permission instead.</p>

<p><b>Raises Unix_error</b> otherwise.</p>

 <h3>Operations on file descriptors</h3>
<p><i>val dup</i> : <b>?cloexec:bool -&gt; file_descr -&gt; file_descr</b></p>
<p>Return a new file descriptor referencing the same file as the given descriptor. See <b>UnixLabels.set_close_on_exec</b> for documentation on the <b>cloexec</b> optional argument.</p>

<p><i>val dup2</i> : <b>?cloexec:bool -&gt;</b> <b>src:file_descr -&gt; dst:file_descr -&gt; unit</b></p>

<p><b>dup2 ~src ~dst</b> duplicates <b>src</b> to <b>dst</b> , closing <b>dst</b> if already opened. See <b>UnixLabels.set_close_on_exec</b> for documentation on the <b>cloexec</b> optional argument.</p>

<p><i>val set_nonblock</i> : <b>file_descr -&gt; unit</b></p>
<p>Set the ``non-blocking'' flag on the given descriptor. When the non-blocking flag is set, reading on a descriptor on which there is temporarily no data available raises the <b>EAGAIN</b> or <b>EWOULDBLOCK</b> error instead of blocking; writing on a descriptor on which there is temporarily no room for writing also raises <b>EAGAIN</b> or <b>EWOULDBLOCK</b> .</p>

<p><i>val clear_nonblock</i> : <b>file_descr -&gt; unit</b></p>
<p>Clear the ``non-blocking'' flag on the given descriptor. See <b>UnixLabels.set_nonblock</b> .</p>

<p><i>val set_close_on_exec</i> : <b>file_descr -&gt; unit</b></p>
<p>Set the ``close-on-exec'' flag on the given descriptor. A descriptor with the close-on-exec flag is automatically closed when the current process starts another program with one of the <b>exec</b> , <b>create_process</b> and <b>open_process</b> functions.</p>
<p>It is often a security hole to leak file descriptors opened on, say, a private file to an external program: the program, then, gets access to the private file and can do bad things with it. Hence, it is highly recommended to set all file descriptors ``close-on-exec'', except in the very few cases where a file descriptor actually needs to be transmitted to another program.</p>
<p>The best way to set a file descriptor ``close-on-exec'' is to create it in this state. To this end, the <b>openfile</b> function has <b>O_CLOEXEC</b> and <b>O_KEEPEXEC</b> flags to enforce ``close-on-exec'' mode or ``keep-on-exec'' mode, respectively. All other operations in the Unix module that create file descriptors have an optional argument <b>?cloexec:bool</b> to indicate whether the file descriptor should be created in ``close-on-exec'' mode (by writing <b>~cloexec:true</b> ) or in ``keep-on-exec'' mode (by writing <b>~cloexec:false</b> ). For historical reasons, the default file descriptor creation mode is ``keep-on-exec'', if no <b>cloexec</b> optional argument is given. This is not a safe default, hence it is highly recommended to pass explicit <b>cloexec</b> arguments to operations that create file descriptors.</p>
<p>The <b>cloexec</b> optional arguments and the <b>O_KEEPEXEC</b> flag were introduced in OCaml 4.05. Earlier, the common practice was to create file descriptors in the default, ``keep-on-exec'' mode, then call <b>set_close_on_exec</b> on those freshly-created file descriptors. This is not as safe as creating the file descriptor in ``close-on-exec'' mode because, in multithreaded programs, a window of vulnerability exists between the time when the file descriptor is created and the time <b>set_close_on_exec</b> completes. If another thread spawns another program during this window, the descriptor will leak, as it is still in the ``keep-on-exec'' mode.</p>
<p>Regarding the atomicity guarantees given by <b>~cloexec:true</b> or by the use of the <b>O_CLOEXEC</b> flag: on all platforms it is guaranteed that a concurrently-executing Caml thread cannot leak the descriptor by starting a new process. On Linux, this guarantee extends to concurrently-executing C threads. As of Feb 2017, other operating systems lack the necessary system calls and still expose a window of vulnerability during which a C thread can see the newly-created file descriptor in ``keep-on-exec'' mode.</p>

<p><i>val clear_close_on_exec</i> : <b>file_descr -&gt; unit</b></p>
<p>Clear the ``close-on-exec'' flag on the given descriptor. See <b>UnixLabels.set_close_on_exec</b> .</p>

 <h3>Directories</h3>
<p><i>val mkdir</i> : <b>string -&gt; perm:file_perm -&gt; unit</b></p>
<p>Create a directory with the given permissions (see <b>UnixLabels.umask</b> ).</p>

<p><i>val rmdir</i> : <b>string -&gt; unit</b></p>
<p>Remove an empty directory.</p>

<p><i>val chdir</i> : <b>string -&gt; unit</b></p>
<p>Change the process working directory.</p>

<p><i>val getcwd</i> : <b>unit -&gt; string</b></p>
<p>Return the name of the current working directory.</p>

<p><i>val chroot</i> : <b>string -&gt; unit</b></p>
<p>Change the process root directory.</p>

<p><b>Raises Invalid_argument</b> on Windows</p>

<p><i>type dir_handle</i> = <b>Unix.dir_handle</b></p>

<p>The type of descriptors over opened directories.</p>

<p><i>val opendir</i> : <b>string -&gt; dir_handle</b></p>
<p>Open a descriptor on a directory</p>

<p><i>val readdir</i> : <b>dir_handle -&gt; string</b></p>
<p>Return the next entry in a directory.</p>

<p><b>Raises End_of_file</b> when the end of the directory has been reached.</p>

<p><i>val rewinddir</i> : <b>dir_handle -&gt; unit</b></p>
<p>Reposition the descriptor to the beginning of the directory</p>

<p><i>val closedir</i> : <b>dir_handle -&gt; unit</b></p>
<p>Close a directory descriptor.</p>

 <h3>Pipes and redirections</h3>
<p><i>val pipe</i> : <b>?cloexec:bool -&gt; unit -&gt; file_descr * file_descr</b></p>
<p>Create a pipe. The first component of the result is opened for reading, that's the exit to the pipe. The second component is opened for writing, that's the entrance to the pipe. See <b>UnixLabels.set_close_on_exec</b> for documentation on the <b>cloexec</b> optional argument.</p>

<p><i>val mkfifo</i> : <b>string -&gt; perm:file_perm -&gt; unit</b></p>
<p>Create a named pipe with the given permissions (see <b>UnixLabels.umask</b> ).</p>

<p><b>Raises Invalid_argument</b> on Windows</p>

 <h3>High-level process and redirection management</h3>
<p><i>val create_process</i> : <b>prog:string -&gt;</b> <b>args:string array -&gt;</b> <b>stdin:file_descr -&gt;</b> <b>stdout:file_descr -&gt; stderr:file_descr -&gt; int</b></p>

<p><b>create_process ~prog ~args ~stdin ~stdout ~stderr</b> creates a new process that executes the program in file <b>prog</b> , with arguments <b>args</b> . Note that the first argument, <b>args.(0)</b> , is by convention the filename of the program being executed, just like <b>Sys.argv.(0)</b> . The pid of the new process is returned immediately; the new process executes concurrently with the current process. The standard input and outputs of the new process are connected to the descriptors <b>stdin</b> , <b>stdout</b> and <b>stderr</b> . Passing e.g. <b>Unix.stdout</b> for <b>stdout</b> prevents the redirection and causes the new process to have the same standard output as the current process. The executable file <b>prog</b> is searched in the path. The new process has the same environment as the current process.</p>

<p><i>val create_process_env</i> : <b>prog:string -&gt;</b> <b>args:string array -&gt;</b> <b>env:string array -&gt;</b> <b>stdin:file_descr -&gt;</b> <b>stdout:file_descr -&gt; stderr:file_descr -&gt; int</b></p>

<p><b>create_process_env ~prog ~args ~env ~stdin ~stdout ~stderr</b> works as <b>UnixLabels.create_process</b> , except that the extra argument <b>env</b> specifies the environment passed to the program.</p>

<p><i>val open_process_in</i> : <b>string -&gt; in_channel</b></p>
<p>High-level pipe and process management. This function runs the given command in parallel with the program. The standard output of the command is redirected to a pipe, which can be read via the returned input channel. The command is interpreted by the shell <b>/bin/sh</b> (or <b>cmd.exe</b> on Windows), cf. <b>UnixLabels.system</b> . The <b>Filename.quote_command</b> function can be used to quote the command and its arguments as appropriate for the shell being used. If the command does not need to be run through the shell, <b>UnixLabels.open_process_args_in</b> can be used as a more robust and more efficient alternative to <b>UnixLabels.open_process_in</b> .</p>

<p><i>val open_process_out</i> : <b>string -&gt; out_channel</b></p>
<p>Same as <b>UnixLabels.open_process_in</b> , but redirect the standard input of the command to a pipe. Data written to the returned output channel is sent to the standard input of the command. Warning: writes on output channels are buffered, hence be careful to call <b>flush</b> at the right times to ensure correct synchronization. If the command does not need to be run through the shell, <b>UnixLabels.open_process_args_out</b> can be used instead of <b>UnixLabels.open_process_out</b> .</p>

<p><i>val open_process</i> : <b>string -&gt; in_channel * out_channel</b></p>
<p>Same as <b>UnixLabels.open_process_out</b> , but redirects both the standard input and standard output of the command to pipes connected to the two returned channels. The input channel is connected to the output of the command, and the output channel to the input of the command. If the command does not need to be run through the shell, <b>UnixLabels.open_process_args</b> can be used instead of <b>UnixLabels.open_process</b> .</p>

<p><i>val open_process_full</i> : <b>string -&gt;</b> <b>env:string array -&gt;</b> <b>in_channel * out_channel * in_channel</b></p>
<p>Similar to <b>UnixLabels.open_process</b> , but the second argument specifies the environment passed to the command. The result is a triple of channels connected respectively to the standard output, standard input, and standard error of the command. If the command does not need to be run through the shell, <b>UnixLabels.open_process_args_full</b> can be used instead of <b>UnixLabels.open_process_full</b> .</p>

<p><i>val open_process_args</i> : <b>string -&gt; string array -&gt; in_channel * out_channel</b></p>

<p><b>open_process_args prog args</b> runs the program <b>prog</b> with arguments <b>args</b> . Note that the first argument, <b>args.(0)</b> , is by convention the filename of the program being executed, just like <b>Sys.argv.(0)</b> . The new process executes concurrently with the current process. The standard input and output of the new process are redirected to pipes, which can be respectively read and written via the returned channels. The input channel is connected to the output of the program, and the output channel to the input of the program.</p>
<p>Warning: writes on output channels are buffered, hence be careful to call <b>flush</b> at the right times to ensure correct synchronization.</p>
<p>The executable file <b>prog</b> is searched for in the path. This behaviour changed in 4.12; previously <b>prog</b> was looked up only in the current directory.</p>
<p>The new process has the same environment as the current process.</p>

<p><b>Since</b> 4.08</p>

<p><i>val open_process_args_in</i> : <b>string -&gt; string array -&gt; in_channel</b></p>
<p>Same as <b>UnixLabels.open_process_args</b> , but redirects only the standard output of the new process.</p>

<p><b>Since</b> 4.08</p>

<p><i>val open_process_args_out</i> : <b>string -&gt; string array -&gt; out_channel</b></p>
<p>Same as <b>UnixLabels.open_process_args</b> , but redirects only the standard input of the new process.</p>

<p><b>Since</b> 4.08</p>

<p><i>val open_process_args_full</i> : <b>string -&gt;</b> <b>string array -&gt;</b> <b>string array -&gt; in_channel * out_channel * in_channel</b></p>
<p>Similar to <b>UnixLabels.open_process_args</b> , but the third argument specifies the environment passed to the new process. The result is a triple of channels connected respectively to the standard output, standard input, and standard error of the program.</p>

<p><b>Since</b> 4.08</p>

<p><i>val process_in_pid</i> : <b>in_channel -&gt; int</b></p>
<p>Return the pid of a process opened via <b>UnixLabels.open_process_args_in</b> or the pid of the shell opened via <b>UnixLabels.open_process_in</b> .</p>

<p><b>Since</b> 4.12</p>

<p><i>val process_out_pid</i> : <b>out_channel -&gt; int</b></p>
<p>Return the pid of a process opened via <b>UnixLabels.open_process_args_out</b> or the pid of the shell opened via <b>UnixLabels.open_process_out</b> .</p>

<p><b>Since</b> 4.12</p>

<p><i>val process_pid</i> : <b>in_channel * out_channel -&gt; int</b></p>
<p>Return the pid of a process opened via <b>UnixLabels.open_process_args</b> or the pid of the shell opened via <b>UnixLabels.open_process_args</b> .</p>

<p><b>Since</b> 4.12</p>

<p><i>val process_full_pid</i> : <b>in_channel * out_channel * in_channel -&gt; int</b></p>
<p>Return the pid of a process opened via <b>UnixLabels.open_process_args_full</b> or the pid of the shell opened via <b>UnixLabels.open_process_full</b> .</p>

<p><b>Since</b> 4.12</p>

<p><i>val close_process_in</i> : <b>in_channel -&gt; process_status</b></p>
<p>Close channels opened by <b>UnixLabels.open_process_in</b> , wait for the associated command to terminate, and return its termination status.</p>

<p><i>val close_process_out</i> : <b>out_channel -&gt; process_status</b></p>
<p>Close channels opened by <b>UnixLabels.open_process_out</b> , wait for the associated command to terminate, and return its termination status.</p>

<p><i>val close_process</i> : <b>in_channel * out_channel -&gt; process_status</b></p>
<p>Close channels opened by <b>UnixLabels.open_process</b> , wait for the associated command to terminate, and return its termination status.</p>

<p><i>val close_process_full</i> : <b>in_channel * out_channel * in_channel -&gt;</b> <b>process_status</b></p>
<p>Close channels opened by <b>UnixLabels.open_process_full</b> , wait for the associated command to terminate, and return its termination status.</p>

 <h3>Symbolic links</h3>
<p><i>val symlink</i> : <b>?to_dir:bool -&gt; src:string -&gt; dst:string -&gt; unit</b></p>

<p><b>symlink ?to_dir ~src ~dst</b> creates the file <b>dst</b> as a symbolic link to the file <b>src</b> . On Windows, <b>~to_dir</b> indicates if the symbolic link points to a directory or a file; if omitted, <b>symlink</b> examines <b>src</b> using <b>stat</b> and picks appropriately, if <b>src</b> does not exist then <b>false</b> is assumed (for this reason, it is recommended that the <b>~to_dir</b> parameter be specified in new code). On Unix, <b>~to_dir</b> is ignored.</p>
<p>Windows symbolic links are available in Windows Vista onwards. There are some important differences between Windows symlinks and their POSIX counterparts.</p>
<p>Windows symbolic links come in two flavours: directory and regular, which designate whether the symbolic link points to a directory or a file. The type must be correct - a directory symlink which actually points to a file cannot be selected with chdir and a file symlink which actually points to a directory cannot be read or written (note that Cygwin's emulation layer ignores this distinction).</p>
<p>When symbolic links are created to existing targets, this distinction doesn't matter and <b>symlink</b> will automatically create the correct kind of symbolic link. The distinction matters when a symbolic link is created to a non-existent target.</p>
<p>The other caveat is that by default symbolic links are a privileged operation. Administrators will always need to be running elevated (or with UAC disabled) and by default normal user accounts need to be granted the SeCreateSymbolicLinkPrivilege via Local Security Policy (secpol.msc) or via Active Directory.</p>

<p><b>UnixLabels.has_symlink</b> can be used to check that a process is able to create symbolic links.</p>

<p><i>val has_symlink</i> : <b>unit -&gt; bool</b></p>
<p>Returns <b>true</b> if the user is able to create symbolic links. On Windows, this indicates that the user not only has the SeCreateSymbolicLinkPrivilege but is also running elevated, if necessary. On other platforms, this is simply indicates that the symlink system call is available.</p>

<p><b>Since</b> 4.03</p>

<p><i>val readlink</i> : <b>string -&gt; string</b></p>
<p>Read the contents of a symbolic link.</p>

 <h3>Polling</h3>
<p><i>val select</i> : <b>read:file_descr list -&gt;</b> <b>write:file_descr list -&gt;</b> <b>except:file_descr list -&gt;</b> <b>timeout:float -&gt;</b> <b>file_descr list * file_descr list *</b> <b>file_descr list</b></p>
<p>Wait until some input/output operations become possible on some channels. The three list arguments are, respectively, a set of descriptors to check for reading (first argument), for writing (second argument), or for exceptional conditions (third argument). The fourth argument is the maximal timeout, in seconds; a negative fourth argument means no timeout (unbounded wait). The result is composed of three sets of descriptors: those ready for reading (first component), ready for writing (second component), and over which an exceptional condition is pending (third component).</p>
<p>On Windows, if one of descriptor lists exceeds <b>FD_SETSIZE</b> elements (64 by default), or if at least one non-socket file descriptor is used, the maximal timeout is capped to 2^32 milliseconds.</p>

 <h3>Locking</h3>
<p><i>type lock_command</i> = <b>Unix.lock_command</b> = <br/> | F_ULOCK (* Unlock a region <br/> *) <br/> | F_LOCK (* Lock a region for writing, and block if already locked <br/> *) <br/> | F_TLOCK (* Lock a region for writing, or fail if already locked <br/> *) <br/> | F_TEST (* Test a region for other process locks <br/> *) <br/> | F_RLOCK (* Lock a region for reading, and block if already locked <br/> *) <br/> | F_TRLOCK (* Lock a region for reading, or fail if already locked <br/> *)</p>

<p>Commands for <b>UnixLabels.lockf</b> .</p>

<p><i>val lockf</i> : <b>file_descr -&gt; mode:lock_command -&gt; len:int -&gt; unit</b></p>

<p><b>lockf fd ~mode ~len</b> puts a lock on a region of the file opened as <b>fd</b> . The region starts at the current read/write position for <b>fd</b> (as set by <b>UnixLabels.lseek</b> ), and extends <b>len</b> bytes forward if <b>len</b> is positive, <b>len</b> bytes backwards if <b>len</b> is negative, or to the end of the file if <b>len</b> is zero. A write lock prevents any other process from acquiring a read or write lock on the region. A read lock prevents any other process from acquiring a write lock on the region, but lets other processes acquire read locks on it.</p>
<p>The <b>F_LOCK</b> and <b>F_TLOCK</b> commands attempts to put a write lock on the specified region. The <b>F_RLOCK</b> and <b>F_TRLOCK</b> commands attempts to put a read lock on the specified region. If one or several locks put by another process prevent the current process from acquiring the lock, <b>F_LOCK</b> and <b>F_RLOCK</b> block until these locks are removed, while <b>F_TLOCK</b> and <b>F_TRLOCK</b> fail immediately with an exception. The <b>F_ULOCK</b> removes whatever locks the current process has on the specified region. Finally, the <b>F_TEST</b> command tests whether a write lock can be acquired on the specified region, without actually putting a lock. It returns immediately if successful, or fails otherwise.</p>
<p>What happens when a process tries to lock a region of a file that is already locked by the same process depends on the OS. On POSIX-compliant systems, the second lock operation succeeds and may &quot;promote&quot; the older lock from read lock to write lock. On Windows, the second lock operation will block or fail.</p>

 <h3>Signals</h3>
<p>Note: installation of signal handlers is performed via the functions <b>Sys.signal</b> and <b>Sys.set_signal</b> .</p>
<p><i>val kill</i> : <b>pid:int -&gt; signal:Sys.signal -&gt; unit</b></p>

<p><b>kill ~pid ~signal</b> sends signal number <b>signal</b> to the process with id <b>pid</b> .</p>
<p>On Windows: only the <b>Sys.sigkill</b> signal is emulated.</p>

<p><i>type sigprocmask_command</i> = <b>Unix.sigprocmask_command</b> = <br/> | SIG_SETMASK <br/> | SIG_BLOCK <br/> | SIG_UNBLOCK</p>

<p><i>val sigprocmask</i> : <b>mode:sigprocmask_command -&gt;</b> <b>Sys.signal list -&gt; Sys.signal list</b></p>

<p><b>sigprocmask ~mode sigs</b> changes the set of blocked signals. If <b>mode</b> is <b>SIG_SETMASK</b> , blocked signals are set to those in the list <b>sigs</b> . If <b>mode</b> is <b>SIG_BLOCK</b> , the signals in <b>sigs</b> are added to the set of blocked signals. If <b>mode</b> is <b>SIG_UNBLOCK</b> , the signals in <b>sigs</b> are removed from the set of blocked signals. <b>sigprocmask</b> returns the set of previously blocked signals.</p>
<p>Each domain, and each thread when the <b>Thread</b> module is loaded, has its own signal mask. <b>sigprocmask</b> only changes the mask of the current domain or current thread.</p>

<p><b>Raises Invalid_argument</b> on Windows (no inter-process signals on Windows)</p>

<p><i>val sigpending</i> : <b>unit -&gt; Sys.signal list</b></p>
<p>Return the set of blocked signals that are currently pending.</p>

<p><b>Raises Invalid_argument</b> on Windows (no inter-process signals on Windows)</p>

<p><i>val sigsuspend</i> : <b>Sys.signal list -&gt; unit</b></p>

<p><b>sigsuspend sigs</b> atomically sets the blocked signals to <b>sigs</b> and waits for a non-ignored, non-blocked signal to be delivered. On return, the blocked signals are reset to their initial value.</p>

<p><b>Raises Invalid_argument</b> on Windows (no inter-process signals on Windows)</p>

<p><i>val pause</i> : <b>unit -&gt; unit</b></p>
<p>Wait until a non-ignored, non-blocked signal is delivered.</p>

<p><b>Raises Invalid_argument</b> on Windows (no inter-process signals on Windows)</p>

<p><i>val sigwait</i> : <b>Sys.signal list -&gt; Sys.signal</b></p>

<p><b>sigwait sigs</b> waits until one of the signals in the list <b>sigs</b> becomes pending. It then removes this signal from the set of pending signals, and returns the number of this signal. Signal handlers attached to the signals in <b>sigs</b> will not be invoked. The signals <b>sigs</b> are expected to be blocked before calling <b>sigwait</b> .</p>

<p><b>Since</b> 5.4</p>

<p><b>Raises Invalid_argument</b> on Windows (no inter-process signals on Windows)</p>

 <h3>Time functions</h3>
<p><i>type process_times</i> = <b>Unix.process_times</b> = { <br/> tms_utime : <b>float</b> ; (* User time for the process <br/> *) <br/> tms_stime : <b>float</b> ; (* System time for the process <br/> *) <br/> tms_cutime : <b>float</b> ; (* User time for the children processes <br/> *) <br/> tms_cstime : <b>float</b> ; (* System time for the children processes <br/> *) <br/> }</p>

<p>The execution times (CPU times) of a process.</p>

<p><i>type tm</i> = <b>Unix.tm</b> = { <br/> tm_sec : <b>int</b> ; (* Seconds 0..60 <br/> *) <br/> tm_min : <b>int</b> ; (* Minutes 0..59 <br/> *) <br/> tm_hour : <b>int</b> ; (* Hours 0..23 <br/> *) <br/> tm_mday : <b>int</b> ; (* Day of month 1..31 <br/> *) <br/> tm_mon : <b>int</b> ; (* Month of year 0..11 <br/> *) <br/> tm_year : <b>int</b> ; (* Year - 1900 <br/> *) <br/> tm_wday : <b>int</b> ; (* Day of week (Sunday is 0) <br/> *) <br/> tm_yday : <b>int</b> ; (* Day of year 0..365 <br/> *) <br/> tm_isdst : <b>bool</b> ; (* Daylight time savings in effect <br/> *) <br/> }</p>

<p>The type representing wallclock time and calendar date.</p>

<p><i>val time</i> : <b>unit -&gt; float</b></p>
<p>Return the current time since 00:00:00 GMT, Jan. 1, 1970, in seconds.</p>

<p><i>val gettimeofday</i> : <b>unit -&gt; float</b></p>
<p>Same as <b>UnixLabels.time</b> , but with resolution better than 1 second.</p>

<p><i>val gmtime</i> : <b>float -&gt; tm</b></p>
<p>Convert a time in seconds, as returned by <b>UnixLabels.time</b> , into a date and a time. Assumes UTC (Coordinated Universal Time), also known as GMT. To perform the inverse conversion, set the TZ environment variable to &quot;UTC&quot;, use <b>UnixLabels.mktime</b> , and then restore the original value of TZ.</p>

<p><i>val localtime</i> : <b>float -&gt; tm</b></p>
<p>Convert a time in seconds, as returned by <b>UnixLabels.time</b> , into a date and a time. Assumes the local time zone. The function performing the inverse conversion is <b>UnixLabels.mktime</b> .</p>

<p><i>val mktime</i> : <b>tm -&gt; float * tm</b></p>
<p>Convert a date and time, specified by the <b>tm</b> argument, into a time in seconds, as returned by <b>UnixLabels.time</b> . The <b>tm_isdst</b> , <b>tm_wday</b> and <b>tm_yday</b> fields of <b>tm</b> are ignored. Also return a normalized copy of the given <b>tm</b> record, with the <b>tm_wday</b> , <b>tm_yday</b> , and <b>tm_isdst</b> fields recomputed from the other fields, and the other fields normalized (so that, e.g., 40 October is changed into 9 November). The <b>tm</b> argument is interpreted in the local time zone.</p>

<p><i>val alarm</i> : <b>int -&gt; int</b></p>
<p>Schedule a <b>SIGALRM</b> signal after the given number of seconds.</p>

<p><b>Raises Invalid_argument</b> on Windows</p>

<p><i>val sleep</i> : <b>int -&gt; unit</b></p>
<p>Stop execution for the given number of seconds.</p>

<p><i>val sleepf</i> : <b>float -&gt; unit</b></p>
<p>Stop execution for the given number of seconds. Like <b>sleep</b> , but fractions of seconds are supported.</p>

<p><b>Since</b> 4.12</p>

<p><i>val times</i> : <b>unit -&gt; process_times</b></p>
<p>Return the execution times of the process.</p>
<p>On Windows: partially implemented, will not report timings for child processes.</p>

<p><i>val utimes</i> : <b>string -&gt; access:float -&gt; modif:float -&gt; unit</b></p>
<p>Set the last access time (second arg) and last modification time (third arg) for a file. Times are expressed in seconds from 00:00:00 GMT, Jan. 1, 1970. If both times are <b>0.0</b> , the access and last modification times are both set to the current time.</p>

<p><i>type interval_timer</i> = <b>Unix.interval_timer</b> = <br/> | ITIMER_REAL (* decrements in real time, and sends the signal <b>SIGALRM</b> when expired. <br/> *) <br/> | ITIMER_VIRTUAL (* decrements in process virtual time, and sends <b>SIGVTALRM</b> when expired. <br/> *) <br/> | ITIMER_PROF (* (for profiling) decrements both when the process is running and when the system is running on behalf of the process; it sends <b>SIGPROF</b> when expired. <br/> *)</p>

<p>The three kinds of interval timers.</p>

<p><i>type interval_timer_status</i> = <b>Unix.interval_timer_status</b> = { <br/> it_interval : <b>float</b> ; (* Period <br/> *) <br/> it_value : <b>float</b> ; (* Current value of the timer <br/> *) <br/> }</p>

<p>The type describing the status of an interval timer</p>

<p><i>val getitimer</i> : <b>interval_timer -&gt; interval_timer_status</b></p>
<p>Return the current status of the given interval timer.</p>

<p><b>Raises Invalid_argument</b> on Windows</p>

<p><i>val setitimer</i> : <b>interval_timer -&gt;</b> <b>interval_timer_status -&gt; interval_timer_status</b></p>

<p><b>setitimer t s</b> sets the interval timer <b>t</b> and returns its previous status. The <b>s</b> argument is interpreted as follows: <b>s.it_value</b> , if nonzero, is the time to the next timer expiration; <b>s.it_interval</b> , if nonzero, specifies a value to be used in reloading <b>it_value</b> when the timer expires. Setting <b>s.it_value</b> to zero disables the timer. Setting <b>s.it_interval</b> to zero causes the timer to be disabled after its next expiration.</p>

<p><b>Raises Invalid_argument</b> on Windows</p>

 <h3>User id, group id</h3>
<p><i>val getuid</i> : <b>unit -&gt; int</b></p>
<p>Return the user id of the user executing the process.</p>
<p>On Windows: always returns <b>1</b> .</p>

<p><i>val geteuid</i> : <b>unit -&gt; int</b></p>
<p>Return the effective user id under which the process runs.</p>
<p>On Windows: always returns <b>1</b> .</p>

<p><i>val setuid</i> : <b>int -&gt; unit</b></p>
<p>Set the real user id and effective user id for the process.</p>

<p><b>Raises Invalid_argument</b> on Windows</p>

<p><i>val getgid</i> : <b>unit -&gt; int</b></p>
<p>Return the group id of the user executing the process.</p>
<p>On Windows: always returns <b>1</b> .</p>

<p><i>val getegid</i> : <b>unit -&gt; int</b></p>
<p>Return the effective group id under which the process runs.</p>
<p>On Windows: always returns <b>1</b> .</p>

<p><i>val setgid</i> : <b>int -&gt; unit</b></p>
<p>Set the real group id and effective group id for the process.</p>

<p><b>Raises Invalid_argument</b> on Windows</p>

<p><i>val getgroups</i> : <b>unit -&gt; int array</b></p>
<p>Return the list of groups to which the user executing the process belongs.</p>
<p>On Windows: always returns <b>[|1|]</b> .</p>

<p><i>val setgroups</i> : <b>int array -&gt; unit</b></p>

<p><b>setgroups groups</b> sets the supplementary group IDs for the calling process. Appropriate privileges are required.</p>

<p><b>Raises Invalid_argument</b> on Windows</p>

<p><i>val initgroups</i> : <b>string -&gt; int -&gt; unit</b></p>

<p><b>initgroups user group</b> initializes the group access list by reading the group database /etc/group and using all groups of which <b>user</b> is a member. The additional group <b>group</b> is also added to the list.</p>

<p><b>Raises Invalid_argument</b> on Windows</p>

<p><i>type passwd_entry</i> = <b>Unix.passwd_entry</b> = { <br/> pw_name : <b>string</b> ; <br/> pw_passwd : <b>string</b> ; <br/> pw_uid : <b>int</b> ; <br/> pw_gid : <b>int</b> ; <br/> pw_gecos : <b>string</b> ; <br/> pw_dir : <b>string</b> ; <br/> pw_shell : <b>string</b> ; <br/> }</p>

<p>Structure of entries in the <b>passwd</b> database.</p>

<p><i>type group_entry</i> = <b>Unix.group_entry</b> = { <br/> gr_name : <b>string</b> ; <br/> gr_passwd : <b>string</b> ; <br/> gr_gid : <b>int</b> ; <br/> gr_mem : <b>string array</b> ; <br/> }</p>

<p>Structure of entries in the <b>groups</b> database.</p>

<p><i>val getlogin</i> : <b>unit -&gt; string</b></p>
<p>Return the login name of the user executing the process.</p>

<p><i>val getpwnam</i> : <b>string -&gt; passwd_entry</b></p>
<p>Find an entry in <b>passwd</b> with the given name.</p>

<p><b>Raises Not_found</b> if no such entry exists, or always on Windows.</p>

<p><i>val getgrnam</i> : <b>string -&gt; group_entry</b></p>
<p>Find an entry in <b>group</b> with the given name.</p>

<p><b>Raises Not_found</b> if no such entry exists, or always on Windows.</p>

<p><i>val getpwuid</i> : <b>int -&gt; passwd_entry</b></p>
<p>Find an entry in <b>passwd</b> with the given user id.</p>

<p><b>Raises Not_found</b> if no such entry exists, or always on Windows.</p>

<p><i>val getgrgid</i> : <b>int -&gt; group_entry</b></p>
<p>Find an entry in <b>group</b> with the given group id.</p>

<p><b>Raises Not_found</b> if no such entry exists, or always on Windows.</p>

 <h3>Internet addresses</h3>
<p><i>type inet_addr</i> = <b>Unix.inet_addr</b></p>

<p>The abstract type of Internet addresses.</p>

<p><i>val inet_addr_of_string</i> : <b>string -&gt; inet_addr</b></p>
<p>Conversion from the printable representation of an Internet address to its internal representation. The argument string consists of 4 numbers separated by periods ( <b>XXX.YYY.ZZZ.TTT</b> ) for IPv4 addresses, and up to 8 numbers separated by colons for IPv6 addresses.</p>

<p><b>Raises Failure</b> when given a string that does not match these formats.</p>

<p><i>val string_of_inet_addr</i> : <b>inet_addr -&gt; string</b></p>
<p>Return the printable representation of the given Internet address. See <b>UnixLabels.inet_addr_of_string</b> for a description of the printable representation.</p>

<p><i>val inet_addr_any</i> : <b>inet_addr</b></p>
<p>A special IPv4 address, for use only with <b>bind</b> , representing all the Internet addresses that the host machine possesses.</p>

<p><i>val inet_addr_loopback</i> : <b>inet_addr</b></p>
<p>A special IPv4 address representing the host machine ( <b>127.0.0.1</b> ).</p>

<p><i>val inet6_addr_any</i> : <b>inet_addr</b></p>
<p>A special IPv6 address, for use only with <b>bind</b> , representing all the Internet addresses that the host machine possesses.</p>

<p><i>val inet6_addr_loopback</i> : <b>inet_addr</b></p>
<p>A special IPv6 address representing the host machine ( <b>::1</b> ).</p>

<p><i>val is_inet6_addr</i> : <b>inet_addr -&gt; bool</b></p>
<p>Whether the given <b>inet_addr</b> is an IPv6 address.</p>

<p><b>Since</b> 4.12</p>

 <h3>Sockets</h3>
<p><i>type socket_domain</i> = <b>Unix.socket_domain</b> = <br/> | PF_UNIX (* Unix domain <br/> *) <br/> | PF_INET (* Internet domain (IPv4) <br/> *) <br/> | PF_INET6 (* Internet domain (IPv6) <br/> *)</p>

<p>The type of socket domains. Not all platforms support IPv6 sockets (type <b>PF_INET6</b> ).</p>
<p>On Windows: <b>PF_UNIX</b> supported since 4.14.0 on Windows 10 1803 and later.</p>

<p><i>type socket_type</i> = <b>Unix.socket_type</b> = <br/> | SOCK_STREAM (* Stream socket <br/> *) <br/> | SOCK_DGRAM (* Datagram socket <br/> *) <br/> | SOCK_RAW (* Raw socket <br/> *) <br/> | SOCK_SEQPACKET (* Sequenced packets socket <br/> *)</p>

<p>The type of socket kinds, specifying the semantics of communications. <b>SOCK_SEQPACKET</b> is included for completeness, but is rarely supported by the OS, and needs system calls that are not available in this library.</p>

<p><i>type sockaddr</i> = <b>Unix.sockaddr</b> = <br/> | ADDR_UNIX <b>of</b> <b>string</b> <br/> | ADDR_INET <b>of</b> <b>inet_addr * int</b></p>

<p>The type of socket addresses. <b>ADDR_UNIX name</b> is a socket address in the Unix domain; <b>name</b> is a file name in the file system. <b>ADDR_INET(addr,port)</b> is a socket address in the Internet domain; <b>addr</b> is the Internet address of the machine, and <b>port</b> is the port number.</p>

<p><i>val socket</i> : <b>?cloexec:bool -&gt;</b> <b>domain:socket_domain -&gt;</b> <b>kind:socket_type -&gt; protocol:int -&gt; file_descr</b></p>
<p>Create a new socket in the given domain, and with the given kind. The third argument is the protocol type; 0 selects the default protocol for that kind of sockets. See <b>UnixLabels.set_close_on_exec</b> for documentation on the <b>cloexec</b> optional argument.</p>

<p><i>val domain_of_sockaddr</i> : <b>sockaddr -&gt; socket_domain</b></p>
<p>Return the socket domain adequate for the given socket address.</p>

<p><i>val socketpair</i> : <b>?cloexec:bool -&gt;</b> <b>domain:socket_domain -&gt;</b> <b>kind:socket_type -&gt;</b> <b>protocol:int -&gt; file_descr * file_descr</b></p>
<p>Create a pair of unnamed sockets, connected together. See <b>UnixLabels.set_close_on_exec</b> for documentation on the <b>cloexec</b> optional argument.</p>

<p><i>val accept</i> : <b>?cloexec:bool -&gt;</b> <b>file_descr -&gt; file_descr * sockaddr</b></p>
<p>Accept connections on the given socket. The returned descriptor is a socket connected to the client; the returned address is the address of the connecting client. See <b>UnixLabels.set_close_on_exec</b> for documentation on the <b>cloexec</b> optional argument.</p>

<p><i>val bind</i> : <b>file_descr -&gt; addr:sockaddr -&gt; unit</b></p>
<p>Bind a socket to an address.</p>

<p><i>val connect</i> : <b>file_descr -&gt; addr:sockaddr -&gt; unit</b></p>
<p>Connect a socket to an address.</p>

<p><i>val listen</i> : <b>file_descr -&gt; max:int -&gt; unit</b></p>
<p>Set up a socket for receiving connection requests. The integer argument is the maximal number of pending requests.</p>

<p><i>type shutdown_command</i> = <b>Unix.shutdown_command</b> = <br/> | SHUTDOWN_RECEIVE (* Close for receiving <br/> *) <br/> | SHUTDOWN_SEND (* Close for sending <br/> *) <br/> | SHUTDOWN_ALL (* Close both <br/> *)</p>

<p>The type of commands for <b>shutdown</b> .</p>

<p><i>val shutdown</i> : <b>file_descr -&gt; mode:shutdown_command -&gt; unit</b></p>
<p>Shutdown a socket connection. <b>SHUTDOWN_SEND</b> as second argument causes reads on the other end of the connection to return an end-of-file condition. <b>SHUTDOWN_RECEIVE</b> causes writes on the other end of the connection to return a closed pipe condition ( <b>SIGPIPE</b> signal).</p>

<p><i>val getsockname</i> : <b>file_descr -&gt; sockaddr</b></p>
<p>Return the address of the given socket.</p>

<p><i>val getpeername</i> : <b>file_descr -&gt; sockaddr</b></p>
<p>Return the address of the host connected to the given socket.</p>

<p><i>type msg_flag</i> = <b>Unix.msg_flag</b> = <br/> | MSG_OOB <br/> | MSG_DONTROUTE <br/> | MSG_PEEK</p>

<p>The flags for <b>UnixLabels.recv</b> , <b>UnixLabels.recvfrom</b> , <b>UnixLabels.send</b> and <b>UnixLabels.sendto</b> .</p>

<p><i>val recv</i> : <b>file_descr -&gt;</b> <b>buf:bytes -&gt; pos:int -&gt; len:int -&gt; mode:msg_flag list -&gt; int</b></p>
<p>Receive data from a connected socket.</p>

<p><i>val recvfrom</i> : <b>file_descr -&gt;</b> <b>buf:bytes -&gt;</b> <b>pos:int -&gt;</b> <b>len:int -&gt; mode:msg_flag list -&gt; int * sockaddr</b></p>
<p>Receive data from an unconnected socket.</p>

<p><i>val send</i> : <b>file_descr -&gt;</b> <b>buf:bytes -&gt; pos:int -&gt; len:int -&gt; mode:msg_flag list -&gt; int</b></p>
<p>Send data over a connected socket.</p>

<p><i>val send_substring</i> : <b>file_descr -&gt;</b> <b>buf:string -&gt; pos:int -&gt; len:int -&gt; mode:msg_flag list -&gt; int</b></p>
<p>Same as <b>send</b> , but take the data from a string instead of a byte sequence.</p>

<p><b>Since</b> 4.02</p>

<p><i>val sendto</i> : <b>file_descr -&gt;</b> <b>buf:bytes -&gt;</b> <b>pos:int -&gt;</b> <b>len:int -&gt; mode:msg_flag list -&gt; addr:sockaddr -&gt; int</b></p>
<p>Send data over an unconnected socket.</p>

<p><i>val sendto_substring</i> : <b>file_descr -&gt;</b> <b>buf:string -&gt;</b> <b>pos:int -&gt;</b> <b>len:int -&gt; mode:msg_flag list -&gt; sockaddr -&gt; int</b></p>
<p>Same as <b>sendto</b> , but take the data from a string instead of a byte sequence.</p>

<p><b>Since</b> 4.02</p>

 <h3>Socket options</h3>
<p><i>type socket_bool_option</i> = <b>Unix.socket_bool_option</b> = <br/> | SO_DEBUG (* Record debugging information <br/> *) <br/> | SO_BROADCAST (* Permit sending of broadcast messages <br/> *) <br/> | SO_REUSEADDR (* Allow reuse of local addresses for bind <br/> *) <br/> | SO_KEEPALIVE (* Keep connection active <br/> *) <br/> | SO_DONTROUTE (* Bypass the standard routing algorithms <br/> *) <br/> | SO_OOBINLINE (* Leave out-of-band data in line <br/> *) <br/> | SO_ACCEPTCONN (* Report whether socket listening is enabled <br/> *) <br/> | TCP_NODELAY (* Control the Nagle algorithm for TCP sockets <br/> *) <br/> | IPV6_ONLY (* Forbid binding an IPv6 socket to an IPv4 address <br/> *) <br/> | SO_REUSEPORT (* Allow reuse of address and port bindings.</p>

<p><b>Since</b> 4.12. <br/> *)</p>

<p>The socket options that can be consulted with <b>UnixLabels.getsockopt</b> and modified with <b>UnixLabels.setsockopt</b> . These options have a boolean ( <b>true</b> / <b>false</b> ) value.</p>

<p><i>type socket_int_option</i> = <b>Unix.socket_int_option</b> = <br/> | SO_SNDBUF (* Size of send buffer <br/> *) <br/> | SO_RCVBUF (* Size of received buffer <br/> *) <br/> | SO_ERROR (* .B &quot;Deprecated.&quot; Use Unix.getsockopt_error instead.</p>

<p>Deprecated. Use <b>UnixLabels.getsockopt_error</b> instead. <br/> *) <br/> | SO_TYPE (* Report the socket type <br/> *) <br/> | SO_RCVLOWAT (* Minimum number of bytes to process for input operations <br/> *) <br/> | SO_SNDLOWAT (* Minimum number of bytes to process for output operations <br/> *)</p>

<p>The socket options that can be consulted with <b>UnixLabels.getsockopt_int</b> and modified with <b>UnixLabels.setsockopt_int</b> . These options have an integer value.</p>

<p><i>type socket_optint_option</i> = <b>Unix.socket_optint_option</b> = <br/> | SO_LINGER (* Whether to linger on closed connections that have data present, and for how long (in seconds) <br/> *)</p>

<p>The socket options that can be consulted with <b>UnixLabels.getsockopt_optint</b> and modified with <b>UnixLabels.setsockopt_optint</b> . These options have a value of type <b>int option</b> , with <b>None</b> meaning ``disabled''.</p>

<p><i>type socket_float_option</i> = <b>Unix.socket_float_option</b> = <br/> | SO_RCVTIMEO (* Timeout for input operations <br/> *) <br/> | SO_SNDTIMEO (* Timeout for output operations <br/> *)</p>

<p>The socket options that can be consulted with <b>UnixLabels.getsockopt_float</b> and modified with <b>UnixLabels.setsockopt_float</b> . These options have a floating-point value representing a time in seconds. The value 0 means infinite timeout.</p>

<p><i>val getsockopt</i> : <b>file_descr -&gt; socket_bool_option -&gt; bool</b></p>
<p>Return the current status of a boolean-valued option in the given socket.</p>

<p><i>val setsockopt</i> : <b>file_descr -&gt; socket_bool_option -&gt; bool -&gt; unit</b></p>
<p>Set or clear a boolean-valued option in the given socket.</p>

<p><i>val getsockopt_int</i> : <b>file_descr -&gt; socket_int_option -&gt; int</b></p>
<p>Same as <b>UnixLabels.getsockopt</b> for an integer-valued socket option.</p>

<p><i>val setsockopt_int</i> : <b>file_descr -&gt; socket_int_option -&gt; int -&gt; unit</b></p>
<p>Same as <b>UnixLabels.setsockopt</b> for an integer-valued socket option.</p>

<p><i>val getsockopt_optint</i> : <b>file_descr -&gt; socket_optint_option -&gt; int option</b></p>
<p>Same as <b>UnixLabels.getsockopt</b> for a socket option whose value is an <b>int option</b> .</p>

<p><i>val setsockopt_optint</i> : <b>file_descr -&gt;</b> <b>socket_optint_option -&gt; int option -&gt; unit</b></p>
<p>Same as <b>UnixLabels.setsockopt</b> for a socket option whose value is an <b>int option</b> .</p>

<p><i>val getsockopt_float</i> : <b>file_descr -&gt; socket_float_option -&gt; float</b></p>
<p>Same as <b>UnixLabels.getsockopt</b> for a socket option whose value is a floating-point number.</p>

<p><i>val setsockopt_float</i> : <b>file_descr -&gt; socket_float_option -&gt; float -&gt; unit</b></p>
<p>Same as <b>UnixLabels.setsockopt</b> for a socket option whose value is a floating-point number.</p>

<p><i>val getsockopt_error</i> : <b>file_descr -&gt; error option</b></p>
<p>Return the error condition associated with the given socket, and clear it.</p>

 <h3>High-level network connection functions</h3>
<p><i>val open_connection</i> : <b>sockaddr -&gt; in_channel * out_channel</b></p>
<p>Connect to a server at the given address. Return a pair of buffered channels connected to the server. Remember to call <b>flush</b> on the output channel at the right times to ensure correct synchronization.</p>
<p>The two channels returned by <b>open_connection</b> share a descriptor to a socket. Therefore, when the connection is over, you should call <b>close_out</b> on the output channel, which will also close the underlying socket. Do not call <b>close_in</b> on the input channel; it will be collected by the GC eventually.</p>

<p><i>val shutdown_connection</i> : <b>in_channel -&gt; unit</b></p>
<p>``Shut down'' a connection established with <b>UnixLabels.open_connection</b> ; that is, transmit an end-of-file condition to the server reading on the other side of the connection. This does not close the socket and the channels used by the connection. See <b>Unix.open_connection</b> for how to close them once the connection is over.</p>

<p><i>val establish_server</i> : <b>(in_channel -&gt; out_channel -&gt; unit) -&gt;</b> <b>addr:sockaddr -&gt; unit</b></p>
<p>Establish a server on the given address. The function given as first argument is called for each connection with two buffered channels connected to the client. A new process is created for each connection. The function <b>UnixLabels.establish_server</b> never returns normally.</p>
<p>The two channels given to the function share a descriptor to a socket. The function does not need to close the channels, since this occurs automatically when the function returns. If the function prefers explicit closing, it should close the output channel using <b>close_out</b> and leave the input channel unclosed, for reasons explained in <b>Unix.in_channel_of_descr</b> .</p>

<p><b>Raises Invalid_argument</b> on Windows. Use threads instead.</p>

 <h3>Host and protocol databases</h3>
<p><i>type host_entry</i> = <b>Unix.host_entry</b> = { <br/> h_name : <b>string</b> ; <br/> h_aliases : <b>string array</b> ; <br/> h_addrtype : <b>socket_domain</b> ; <br/> h_addr_list : <b>inet_addr array</b> ; <br/> }</p>

<p>Structure of entries in the <b>hosts</b> database.</p>

<p><i>type protocol_entry</i> = <b>Unix.protocol_entry</b> = { <br/> p_name : <b>string</b> ; <br/> p_aliases : <b>string array</b> ; <br/> p_proto : <b>int</b> ; <br/> }</p>

<p>Structure of entries in the <b>protocols</b> database.</p>

<p><i>type service_entry</i> = <b>Unix.service_entry</b> = { <br/> s_name : <b>string</b> ; <br/> s_aliases : <b>string array</b> ; <br/> s_port : <b>int</b> ; <br/> s_proto : <b>string</b> ; <br/> }</p>

<p>Structure of entries in the <b>services</b> database.</p>

<p><i>val gethostname</i> : <b>unit -&gt; string</b></p>
<p>Return the name of the local host.</p>

<p><i>val gethostbyname</i> : <b>string -&gt; host_entry</b></p>
<p>Find an entry in <b>hosts</b> with the given name.</p>

<p><b>Raises Not_found</b> if no such entry exists.</p>

<p><i>val gethostbyaddr</i> : <b>inet_addr -&gt; host_entry</b></p>
<p>Find an entry in <b>hosts</b> with the given address.</p>

<p><b>Raises Not_found</b> if no such entry exists.</p>

<p><i>val getprotobyname</i> : <b>string -&gt; protocol_entry</b></p>
<p>Find an entry in <b>protocols</b> with the given name.</p>

<p><b>Raises Not_found</b> if no such entry exists.</p>

<p><i>val getprotobynumber</i> : <b>int -&gt; protocol_entry</b></p>
<p>Find an entry in <b>protocols</b> with the given protocol number.</p>

<p><b>Raises Not_found</b> if no such entry exists.</p>

<p><i>val getservbyname</i> : <b>string -&gt; protocol:string -&gt; service_entry</b></p>
<p>Find an entry in <b>services</b> with the given name.</p>

<p><b>Raises Not_found</b> if no such entry exists.</p>

<p><i>val getservbyport</i> : <b>int -&gt; protocol:string -&gt; service_entry</b></p>
<p>Find an entry in <b>services</b> with the given service number.</p>

<p><b>Raises Not_found</b> if no such entry exists.</p>

<p><i>type addr_info</i> = <b>Unix.addr_info</b> = { <br/> ai_family : <b>socket_domain</b> ; (* Socket domain <br/> *) <br/> ai_socktype : <b>socket_type</b> ; (* Socket type <br/> *) <br/> ai_protocol : <b>int</b> ; (* Socket protocol number <br/> *) <br/> ai_addr : <b>sockaddr</b> ; (* Address <br/> *) <br/> ai_canonname : <b>string</b> ; (* Canonical host name <br/> *) <br/> }</p>

<p>Address information returned by <b>UnixLabels.getaddrinfo</b> .</p>

<p><i>type getaddrinfo_option</i> = <b>Unix.getaddrinfo_option</b> = <br/> | AI_FAMILY <b>of</b> <b>socket_domain</b> <i> </i> <br/> (* Impose the given socket domain <br/> *) <br/> | AI_SOCKTYPE <b>of</b> <b>socket_type</b> <i> </i> <br/> (* Impose the given socket type <br/> *) <br/> | AI_PROTOCOL <b>of</b> <b>int</b> <i> </i> <br/> (* Impose the given protocol <br/> *) <br/> | AI_NUMERICHOST (* Do not call name resolver, expect numeric IP address <br/> *) <br/> | AI_CANONNAME (* Fill the <b>ai_canonname</b> field of the result <br/> *) <br/> | AI_PASSIVE (* Set address to ``any'' address for use with <b>UnixLabels.bind</b></p>
<p> <br/> *)</p>

<p>Options to <b>UnixLabels.getaddrinfo</b> .</p>

<p><i>val getaddrinfo</i> : <b>string -&gt;</b> <b>string -&gt; getaddrinfo_option list -&gt; addr_info list</b></p>

<p><b>getaddrinfo host service opts</b> returns a list of <b>UnixLabels.addr_info</b> records describing socket parameters and addresses suitable for communicating with the given host and service. The empty list is returned if the host or service names are unknown, or the constraints expressed in <b>opts</b> cannot be satisfied.</p>

<p><b>host</b> is either a host name or the string representation of an IP address. <b>host</b> can be given as the empty string; in this case, the ``any'' address or the ``loopback'' address are used, depending whether <b>opts</b> contains <b>AI_PASSIVE</b> . <b>service</b> is either a service name or the string representation of a port number. <b>service</b> can be given as the empty string; in this case, the port field of the returned addresses is set to 0. <b>opts</b> is a possibly empty list of options that allows the caller to force a particular socket domain (e.g. IPv6 only or IPv4 only) or a particular socket type (e.g. TCP only or UDP only).</p>

<p><i>type name_info</i> = <b>Unix.name_info</b> = { <br/> ni_hostname : <b>string</b> ; (* Name or IP address of host <br/> *) <br/> ni_service : <b>string</b> ; (* Name of service or port number <br/> *) <br/> }</p>

<p>Host and service information returned by <b>UnixLabels.getnameinfo</b> .</p>

<p><i>type getnameinfo_option</i> = <b>Unix.getnameinfo_option</b> = <br/> | NI_NOFQDN (* Do not qualify local host names <br/> *) <br/> | NI_NUMERICHOST (* Always return host as IP address <br/> *) <br/> | NI_NAMEREQD (* Fail if host name cannot be determined <br/> *) <br/> | NI_NUMERICSERV (* Always return service as port number <br/> *) <br/> | NI_DGRAM (* Consider the service as UDP-based instead of the default TCP <br/> *)</p>

<p>Options to <b>UnixLabels.getnameinfo</b> .</p>

<p><i>val getnameinfo</i> : <b>sockaddr -&gt;</b> <b>getnameinfo_option list -&gt; name_info</b></p>

<p><b>getnameinfo addr opts</b> returns the host name and service name corresponding to the socket address <b>addr</b> . <b>opts</b> is a possibly empty list of options that governs how these names are obtained.</p>

<p><b>Raises Not_found</b> if an error occurs.</p>

 <h3>Terminal interface</h3>
<p>The following functions implement the POSIX standard terminal interface. They provide control over asynchronous communication ports and pseudo-terminals. Refer to the <b>termios</b> man page for a complete description.</p>
<p><i>type terminal_io</i> = <b>Unix.terminal_io</b> = {</p>
<p><b>mutable</b> c_ignbrk : <b>bool</b> ; (* Ignore the break condition. <br/> *)</p>
<p><b>mutable</b> c_brkint : <b>bool</b> ; (* Signal interrupt on break condition. <br/> *)</p>
<p><b>mutable</b> c_ignpar : <b>bool</b> ; (* Ignore characters with parity errors. <br/> *)</p>
<p><b>mutable</b> c_parmrk : <b>bool</b> ; (* Mark parity errors. <br/> *)</p>
<p><b>mutable</b> c_inpck : <b>bool</b> ; (* Enable parity check on input. <br/> *)</p>
<p><b>mutable</b> c_istrip : <b>bool</b> ; (* Strip 8th bit on input characters. <br/> *)</p>
<p><b>mutable</b> c_inlcr : <b>bool</b> ; (* Map NL to CR on input. <br/> *)</p>
<p><b>mutable</b> c_igncr : <b>bool</b> ; (* Ignore CR on input. <br/> *)</p>
<p><b>mutable</b> c_icrnl : <b>bool</b> ; (* Map CR to NL on input. <br/> *)</p>
<p><b>mutable</b> c_ixon : <b>bool</b> ; (* Recognize XON/XOFF characters on input. <br/> *)</p>
<p><b>mutable</b> c_ixoff : <b>bool</b> ; (* Emit XON/XOFF chars to control input flow. <br/> *)</p>
<p><b>mutable</b> c_opost : <b>bool</b> ; (* Enable output processing. <br/> *)</p>
<p><b>mutable</b> c_obaud : <b>int</b> ; (* Output baud rate (0 means close connection). <br/> *)</p>
<p><b>mutable</b> c_ibaud : <b>int</b> ; (* Input baud rate. <br/> *)</p>
<p><b>mutable</b> c_csize : <b>int</b> ; (* Number of bits per character (5-8). <br/> *)</p>
<p><b>mutable</b> c_cstopb : <b>int</b> ; (* Number of stop bits (1-2). <br/> *)</p>
<p><b>mutable</b> c_cread : <b>bool</b> ; (* Reception is enabled. <br/> *)</p>
<p><b>mutable</b> c_parenb : <b>bool</b> ; (* Enable parity generation and detection. <br/> *)</p>
<p><b>mutable</b> c_parodd : <b>bool</b> ; (* Specify odd parity instead of even. <br/> *)</p>
<p><b>mutable</b> c_hupcl : <b>bool</b> ; (* Hang up on last close. <br/> *)</p>
<p><b>mutable</b> c_clocal : <b>bool</b> ; (* Ignore modem status lines. <br/> *)</p>
<p><b>mutable</b> c_isig : <b>bool</b> ; (* Generate signal on INTR, QUIT, SUSP. <br/> *)</p>
<p><b>mutable</b> c_icanon : <b>bool</b> ; (* Enable canonical processing (line buffering and editing) <br/> *)</p>
<p><b>mutable</b> c_noflsh : <b>bool</b> ; (* Disable flush after INTR, QUIT, SUSP. <br/> *)</p>
<p><b>mutable</b> c_echo : <b>bool</b> ; (* Echo input characters. <br/> *)</p>
<p><b>mutable</b> c_echoe : <b>bool</b> ; (* Echo ERASE (to erase previous character). <br/> *)</p>
<p><b>mutable</b> c_echok : <b>bool</b> ; (* Echo KILL (to erase the current line). <br/> *)</p>
<p><b>mutable</b> c_echonl : <b>bool</b> ; (* Echo NL even if c_echo is not set. <br/> *)</p>
<p><b>mutable</b> c_vintr : <b>char</b> ; (* Interrupt character (usually ctrl-C). <br/> *)</p>
<p><b>mutable</b> c_vquit : <b>char</b> ; (* Quit character (usually ctrl-\). <br/> *)</p>
<p><b>mutable</b> c_verase : <b>char</b> ; (* Erase character (usually DEL or ctrl-H). <br/> *)</p>
<p><b>mutable</b> c_vkill : <b>char</b> ; (* Kill line character (usually ctrl-U). <br/> *)</p>
<p><b>mutable</b> c_veof : <b>char</b> ; (* End-of-file character (usually ctrl-D). <br/> *)</p>
<p><b>mutable</b> c_veol : <b>char</b> ; (* Alternate end-of-line char. (usually none). <br/> *)</p>
<p><b>mutable</b> c_vmin : <b>int</b> ; (* Minimum number of characters to read before the read request is satisfied. <br/> *)</p>
<p><b>mutable</b> c_vtime : <b>int</b> ; (* Maximum read wait (in 0.1s units). <br/> *)</p>
<p><b>mutable</b> c_vstart : <b>char</b> ; (* Start character (usually ctrl-Q). <br/> *)</p>
<p><b>mutable</b> c_vstop : <b>char</b> ; (* Stop character (usually ctrl-S). <br/> *) <br/> }</p>

<p><i>val tcgetattr</i> : <b>file_descr -&gt; terminal_io</b></p>
<p>Return the status of the terminal referred to by the given file descriptor.</p>

<p><b>Raises Invalid_argument</b> on Windows</p>

<p><i>type setattr_when</i> = <b>Unix.setattr_when</b> = <br/> | TCSANOW <br/> | TCSADRAIN <br/> | TCSAFLUSH</p>

<p><i>val tcsetattr</i> : <b>file_descr -&gt;</b> <b>mode:setattr_when -&gt; terminal_io -&gt; unit</b></p>
<p>Set the status of the terminal referred to by the given file descriptor. The second argument indicates when the status change takes place: immediately ( <b>TCSANOW</b> ), when all pending output has been transmitted ( <b>TCSADRAIN</b> ), or after flushing all input that has been received but not read ( <b>TCSAFLUSH</b> ). <b>TCSADRAIN</b> is recommended when changing the output parameters; <b>TCSAFLUSH</b> , when changing the input parameters.</p>

<p><b>Raises Invalid_argument</b> on Windows</p>

<p><i>val tcsendbreak</i> : <b>file_descr -&gt; duration:int -&gt; unit</b></p>
<p>Send a break condition on the given file descriptor. The second argument is the duration of the break, in 0.1s units; 0 means standard duration (0.25s).</p>

<p><b>Raises Invalid_argument</b> on Windows</p>

<p><i>val tcdrain</i> : <b>file_descr -&gt; unit</b></p>
<p>Waits until all output written on the given file descriptor has been transmitted.</p>

<p><b>Raises Invalid_argument</b> on Windows</p>

<p><i>type flush_queue</i> = <b>Unix.flush_queue</b> = <br/> | TCIFLUSH <br/> | TCOFLUSH <br/> | TCIOFLUSH</p>

<p><i>val tcflush</i> : <b>file_descr -&gt; mode:flush_queue -&gt; unit</b></p>
<p>Discard data written on the given file descriptor but not yet transmitted, or data received but not yet read, depending on the second argument: <b>TCIFLUSH</b> flushes data received but not read, <b>TCOFLUSH</b> flushes data written but not transmitted, and <b>TCIOFLUSH</b> flushes both.</p>

<p><b>Raises Invalid_argument</b> on Windows</p>

<p><i>type flow_action</i> = <b>Unix.flow_action</b> = <br/> | TCOOFF <br/> | TCOON <br/> | TCIOFF <br/> | TCION</p>

<p><i>val tcflow</i> : <b>file_descr -&gt; mode:flow_action -&gt; unit</b></p>
<p>Suspend or restart reception or transmission of data on the given file descriptor, depending on the second argument: <b>TCOOFF</b> suspends output, <b>TCOON</b> restarts output, <b>TCIOFF</b> transmits a STOP character to suspend input, and <b>TCION</b> transmits a START character to restart input.</p>

<p><b>Raises Invalid_argument</b> on Windows</p>

<p><i>val setsid</i> : <b>unit -&gt; int</b></p>
<p>Put the calling process in a new session and detach it from its controlling terminal.</p>

<p><b>Raises Invalid_argument</b> on Windows</p>
