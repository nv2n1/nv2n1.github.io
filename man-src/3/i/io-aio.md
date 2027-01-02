---
title: "IO::AIO(3)"
name: "io-aio"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io-aio/"
description: "IO::AIO – Asynchronous/Advanced Input/Output"
---

<p>IO::AIO – Asynchronous/Advanced Input/Output</p> <h2>SYNOPSIS</h2>
<pre><code> use IO::AIO;
 aio_open "/etc/passwd", IO::AIO::O_RDONLY, 0, sub {
    my $fh = shift
       or die "/etc/passwd: $!";
    ...
 };
 aio_unlink "/tmp/file", sub { };
 aio_read $fh, 30000, 1024, $buffer, 0, sub {
    $_[0] &gt; 0 or die "read error: $!";
 };
 # version 2+ has request and group objects
 use IO::AIO 2;
 aioreq_pri 4; # give next request a very high priority
 my $req = aio_unlink "/tmp/file", sub { };
 $req-&gt;cancel; # cancel request if still in queue
 my $grp = aio_group sub { print "all stats done\n" };
 add $grp aio_stat "..." for ...;</code></pre><h2>DESCRIPTION</h2>
<p>This module implements asynchronous I/O using whatever means your operating system supports. It is implemented as an interface to &quot;libeio&quot; (&lt;http://software.schmorp.de/pkg/libeio.html&gt;).</p>
<p>Asynchronous means that operations that can normally block your program (e.g. reading from disk) will be done asynchronously: the operation will still block, but you can do something else in the meantime. This is extremely useful for programs that need to stay interactive even when doing heavy I/O (GUI programs, high performance network servers etc.), but can also be used to easily do operations in parallel that are normally done sequentially, e.g. stat'ing many files, which is much faster on a RAID volume or over NFS when you do a number of stat operations concurrently.</p>
<p>While most of this works on all types of file descriptors (for example sockets), using these functions on file descriptors that support nonblocking operation (again, sockets, pipes etc.) is very inefficient. Use an event loop for that (such as the EV module): IO::AIO will naturally fit into such an event loop itself.</p>
<p>In this version, a number of threads are started that execute your requests and signal their completion. You don't need thread support in perl, and the threads created by this module will not be visible to perl. In the future, this module might make use of the native aio functions available on many operating systems. However, they are often not well-supported or restricted (GNU/Linux doesn't allow them on normal files currently, for example), and they would only support aio_read and aio_write, so the remaining functionality would have to be implemented using threads anyway.</p>
<p>In addition to asynchronous I/O, this module also exports some rather arcane interfaces, such as &quot;madvise&quot; or linux's &quot;splice&quot; system call, which is why the &quot;A&quot; in &quot;AIO&quot; can also mean <i>advanced</i>.</p>
<p>Although the module will work in the presence of other (Perl-) threads, it is currently not reentrant in any way, so use appropriate locking yourself, always call &quot;poll_cb&quot; from within the same thread, or never call &quot;poll_cb&quot; (or other &quot;aio_&quot; functions) recursively.</p> <h3>EXAMPLE</h3>
<p>This is a simple example that uses the EV module and loads <i>/etc/passwd</i> asynchronously:</p>

<pre>   use EV;
   use IO::AIO;
   # register the IO::AIO callback with EV
   my $aio_w = EV::io IO::AIO::poll_fileno, EV::READ, \&amp;IO::AIO::poll_cb;
   # queue the request to open /etc/passwd
   aio_open &quot;/etc/passwd&quot;, IO::AIO::O_RDONLY, 0, sub {
      my $fh = shift
         or die &quot;error while opening: $!&quot;;
      # stat'ing filehandles is generally non-blocking
      my $size = -s $fh;
      # queue a request to read the file
      my $contents;
      aio_read $fh, 0, $size, $contents, 0, sub {
         $_[0] == $size
            or die &quot;short read: $!&quot;;
         close $fh;
         # file contents now in $contents
         print $contents;
         # exit event loop and program
         EV::break;
      };
   };
   # possibly queue up other requests, or open GUI windows,
   # check for sockets etc. etc.
   # process events as long as there are some:
   EV::run;
</pre> <h2>REQUEST ANATOMY AND LIFETIME</h2>
<p>Every &quot;aio_*&quot; function creates a request. which is a C data structure not directly visible to Perl.</p>
<p>If called in non-void context, every request function returns a Perl object representing the request. In void context, nothing is returned, which saves a bit of memory.</p>
<p>The perl object is a fairly standard ref-to-hash object. The hash contents are not used by IO::AIO so you are free to store anything you like in it.</p>
<p>During their existence, aio requests travel through the following states, in order:</p>
<dl> 
<dt>ready</dt> 
<dd>Immediately after a request is created it is put into the ready state, waiting for a thread to execute it.</dd> 
<dt>execute</dt> 
<dd>A thread has accepted the request for processing and is currently executing it (e.g. blocking in read).</dd> 
<dt>pending</dt> 
<dd>The request has been executed and is waiting for result processing. <p>While request submission and execution is fully asynchronous, result processing is not and relies on the perl interpreter calling &quot;poll_cb&quot; (or another function with the same effect).</p> </dd> 
<dt>result</dt> 
<dd>The request results are processed synchronously by &quot;poll_cb&quot;. <p>The &quot;poll_cb&quot; function will process all outstanding aio requests by calling their callbacks, freeing memory associated with them and managing any groups they are contained in.</p> </dd> 
<dt>done</dt> 
<dd>Request has reached the end of its lifetime and holds no resources anymore (except possibly for the Perl object, but its connection to the actual aio request is severed and calling its methods will either do nothing or result in a runtime error).</dd>
</dl> <h2>FUNCTIONS</h2> <h3>QUICK OVERVIEW</h3>
<p>This section simply lists the prototypes most of the functions for quick reference. See the following sections for function-by-function documentation.</p>

<pre>   aio_wd $pathname, $callback-&gt;($wd)
   aio_open $pathname, $flags, $mode, $callback-&gt;($fh)
   aio_close $fh, $callback-&gt;($status)
   aio_seek  $fh,$offset,$whence, $callback-&gt;($offs)
   aio_read  $fh,$offset,$length, $data,$dataoffset, $callback-&gt;($retval)
   aio_write $fh,$offset,$length, $data,$dataoffset, $callback-&gt;($retval)
   aio_sendfile $out_fh, $in_fh, $in_offset, $length, $callback-&gt;($retval)
   aio_readahead $fh,$offset,$length, $callback-&gt;($retval)
   aio_stat  $fh_or_path, $callback-&gt;($status)
   aio_lstat $fh, $callback-&gt;($status)
   aio_statvfs $fh_or_path, $callback-&gt;($statvfs)
   aio_utime $fh_or_path, $atime, $mtime, $callback-&gt;($status)
   aio_chown $fh_or_path, $uid, $gid, $callback-&gt;($status)
   aio_chmod $fh_or_path, $mode, $callback-&gt;($status)
   aio_truncate $fh_or_path, $offset, $callback-&gt;($status)
   aio_allocate $fh, $mode, $offset, $len, $callback-&gt;($status)
   aio_fiemap $fh, $start, $length, $flags, $count, $cb-&gt;(\@extents)
   aio_unlink $pathname, $callback-&gt;($status)
   aio_mknod $pathname, $mode, $dev, $callback-&gt;($status)
   aio_link $srcpath, $dstpath, $callback-&gt;($status)
   aio_symlink $srcpath, $dstpath, $callback-&gt;($status)
   aio_readlink $pathname, $callback-&gt;($link)
   aio_realpath $pathname, $callback-&gt;($path)
   aio_rename $srcpath, $dstpath, $callback-&gt;($status)
   aio_rename2 $srcpath, $dstpath, $flags, $callback-&gt;($status)
   aio_mkdir $pathname, $mode, $callback-&gt;($status)
   aio_rmdir $pathname, $callback-&gt;($status)
   aio_readdir $pathname, $callback-&gt;($entries)
   aio_readdirx $pathname, $flags, $callback-&gt;($entries, $flags)
      IO::AIO::READDIR_DENTS IO::AIO::READDIR_DIRS_FIRST
      IO::AIO::READDIR_STAT_ORDER IO::AIO::READDIR_FOUND_UNKNOWN
   aio_scandir $pathname, $maxreq, $callback-&gt;($dirs, $nondirs)
   aio_load $pathname, $data, $callback-&gt;($status)
   aio_copy $srcpath, $dstpath, $callback-&gt;($status)
   aio_move $srcpath, $dstpath, $callback-&gt;($status)
   aio_rmtree $pathname, $callback-&gt;($status)
   aio_fcntl $fh, $cmd, $arg, $callback-&gt;($status)
   aio_ioctl $fh, $request, $buf, $callback-&gt;($status)
   aio_sync $callback-&gt;($status)
   aio_syncfs $fh, $callback-&gt;($status)
   aio_fsync $fh, $callback-&gt;($status)
   aio_fdatasync $fh, $callback-&gt;($status)
   aio_sync_file_range $fh, $offset, $nbytes, $flags, $callback-&gt;($status)
   aio_pathsync $pathname, $callback-&gt;($status)
   aio_msync $scalar, $offset = 0, $length = undef, flags = MS_SYNC, $callback-&gt;($status)
   aio_mtouch $scalar, $offset = 0, $length = undef, flags = 0, $callback-&gt;($status)
   aio_mlock $scalar, $offset = 0, $length = undef, $callback-&gt;($status)
   aio_mlockall $flags, $callback-&gt;($status)
   aio_group $callback-&gt;(...)
   aio_nop $callback-&gt;()
   $prev_pri = aioreq_pri [$pri]
   aioreq_nice $pri_adjust
   IO::AIO::poll_wait
   IO::AIO::poll_cb
   IO::AIO::poll
   IO::AIO::flush
   IO::AIO::max_poll_reqs $nreqs
   IO::AIO::max_poll_time $seconds
   IO::AIO::min_parallel $nthreads
   IO::AIO::max_parallel $nthreads
   IO::AIO::max_idle $nthreads
   IO::AIO::idle_timeout $seconds
   IO::AIO::max_outstanding $maxreqs
   IO::AIO::nreqs
   IO::AIO::nready
   IO::AIO::npending
   IO::AIO::reinit
   $nfd = IO::AIO::get_fdlimit
   IO::AIO::min_fdlimit $nfd
   IO::AIO::sendfile $ofh, $ifh, $offset, $count
   IO::AIO::fadvise $fh, $offset, $len, $advice
   IO::AIO::fexecve $fh, $argv, $envp
   IO::AIO::mmap $scalar, $length, $prot, $flags[, $fh[, $offset]]
   IO::AIO::munmap $scalar
   IO::AIO::mremap $scalar, $new_length, $flags[, $new_address]
   IO::AIO::madvise $scalar, $offset, $length, $advice
   IO::AIO::mprotect $scalar, $offset, $length, $protect
   IO::AIO::munlock $scalar, $offset = 0, $length = undef
   IO::AIO::munlockall
   # stat extensions
   $counter = IO::AIO::st_gen
   $seconds = IO::AIO::st_atime, IO::AIO::st_mtime, IO::AIO::st_ctime, IO::AIO::st_btime
   ($atime, $mtime, $ctime, $btime, ...) = IO::AIO::st_xtime
   $nanoseconds = IO::AIO::st_atimensec, IO::AIO::st_mtimensec, IO::AIO::st_ctimensec, IO::AIO::st_btimensec
   $seconds = IO::AIO::st_btimesec
   ($atime, $mtime, $ctime, $btime, ...) = IO::AIO::st_xtimensec
   # very much unportable syscalls
   IO::AIO::accept4 $r_fh, $sockaddr, $sockaddr_len, $flags
   IO::AIO::splice $r_fh, $r_off, $w_fh, $w_off, $length, $flags
   IO::AIO::tee $r_fh, $w_fh, $length, $flags
   $actual_size = IO::AIO::pipesize $r_fh[, $new_size]
   ($rfh, $wfh) = IO::AIO::pipe2 [$flags]
   $fh = IO::AIO::eventfd [$initval, [$flags]]
   $fh = IO::AIO::memfd_create $pathname[, $flags]
   $fh = IO::AIO::timerfd_create $clockid[, $flags]
   ($cur_interval, $cur_value) = IO::AIO::timerfd_settime $fh, $flags, $new_interval, $nbw_value
   ($cur_interval, $cur_value) = IO::AIO::timerfd_gettime $fh
   $fh = IO::AIO::pidfd_open $pid[, $flags]
   $status = IO::AIO::pidfd_send_signal $pidfh, $signal[, $siginfo[, $flags]]
   $fh = IO::AIO::pidfd_getfd $pidfh, $targetfd[, $flags]
   $retval = IO::AIO::mount $special, $path, $fstype, $flags = 0, $data = undef
   $retval = IO::AIO::umount $path, $flags = 0
</pre> <h3>API NOTES</h3>
<p>All the &quot;aio_*&quot; calls are more or less thin wrappers around the syscall with the same name (sans &quot;aio_&quot;). The arguments are similar or identical, and they all accept an additional (and optional) $callback argument which must be a code reference. This code reference will be called after the syscall has been executed in an asynchronous fashion. The results of the request will be passed as arguments to the callback (and, if an error occurred, in $!) - for most requests the syscall return code (e.g. most syscalls return -1 on error, unlike perl, which usually delivers &quot;false&quot;).</p>
<p>Some requests (such as &quot;aio_readdir&quot;) pass the actual results and communicate failures by passing &quot;undef&quot;.</p>
<p>All functions expecting a filehandle keep a copy of the filehandle internally until the request has finished.</p>
<p>All functions return request objects of type IO::AIO::REQ that allow further manipulation of those requests while they are in-flight.</p>
<p>The pathnames you pass to these routines <i>should</i> be absolute. The reason for this is that at the time the request is being executed, the current working directory could have changed. Alternatively, you can make sure that you never change the current working directory anywhere in the program and then use relative paths. You can also take advantage of IO::AIOs working directory abstraction, that lets you specify paths relative to some previously-opened &quot;working directory object&quot; - see the description of the &quot;IO::AIO::WD&quot; class later in this document.</p>
<p>To encode pathnames as octets, either make sure you either: a) always pass in filenames you got from outside (command line, readdir etc.) without tinkering, b) are in your native filesystem encoding, c) use the Encode module and encode your pathnames to the locale (or other) encoding in effect in the user environment, d) use Glib::filename_from_unicode on unicode filenames or e) use something else to ensure your scalar has the correct contents.</p>
<p>This works, btw. independent of the internal UTF-8 bit, which IO::AIO handles correctly whether it is set or not.</p> <h3>AIO REQUEST FUNCTIONS</h3>
<dl> 
<dt>$prev_pri = aioreq_pri [$pri]</dt> 
<dd>Returns the priority value that would be used for the next request and, if $pri is given, sets the priority for the next aio request. <p>The default priority is 0, the minimum and maximum priorities are -4 and 4, respectively. Requests with higher priority will be serviced first.</p> <p>The priority will be reset to 0 after each call to one of the &quot;aio_*&quot; functions.</p> <p>Example: open a file with low priority, then read something from it with higher priority so the read request is serviced before other low priority open requests (potentially spamming the cache):</p>  <pre>   aioreq_pri -3;
   aio_open ..., sub {
      return unless $_[0];
      aioreq_pri -2;
      aio_read $_[0], ..., sub {
         ...
      };
   };
    </pre> </dd> 
<dt>aioreq_nice $pri_adjust</dt> 
<dd>Similar to &quot;aioreq_pri&quot;, but subtracts the given value from the current priority, so the effect is cumulative.</dd> 
<dt>aio_open $pathname, $flags, $mode, $callback-&gt;($fh)</dt> 
<dd>Asynchronously open or create a file and call the callback with a newly created filehandle for the file (or &quot;undef&quot; in case of an error). <p>The $flags argument is a bitmask. See the &quot;Fcntl&quot; module for a list. They are the same as used by &quot;sysopen&quot;.</p> <p>Likewise, $mode specifies the mode of the newly created file, if it didn't exist and &quot;O_CREAT&quot; has been given, just like perl's &quot;sysopen&quot;, except that it is mandatory (i.e. use 0 if you don't create new files, and 0666 or 0777 if you do). Note that the $mode will be modified by the umask in effect then the request is being executed, so better never change the umask.</p> <p>Example:</p>  <pre>   aio_open &quot;/etc/passwd&quot;, IO::AIO::O_RDONLY, 0, sub {
      if ($_[0]) {
         print &quot;open successful, fh is $_[0]\n&quot;;
         ...
      } else {
         die &quot;open failed: $!\n&quot;;
      }
   };
    </pre> <p>In addition to all the common open modes/flags (&quot;O_RDONLY&quot;, &quot;O_WRONLY&quot;, &quot;O_RDWR&quot;, &quot;O_CREAT&quot;, &quot;O_TRUNC&quot;, &quot;O_EXCL&quot; and &quot;O_APPEND&quot;), the following POSIX and non-POSIX constants are available (missing ones on your system are, as usual, 0):</p> <p>&quot;O_ASYNC&quot;, &quot;O_DIRECT&quot;, &quot;O_NOATIME&quot;, &quot;O_CLOEXEC&quot;, &quot;O_NOCTTY&quot;, &quot;O_NOFOLLOW&quot;, &quot;O_NONBLOCK&quot;, &quot;O_EXEC&quot;, &quot;O_SEARCH&quot;, &quot;O_DIRECTORY&quot;, &quot;O_DSYNC&quot;, &quot;O_RSYNC&quot;, &quot;O_SYNC&quot;, &quot;O_PATH&quot;, &quot;O_TMPFILE&quot;, &quot;O_TTY_INIT&quot; and &quot;O_ACCMODE&quot;.</p> </dd> 
<dt>aio_close $fh, $callback-&gt;($status)</dt> 
<dd>Asynchronously close a file and call the callback with the result code. <p>Unfortunately, you can't do this to perl. Perl <i>insists</i> very strongly on closing the file descriptor associated with the filehandle itself.</p> <p>Therefore, &quot;aio_close&quot; will not close the filehandle - instead it will use dup2 to overwrite the file descriptor with the write-end of a pipe (the pipe fd will be created on demand and will be cached).</p> <p>Or in other words: the file descriptor will be closed, but it will not be free for reuse until the perl filehandle is closed.</p> </dd> 
<dt>aio_seek $fh, $offset, $whence, $callback-&gt;($offs)</dt> 
<dd>Seeks the filehandle to the new $offset, similarly to perl's &quot;sysseek&quot;. The $whence can use the traditional values (0 for &quot;IO::AIO::SEEK_SET&quot;, 1 for &quot;IO::AIO::SEEK_CUR&quot; or 2 for &quot;IO::AIO::SEEK_END&quot;). <p>The resulting absolute offset will be passed to the callback, or -1 in case of an error.</p> <p>In theory, the $whence constants could be different than the corresponding values from Fcntl, but perl guarantees they are the same, so don't panic.</p> <p>As a GNU/Linux (and maybe Solaris) extension, also the constants &quot;IO::AIO::SEEK_DATA&quot; and &quot;IO::AIO::SEEK_HOLE&quot; are available, if they could be found. No guarantees about suitability for use in &quot;aio_seek&quot; or Perl's &quot;sysseek&quot; can be made though, although I would naively assume they &quot;just work&quot;.</p> </dd> 
<dt>aio_read $fh,$offset,$length, $data,$dataoffset, $callback-&gt;($retval)</dt> 
 
<dt>aio_write $fh,$offset,$length, $data,$dataoffset, $callback-&gt;($retval)</dt> 
<dd>Reads or writes $length bytes from or to the specified $fh and $offset into the scalar given by $data and offset $dataoffset and calls the callback with the actual number of bytes transferred (or -1 on error, just like the syscall). <p>&quot;aio_read&quot; will, like &quot;sysread&quot;, shrink or grow the $data scalar to offset plus the actual number of bytes read.</p> <p>If $offset is undefined, then the current file descriptor offset will be used (and updated), otherwise the file descriptor offset will not be changed by these calls.</p> <p>If $length is undefined in &quot;aio_write&quot;, use the remaining length of $data.</p> <p>If $dataoffset is less than zero, it will be counted from the end of $data.</p> <p>The $data scalar <i>MUST NOT</i> be modified in any way while the request is outstanding. Modifying it can result in segfaults or World War III (if the necessary/optional hardware is installed).</p> <p>Example: Read 15 bytes at offset 7 into scalar $buffer, starting at offset 0 within the scalar:</p>  <pre>   aio_read $fh, 7, 15, $buffer, 0, sub {
      $_[0] &gt; 0 or die &quot;read error: $!&quot;;
      print &quot;read $_[0] bytes: &lt;$buffer&gt;\n&quot;;
   };
    </pre> </dd> 
<dt>aio_sendfile $out_fh, $in_fh, $in_offset, $length, $callback-&gt;($retval)</dt> 
<dd>Tries to copy $length bytes from $in_fh to $out_fh. It starts reading at byte offset $in_offset, and starts writing at the current file offset of $out_fh. Because of that, it is not safe to issue more than one &quot;aio_sendfile&quot; per $out_fh, as they will interfere with each other. The same $in_fh works fine though, as this function does not move or use the file offset of $in_fh. <p>Please note that &quot;aio_sendfile&quot; can read more bytes from $in_fh than are written, and there is no way to find out how many more bytes have been read from &quot;aio_sendfile&quot; alone, as &quot;aio_sendfile&quot; only provides the number of bytes written to $out_fh. Only if the result value equals $length one can assume that $length bytes have been read.</p> <p>Unlike with other &quot;aio_&quot; functions, it makes a lot of sense to use &quot;aio_sendfile&quot; on non-blocking sockets, as long as one end (typically the $in_fh) is a file - the file I/O will then be asynchronous, while the socket I/O will be non-blocking. Note, however, that you can run into a trap where &quot;aio_sendfile&quot; reads some data with readahead, then fails to write all data, and when the socket is ready the next time, the data in the cache is already lost, forcing &quot;aio_sendfile&quot; to again hit the disk. Explicit &quot;aio_read&quot; + &quot;aio_write&quot; lets you better control resource usage.</p> <p>This call tries to make use of a native &quot;sendfile&quot;-like syscall to provide zero-copy operation. For this to work, $out_fh should refer to a socket, and $in_fh should refer to an mmap'able file.</p> <p>If a native sendfile cannot be found or it fails with &quot;ENOSYS&quot;, &quot;EINVAL&quot;, &quot;ENOTSUP&quot;, &quot;EOPNOTSUPP&quot;, &quot;EAFNOSUPPORT&quot;, &quot;EPROTOTYPE&quot; or &quot;ENOTSOCK&quot;, it will be emulated, so you can call &quot;aio_sendfile&quot; on any type of filehandle regardless of the limitations of the operating system.</p> <p>As native sendfile syscalls (as practically any non-POSIX interface hacked together in a hurry to improve benchmark numbers) tend to be rather buggy on many systems, this implementation tries to work around some known bugs in Linux and FreeBSD kernels (probably others, too), but that might fail, so you really really should check the return value of &quot;aio_sendfile&quot; - fewer bytes than expected might have been transferred.</p> </dd> 
<dt>aio_readahead $fh,$offset,$length, $callback-&gt;($retval)</dt> 
<dd>&quot;aio_readahead&quot; populates the page cache with data from a file so that subsequent reads from that file will not block on disk I/O. The $offset argument specifies the starting point from which data is to be read and $length specifies the number of bytes to be read. I/O is performed in whole pages, so that offset is effectively rounded down to a page boundary and bytes are read up to the next page boundary greater than or equal to (off-set+length). &quot;aio_readahead&quot; does not read beyond the end of the file. The current file offset of the file is left unchanged. <p>If that syscall doesn't exist (likely if your kernel isn't Linux) it will be emulated by simply reading the data, which would have a similar effect.</p> </dd> 
<dt>aio_stat $fh_or_path, $callback-&gt;($status)</dt> 
 
<dt>aio_lstat $fh, $callback-&gt;($status)</dt> 
<dd>Works almost exactly like perl's &quot;stat&quot; or &quot;lstat&quot; in void context. The callback will be called after the stat and the results will be available using &quot;stat _&quot; or &quot;-s _&quot; and other tests (with the exception of &quot;-B&quot; and &quot;-T&quot;). <p>Currently, the stats are always 64-bit-stats, i.e. instead of returning an error when stat'ing a large file, the results will be silently truncated unless perl itself is compiled with large file support.</p> <p>To help interpret the mode and dev/rdev stat values, IO::AIO offers the following constants and functions (if not implemented, the constants will be 0 and the functions will either &quot;croak&quot; or fall back on traditional behaviour).</p> <p>&quot;S_IFMT&quot;, &quot;S_IFIFO&quot;, &quot;S_IFCHR&quot;, &quot;S_IFBLK&quot;, &quot;S_IFLNK&quot;, &quot;S_IFREG&quot;, &quot;S_IFDIR&quot;, &quot;S_IFWHT&quot;, &quot;S_IFSOCK&quot;, &quot;IO::AIO::major $dev_t&quot;, &quot;IO::AIO::minor $dev_t&quot;, &quot;IO::AIO::makedev $major, $minor&quot;.</p> <p>To access higher resolution stat timestamps, see &quot;SUBSECOND STAT TIME ACCESS&quot;.</p> <p>Example: Print the length of <i>/etc/passwd</i>:</p>  <pre>   aio_stat &quot;/etc/passwd&quot;, sub {
      $_[0] and die &quot;stat failed: $!&quot;;
      print &quot;size is &quot;, -s _, &quot;\n&quot;;
   };
    </pre> </dd> 
<dt>aio_statvfs $fh_or_path, $callback-&gt;($statvfs)</dt> 
<dd>Works like the POSIX &quot;statvfs&quot; or &quot;fstatvfs&quot; syscalls, depending on whether a file handle or path was passed. <p>On success, the callback is passed a hash reference with the following members: &quot;bsize&quot;, &quot;frsize&quot;, &quot;blocks&quot;, &quot;bfree&quot;, &quot;bavail&quot;, &quot;files&quot;, &quot;ffree&quot;, &quot;favail&quot;, &quot;fsid&quot;, &quot;flag&quot; and &quot;namemax&quot;. On failure, &quot;undef&quot; is passed.</p> <p>The following POSIX IO::AIO::ST_* constants are defined: &quot;ST_RDONLY&quot; and &quot;ST_NOSUID&quot;.</p> <p>The following non-POSIX IO::AIO::ST_* flag masks are defined to their correct value when available, or to 0 on systems that do not support them: &quot;ST_NODEV&quot;, &quot;ST_NOEXEC&quot;, &quot;ST_SYNCHRONOUS&quot;, &quot;ST_MANDLOCK&quot;, &quot;ST_WRITE&quot;, &quot;ST_APPEND&quot;, &quot;ST_IMMUTABLE&quot;, &quot;ST_NOATIME&quot;, &quot;ST_NODIRATIME&quot; and &quot;ST_RELATIME&quot;.</p> <p>Example: stat &quot;/wd&quot; and dump out the data if successful.</p>  <pre>   aio_statvfs &quot;/wd&quot;, sub {
      my $f = $_[0]
         or die &quot;statvfs: $!&quot;;
      use Data::Dumper;
      say Dumper $f;
   };
   # result:
   {
      bsize   =&gt; 1024,
      bfree   =&gt; 4333064312,
      blocks  =&gt; 10253828096,
      files   =&gt; 2050765568,
      flag    =&gt; 4096,
      favail  =&gt; 2042092649,
      bavail  =&gt; 4333064312,
      ffree   =&gt; 2042092649,
      namemax =&gt; 255,
      frsize  =&gt; 1024,
      fsid    =&gt; 1810
   }
    </pre> </dd> 
<dt>aio_utime $fh_or_path, $atime, $mtime, $callback-&gt;($status)</dt> 
<dd>Works like perl's &quot;utime&quot; function (including the special case of $atime and $mtime being undef). Fractional times are supported if the underlying syscalls support them. <p>When called with a pathname, uses <b><a href="/docs/linux/man/2-utimensat/">utimensat</a></b>(2) or <b><a href="/docs/linux/man/2-utimes/">utimes</a></b>(2) if available, otherwise <b><a href="/docs/linux/man/2-utime/">utime</a></b>(2). If called on a file descriptor, uses <b><a href="/docs/linux/man/2-futimens/">futimens</a></b>(2) or <b><a href="/docs/linux/man/2-futimes/">futimes</a></b>(2) if available, otherwise returns ENOSYS, so this is not portable.</p> <p>Examples:</p>  <pre>   # set atime and mtime to current time (basically touch(1)):
   aio_utime &quot;path&quot;, undef, undef;
   # set atime to current time and mtime to beginning of the epoch:
   aio_utime &quot;path&quot;, time, undef; # undef==0
    </pre> </dd> 
<dt>aio_chown $fh_or_path, $uid, $gid, $callback-&gt;($status)</dt> 
<dd>Works like perl's &quot;chown&quot; function, except that &quot;undef&quot; for either $uid or $gid is being interpreted as &quot;do not change&quot; (but -1 can also be used). <p>Examples:</p>  <pre>   # same as &quot;chown root path&quot; in the shell:
   aio_chown &quot;path&quot;, 0, -1;
   # same as above:
   aio_chown &quot;path&quot;, 0, undef;
    </pre> </dd> 
<dt>aio_truncate $fh_or_path, $offset, $callback-&gt;($status)</dt> 
<dd>Works like <b><a href="/docs/linux/man/2-truncate/">truncate</a></b>(2) or <b><a href="/docs/linux/man/2-ftruncate/">ftruncate</a></b>(2).</dd> 
<dt>aio_allocate $fh, $mode, $offset, $len, $callback-&gt;($status)</dt> 
<dd>Allocates or frees disk space according to the $mode argument. See the linux &quot;fallocate&quot; documentation for details. <p>$mode is usually 0 or &quot;IO::AIO::FALLOC_FL_KEEP_SIZE&quot; to allocate space, or &quot;IO::AIO::FALLOC_FL_PUNCH_HOLE | IO::AIO::FALLOC_FL_KEEP_SIZE&quot;, to deallocate a file range.</p> <p>IO::AIO also supports &quot;FALLOC_FL_COLLAPSE_RANGE&quot;, to remove a range (without leaving a hole), &quot;FALLOC_FL_ZERO_RANGE&quot;, to zero a range, &quot;FALLOC_FL_INSERT_RANGE&quot; to insert a range and &quot;FALLOC_FL_UNSHARE_RANGE&quot; to unshare shared blocks (see your <b><a href="/docs/linux/man/2-fallocate/">fallocate</a></b>(2) manpage).</p> <p>The file system block size used by &quot;fallocate&quot; is presumably the &quot;f_bsize&quot; returned by &quot;statvfs&quot;, but different filesystems and filetypes can dictate other limitations.</p> <p>If &quot;fallocate&quot; isn't available or cannot be emulated (currently no emulation will be attempted), passes -1 and sets $! to &quot;ENOSYS&quot;.</p> </dd> 
<dt>aio_chmod $fh_or_path, $mode, $callback-&gt;($status)</dt> 
<dd>Works like perl's &quot;chmod&quot; function.</dd> 
<dt>aio_unlink $pathname, $callback-&gt;($status)</dt> 
<dd>Asynchronously unlink (delete) a file and call the callback with the result code.</dd> 
<dt>aio_mknod $pathname, $mode, $dev, $callback-&gt;($status)</dt> 
<dd>[EXPERIMENTAL] <p>Asynchronously create a device node (or fifo). See <b><a href="/docs/linux/man/2-mknod/">mknod</a></b>(2).</p> <p>The only (POSIX-) portable way of calling this function is:</p>  <pre>   aio_mknod $pathname, IO::AIO::S_IFIFO | $mode, 0, sub { ...
    </pre> <p>See &quot;aio_stat&quot; for info about some potentially helpful extra constants and functions.</p> </dd> 
<dt>aio_link $srcpath, $dstpath, $callback-&gt;($status)</dt> 
<dd>Asynchronously create a new link to the existing object at $srcpath at the path $dstpath and call the callback with the result code.</dd> 
<dt>aio_symlink $srcpath, $dstpath, $callback-&gt;($status)</dt> 
<dd>Asynchronously create a new symbolic link to the existing object at $srcpath at the path $dstpath and call the callback with the result code.</dd> 
<dt>aio_readlink $pathname, $callback-&gt;($link)</dt> 
<dd>Asynchronously read the symlink specified by $path and pass it to the callback. If an error occurs, nothing or undef gets passed to the callback.</dd> 
<dt>aio_realpath $pathname, $callback-&gt;($path)</dt> 
<dd>Asynchronously make the path absolute and resolve any symlinks in $path. The resulting path only consists of directories (same as Cwd::realpath). <p>This request can be used to get the absolute path of the current working directory by passing it a path of <i>.</i> (a single dot).</p> </dd> 
<dt>aio_rename $srcpath, $dstpath, $callback-&gt;($status)</dt> 
<dd>Asynchronously rename the object at $srcpath to $dstpath, just as <b><a href="/docs/linux/man/2-rename/">rename</a></b>(2) and call the callback with the result code. <p>On systems that support the AIO::WD working directory abstraction natively, the case &quot;[$wd, &quot;.&quot;]&quot; as $srcpath is specialcased - instead of failing, &quot;rename&quot; is called on the absolute path of $wd.</p> </dd> 
<dt>aio_rename2 $srcpath, $dstpath, $flags, $callback-&gt;($status)</dt> 
<dd>Basically a version of &quot;aio_rename&quot; with an additional $flags argument. Calling this with &quot;$flags=0&quot; is the same as calling &quot;aio_rename&quot;. <p>Non-zero flags are currently only supported on GNU/Linux systems that support renameat2. Other systems fail with &quot;ENOSYS&quot; in this case.</p> <p>The following constants are available (missing ones are, as usual 0), see <b><a href="/docs/linux/man/2-renameat2/">renameat2</a></b>(2) for details:</p> <p>&quot;IO::AIO::RENAME_NOREPLACE&quot;, &quot;IO::AIO::RENAME_EXCHANGE&quot; and &quot;IO::AIO::RENAME_WHITEOUT&quot;.</p> </dd> 
<dt>aio_mkdir $pathname, $mode, $callback-&gt;($status)</dt> 
<dd>Asynchronously mkdir (create) a directory and call the callback with the result code. $mode will be modified by the umask at the time the request is executed, so do not change your umask.</dd> 
<dt>aio_rmdir $pathname, $callback-&gt;($status)</dt> 
<dd>Asynchronously rmdir (delete) a directory and call the callback with the result code. <p>On systems that support the AIO::WD working directory abstraction natively, the case &quot;[$wd, &quot;.&quot;]&quot; is specialcased - instead of failing, &quot;rmdir&quot; is called on the absolute path of $wd.</p> </dd> 
<dt>aio_readdir $pathname, $callback-&gt;($entries)</dt> 
<dd>Unlike the POSIX call of the same name, &quot;aio_readdir&quot; reads an entire directory (i.e. opendir + readdir + closedir). The entries will not be sorted, and will <b>NOT</b> include the &quot;.&quot; and &quot;..&quot; entries. <p>The callback is passed a single argument which is either &quot;undef&quot; or an array-ref with the filenames.</p> </dd> 
<dt>aio_readdirx $pathname, $flags, $callback-&gt;($entries, $flags)</dt> 
<dd>Quite similar to &quot;aio_readdir&quot;, but the $flags argument allows one to tune behaviour and output format. In case of an error, $entries will be &quot;undef&quot;. <p>The flags are a combination of the following constants, ORed together (the flags will also be passed to the callback, possibly modified):</p> </dd>
</dl> <dl> 
<dt>IO::AIO::READDIR_DENTS</dt> 
<dd>Normally the callback gets an arrayref consisting of names only (as with &quot;aio_readdir&quot;). If this flag is set, then the callback gets an arrayref with &quot;[$name, $type, $inode]&quot; arrayrefs, each describing a single directory entry in more detail: <p>$name is the name of the entry.</p> <p>$type is one of the &quot;IO::AIO::DT_xxx&quot; constants:</p> <p>&quot;IO::AIO::DT_UNKNOWN&quot;, &quot;IO::AIO::DT_FIFO&quot;, &quot;IO::AIO::DT_CHR&quot;, &quot;IO::AIO::DT_DIR&quot;, &quot;IO::AIO::DT_BLK&quot;, &quot;IO::AIO::DT_REG&quot;, &quot;IO::AIO::DT_LNK&quot;, &quot;IO::AIO::DT_SOCK&quot;, &quot;IO::AIO::DT_WHT&quot;.</p> <p>&quot;IO::AIO::DT_UNKNOWN&quot; means just that: readdir does not know. If you need to know, you have to run stat yourself. Also, for speed/memory reasons, the $type scalars are read-only: you must not modify them.</p> <p>$inode is the inode number (which might not be exact on systems with 64 bit inode numbers and 32 bit perls). This field has unspecified content on systems that do not deliver the inode information.</p> </dd> 
<dt>IO::AIO::READDIR_DIRS_FIRST</dt> 
<dd>When this flag is set, then the names will be returned in an order where likely directories come first, in optimal stat order. This is useful when you need to quickly find directories, or you want to find all directories while avoiding to <b>stat()</b> each entry. <p>If the system returns type information in readdir, then this is used to find directories directly. Otherwise, likely directories are names beginning with &quot;.&quot;, or otherwise names with no dots, of which names with short names are tried first.</p> </dd> 
<dt>IO::AIO::READDIR_STAT_ORDER</dt> 
<dd>When this flag is set, then the names will be returned in an order suitable for <b>stat()</b>'ing each one. That is, when you plan to <b>stat()</b> most or all files in the given directory, then the returned order will likely be faster. <p>If both this flag and &quot;IO::AIO::READDIR_DIRS_FIRST&quot; are specified, then the likely dirs come first, resulting in a less optimal stat order for stat'ing all entries, but likely a more optimal order for finding subdirectories.</p> </dd> 
<dt>IO::AIO::READDIR_FOUND_UNKNOWN</dt> 
<dd>This flag should not be set when calling &quot;aio_readdirx&quot;. Instead, it is being set by &quot;aio_readdirx&quot;, when any of the $type's found were &quot;IO::AIO::DT_UNKNOWN&quot;. The absence of this flag therefore indicates that all $type's are known, which can be used to speed up some algorithms.</dd>
</dl> 
<dl> 
<dt>aio_slurp $pathname, $offset, $length, $data, $callback-&gt;($status)</dt> 
<dd>Opens, reads and closes the given file. The data is put into $data, which is resized as required. <p>If $offset is negative, then it is counted from the end of the file.</p> <p>If $length is zero, then the remaining length of the file is used. Also, in this case, the same limitations to modifying $data apply as when IO::AIO::mmap is used, i.e. it must only be modified in-place with &quot;substr&quot;. If the size of the file is known, specifying a non-zero $length results in a performance advantage.</p> <p>This request is similar to the older &quot;aio_load&quot; request, but since it is a single request, it might be more efficient to use.</p> <p>Example: load <i>/etc/passwd</i> into $passwd.</p>  <pre>   my $passwd;
   aio_slurp &quot;/etc/passwd&quot;, 0, 0, $passwd, sub {
      $_[0] &gt;= 0
         or die &quot;/etc/passwd: $!\n&quot;;
      printf &quot;/etc/passwd is %d bytes long, and contains:\n&quot;, length $passwd;
      print $passwd;
   };
   IO::AIO::flush;
    </pre> </dd> 
<dt>aio_load $pathname, $data, $callback-&gt;($status)</dt> 
<dd>This is a composite request that tries to fully load the given file into memory. Status is the same as with aio_read. <p>Using &quot;aio_slurp&quot; might be more efficient, as it is a single request.</p> </dd> 
<dt>aio_copy $srcpath, $dstpath, $callback-&gt;($status)</dt> 
<dd>Try to copy the <i>file</i> (directories not supported as either source or destination) from $srcpath to $dstpath and call the callback with a status of 0 (ok) or -1 (error, see $!). <p>Existing destination files will be truncated.</p> <p>This is a composite request that creates the destination file with mode 0200 and copies the contents of the source file into it using &quot;aio_sendfile&quot;, followed by restoring atime, mtime, access mode and uid/gid, in that order.</p> <p>If an error occurs, the partial destination file will be unlinked, if possible, except when setting atime, mtime, access mode and uid/gid, where errors are being ignored.</p> </dd> 
<dt>aio_move $srcpath, $dstpath, $callback-&gt;($status)</dt> 
<dd>Try to move the <i>file</i> (directories not supported as either source or destination) from $srcpath to $dstpath and call the callback with a status of 0 (ok) or -1 (error, see $!). <p>This is a composite request that tries to <b><a href="/docs/linux/man/2-rename/">rename</a></b>(2) the file first; if rename fails with &quot;EXDEV&quot;, it copies the file with &quot;aio_copy&quot; and, if that is successful, unlinks the $srcpath.</p> </dd> 
<dt>aio_scandir $pathname, $maxreq, $callback-&gt;($dirs, $nondirs)</dt> 
<dd>Scans a directory (similar to &quot;aio_readdir&quot;) but additionally tries to efficiently separate the entries of directory $path into two sets of names, directories you can recurse into (directories), and ones you cannot recurse into (everything else, including symlinks to directories). <p>&quot;aio_scandir&quot; is a composite request that generates many sub requests. $maxreq specifies the maximum number of outstanding aio requests that this function generates. If it is &quot;&lt;= 0&quot;, then a suitable default will be chosen (currently 4).</p> <p>On error, the callback is called without arguments, otherwise it receives two array-refs with path-relative entry names.</p> <p>Example:</p>  <pre>   aio_scandir $dir, 0, sub {
      my ($dirs, $nondirs) = @_;
      print &quot;real directories: @$dirs\n&quot;;
      print &quot;everything else: @$nondirs\n&quot;;
   };
    </pre> <p>Implementation notes.</p> <p>The &quot;aio_readdir&quot; cannot be avoided, but stat()'ing every entry can.</p> <p>If readdir returns file type information, then this is used directly to find directories.</p> <p>Otherwise, after reading the directory, the modification time, size etc. of the directory before and after the readdir is checked, and if they match (and isn't the current time), the link count will be used to decide how many entries are directories (if &gt;= 2). Otherwise, no knowledge of the number of subdirectories will be assumed.</p> <p>Then entries will be sorted into likely directories a non-initial dot currently) and likely non-directories (see &quot;aio_readdirx&quot;). Then every entry plus an appended &quot;/.&quot; will be &quot;stat&quot;'ed, likely directories first, in order of their inode numbers. If that succeeds, it assumes that the entry is a directory or a symlink to directory (which will be checked separately). This is often faster than stat'ing the entry itself because filesystems might detect the type of the entry without reading the inode data (e.g. ext2fs filetype feature), even on systems that cannot return the filetype information on readdir.</p> <p>If the known number of directories (link count - 2) has been reached, the rest of the entries is assumed to be non-directories.</p> <p>This only works with certainty on POSIX (= UNIX) filesystems, which fortunately are the vast majority of filesystems around.</p> <p>It will also likely work on non-POSIX filesystems with reduced efficiency as those tend to return 0 or 1 as link counts, which disables the directory counting heuristic.</p> </dd> 
<dt>aio_rmtree $pathname, $callback-&gt;($status)</dt> 
<dd>Delete a directory tree starting (and including) $path, return the status of the final &quot;rmdir&quot; only. This is a composite request that uses &quot;aio_scandir&quot; to recurse into and rmdir directories, and unlink everything else.</dd> 
<dt>aio_fcntl $fh, $cmd, $arg, $callback-&gt;($status)</dt> 
 
<dt>aio_ioctl $fh, $request, $buf, $callback-&gt;($status)</dt> 
<dd>These work just like the &quot;fcntl&quot; and &quot;ioctl&quot; built-in functions, except they execute asynchronously and pass the return value to the callback. <p>Both calls can be used for a lot of things, some of which make more sense to run asynchronously in their own thread, while some others make less sense. For example, calls that block waiting for external events, such as locking, will also lock down an I/O thread while it is waiting, which can deadlock the whole I/O system. At the same time, there might be no alternative to using a thread to wait.</p> <p>So in general, you should only use these calls for things that do (filesystem) I/O, not for things that wait for other events (network, other processes), although if you are careful and know what you are doing, you still can.</p> <p>The following constants are available and can be used for normal &quot;ioctl&quot; and &quot;fcntl&quot; as well (missing ones are, as usual 0):</p> <p>&quot;F_DUPFD_CLOEXEC&quot;,</p> <p>&quot;F_OFD_GETLK&quot;, &quot;F_OFD_SETLK&quot;, &quot;F_OFD_GETLKW&quot;,</p> <p>&quot;FIFREEZE&quot;, &quot;FITHAW&quot;, &quot;FITRIM&quot;, &quot;FICLONE&quot;, &quot;FICLONERANGE&quot;, &quot;FIDEDUPERANGE&quot;.</p> <p>&quot;F_ADD_SEALS&quot;, &quot;F_GET_SEALS&quot;, &quot;F_SEAL_SEAL&quot;, &quot;F_SEAL_SHRINK&quot;, &quot;F_SEAL_GROW&quot; and &quot;F_SEAL_WRITE&quot;.</p> <p>&quot;FS_IOC_GETFLAGS&quot;, &quot;FS_IOC_SETFLAGS&quot;, &quot;FS_IOC_GETVERSION&quot;, &quot;FS_IOC_SETVERSION&quot;, &quot;FS_IOC_FIEMAP&quot;.</p> <p>&quot;FS_IOC_FSGETXATTR&quot;, &quot;FS_IOC_FSSETXATTR&quot;, &quot;FS_IOC_SET_ENCRYPTION_POLICY&quot;, &quot;FS_IOC_GET_ENCRYPTION_PWSALT&quot;, &quot;FS_IOC_GET_ENCRYPTION_POLICY&quot;, &quot;FS_KEY_DESCRIPTOR_SIZE&quot;.</p> <p>&quot;FS_SECRM_FL&quot;, &quot;FS_UNRM_FL&quot;, &quot;FS_COMPR_FL&quot;, &quot;FS_SYNC_FL&quot;, &quot;FS_IMMUTABLE_FL&quot;, &quot;FS_APPEND_FL&quot;, &quot;FS_NODUMP_FL&quot;, &quot;FS_NOATIME_FL&quot;, &quot;FS_DIRTY_FL&quot;, &quot;FS_COMPRBLK_FL&quot;, &quot;FS_NOCOMP_FL&quot;, &quot;FS_ENCRYPT_FL&quot;, &quot;FS_BTREE_FL&quot;, &quot;FS_INDEX_FL&quot;, &quot;FS_JOURNAL_DATA_FL&quot;, &quot;FS_NOTAIL_FL&quot;, &quot;FS_DIRSYNC_FL&quot;, &quot;FS_TOPDIR_FL&quot;, &quot;FS_FL_USER_MODIFIABLE&quot;.</p> <p>&quot;FS_XFLAG_REALTIME&quot;, &quot;FS_XFLAG_PREALLOC&quot;, &quot;FS_XFLAG_IMMUTABLE&quot;, &quot;FS_XFLAG_APPEND&quot;, &quot;FS_XFLAG_SYNC&quot;, &quot;FS_XFLAG_NOATIME&quot;, &quot;FS_XFLAG_NODUMP&quot;, &quot;FS_XFLAG_RTINHERIT&quot;, &quot;FS_XFLAG_PROJINHERIT&quot;, &quot;FS_XFLAG_NOSYMLINKS&quot;, &quot;FS_XFLAG_EXTSIZE&quot;, &quot;FS_XFLAG_EXTSZINHERIT&quot;, &quot;FS_XFLAG_NODEFRAG&quot;, &quot;FS_XFLAG_FILESTREAM&quot;, &quot;FS_XFLAG_DAX&quot;, &quot;FS_XFLAG_HASATTR&quot;,</p> <p>&quot;BLKROSET&quot;, &quot;BLKROGET&quot;, &quot;BLKRRPART&quot;, &quot;BLKGETSIZE&quot;, &quot;BLKFLSBUF&quot;, &quot;BLKRASET&quot;, &quot;BLKRAGET&quot;, &quot;BLKFRASET&quot;, &quot;BLKFRAGET&quot;, &quot;BLKSECTSET&quot;, &quot;BLKSECTGET&quot;, &quot;BLKSSZGET&quot;, &quot;BLKBSZGET&quot;, &quot;BLKBSZSET&quot;, &quot;BLKGETSIZE64&quot;,</p> </dd> 
<dt>aio_sync $callback-&gt;($status)</dt> 
<dd>Asynchronously call sync and call the callback when finished.</dd> 
<dt>aio_fsync $fh, $callback-&gt;($status)</dt> 
<dd>Asynchronously call fsync on the given filehandle and call the callback with the fsync result code.</dd> 
<dt>aio_fdatasync $fh, $callback-&gt;($status)</dt> 
<dd>Asynchronously call fdatasync on the given filehandle and call the callback with the fdatasync result code. <p>If this call isn't available because your OS lacks it or it couldn't be detected, it will be emulated by calling &quot;fsync&quot; instead.</p> </dd> 
<dt>aio_syncfs $fh, $callback-&gt;($status)</dt> 
<dd>Asynchronously call the syncfs syscall to sync the filesystem associated to the given filehandle and call the callback with the syncfs result code. If syncfs is not available, calls <b>sync()</b>, but returns -1 and sets errno to &quot;ENOSYS&quot; nevertheless.</dd> 
<dt>aio_sync_file_range $fh, $offset, $nbytes, $flags, $callback-&gt;($status)</dt> 
<dd>Sync the data portion of the file specified by $offset and $length to disk (but NOT the metadata), by calling the Linux-specific sync_file_range call. If sync_file_range is not available or it returns ENOSYS, then fdatasync or fsync is being substituted. <p>$flags can be a combination of &quot;IO::AIO::SYNC_FILE_RANGE_WAIT_BEFORE&quot;, &quot;IO::AIO::SYNC_FILE_RANGE_WRITE&quot; and &quot;IO::AIO::SYNC_FILE_RANGE_WAIT_AFTER&quot;: refer to the sync_file_range manpage for details.</p> </dd> 
<dt>aio_pathsync $pathname, $callback-&gt;($status)</dt> 
<dd>This request tries to open, fsync and close the given path. This is a composite request intended to sync directories after directory operations (E.g. rename). This might not work on all operating systems or have any specific effect, but usually it makes sure that directory changes get written to disc. It works for anything that can be opened for read-only, not just directories. <p>Future versions of this function might fall back to other methods when &quot;fsync&quot; on the directory fails (such as calling &quot;sync&quot;).</p> <p>Passes 0 when everything went ok, and -1 on error.</p> </dd> 
<dt>aio_msync $scalar, $offset = 0, $length = undef, flags = MS_SYNC, $callback-&gt;($status)</dt> 
<dd>This is a rather advanced IO::AIO call, which only works on <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2)ed scalars (see the &quot;IO::AIO::mmap&quot; function, although it also works on data scalars managed by the Sys::Mmap or Mmap modules, note that the scalar must only be modified in-place while an aio operation is pending on it). <p>It calls the &quot;msync&quot; function of your OS, if available, with the memory area starting at $offset in the string and ending $length bytes later. If $length is negative, counts from the end, and if $length is &quot;undef&quot;, then it goes till the end of the string. The flags can be either &quot;IO::AIO::MS_ASYNC&quot; or &quot;IO::AIO::MS_SYNC&quot;, plus an optional &quot;IO::AIO::MS_INVALIDATE&quot;.</p> </dd> 
<dt>aio_mtouch $scalar, $offset = 0, $length = undef, flags = 0, $callback-&gt;($status)</dt> 
<dd>This is a rather advanced IO::AIO call, which works best on <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2)ed scalars. <p>It touches (reads or writes) all memory pages in the specified range inside the scalar. All caveats and parameters are the same as for &quot;aio_msync&quot;, above, except for flags, which must be either 0 (which reads all pages and ensures they are instantiated) or &quot;IO::AIO::MT_MODIFY&quot;, which modifies the memory pages (by reading and writing an octet from it, which dirties the page).</p> </dd> 
<dt>aio_mlock $scalar, $offset = 0, $length = undef, $callback-&gt;($status)</dt> 
<dd>This is a rather advanced IO::AIO call, which works best on <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2)ed scalars. <p>It reads in all the pages of the underlying storage into memory (if any) and locks them, so they are not getting swapped/paged out or removed.</p> <p>If $length is undefined, then the scalar will be locked till the end.</p> <p>On systems that do not implement &quot;mlock&quot;, this function returns -1 and sets errno to &quot;ENOSYS&quot;.</p> <p>Note that the corresponding &quot;munlock&quot; is synchronous and is documented under &quot;MISCELLANEOUS FUNCTIONS&quot;.</p> <p>Example: open a file, mmap and mlock it - both will be undone when $data gets destroyed.</p>  <pre>   open my $fh, &quot;&lt;&quot;, $path or die &quot;$path: $!&quot;;
   my $data;
   IO::AIO::mmap $data, -s $fh, IO::AIO::PROT_READ, IO::AIO::MAP_SHARED, $fh;
   aio_mlock $data; # mlock in background
    </pre> </dd> 
<dt>aio_mlockall $flags, $callback-&gt;($status)</dt> 
<dd>Calls the &quot;mlockall&quot; function with the given $flags (a combination of &quot;IO::AIO::MCL_CURRENT&quot;, &quot;IO::AIO::MCL_FUTURE&quot; and &quot;IO::AIO::MCL_ONFAULT&quot;). <p>On systems that do not implement &quot;mlockall&quot;, this function returns -1 and sets errno to &quot;ENOSYS&quot;. Similarly, flag combinations not supported by the system result in a return value of -1 with errno being set to &quot;EINVAL&quot;.</p> <p>Note that the corresponding &quot;munlockall&quot; is synchronous and is documented under &quot;MISCELLANEOUS FUNCTIONS&quot;.</p> <p>Example: asynchronously lock all current and future pages into memory.</p>  <pre>   aio_mlockall IO::AIO::MCL_FUTURE;
    </pre> </dd> 
<dt>aio_fiemap $fh, $start, $length, $flags, $count, $cb-&gt;(\@extents)</dt> 
<dd>Queries the extents of the given file (by calling the Linux &quot;FIEMAP&quot; ioctl, see &lt;http://cvs.schmorp.de/IO-AIO/doc/fiemap.txt&gt; for details). If the ioctl is not available on your OS, then this request will fail with &quot;ENOSYS&quot;. <p>$start is the starting offset to query extents for, $length is the size of the range to query - if it is &quot;undef&quot;, then the whole file will be queried.</p> <p>$flags is a combination of flags (&quot;IO::AIO::FIEMAP_FLAG_SYNC&quot; or &quot;IO::AIO::FIEMAP_FLAG_XATTR&quot; - &quot;IO::AIO::FIEMAP_FLAGS_COMPAT&quot; is also exported), and is normally 0 or &quot;IO::AIO::FIEMAP_FLAG_SYNC&quot; to query the data portion.</p> <p>$count is the maximum number of extent records to return. If it is &quot;undef&quot;, then IO::AIO queries all extents of the range. As a very special case, if it is 0, then the callback receives the number of extents instead of the extents themselves (which is unreliable, see below).</p> <p>If an error occurs, the callback receives no arguments. The special &quot;errno&quot; value &quot;IO::AIO::EBADR&quot; is available to test for flag errors.</p> <p>Otherwise, the callback receives an array reference with extent structures. Each extent structure is an array reference itself, with the following members:</p>  <pre>   [$logical, $physical, $length, $flags]
    </pre> <p>Flags is any combination of the following flag values (typically either 0 or &quot;IO::AIO::FIEMAP_EXTENT_LAST&quot; (1)):</p> <p>&quot;IO::AIO::FIEMAP_EXTENT_LAST&quot;, &quot;IO::AIO::FIEMAP_EXTENT_UNKNOWN&quot;, &quot;IO::AIO::FIEMAP_EXTENT_DELALLOC&quot;, &quot;IO::AIO::FIEMAP_EXTENT_ENCODED&quot;, &quot;IO::AIO::FIEMAP_EXTENT_DATA_ENCRYPTED&quot;, &quot;IO::AIO::FIEMAP_EXTENT_NOT_ALIGNED&quot;, &quot;IO::AIO::FIEMAP_EXTENT_DATA_INLINE&quot;, &quot;IO::AIO::FIEMAP_EXTENT_DATA_TAIL&quot;, &quot;IO::AIO::FIEMAP_EXTENT_UNWRITTEN&quot;, &quot;IO::AIO::FIEMAP_EXTENT_MERGED&quot; or &quot;IO::AIO::FIEMAP_EXTENT_SHARED&quot;.</p> <p>At the time of this writing (Linux 3.2), this request is unreliable unless $count is &quot;undef&quot;, as the kernel has all sorts of bugs preventing it to return all extents of a range for files with a large number of extents. The code (only) works around all these issues if $count is &quot;undef&quot;.</p> </dd> 
<dt>aio_group $callback-&gt;(...)</dt> 
<dd>This is a very special aio request: Instead of doing something, it is a container for other aio requests, which is useful if you want to bundle many requests into a single, composite, request with a definite callback and the ability to cancel the whole request with its subrequests. <p>Returns an object of class IO::AIO::GRP. See its documentation below for more info.</p> <p>Example:</p>  <pre>   my $grp = aio_group sub {
      print &quot;all stats done\n&quot;;
   };
   add $grp
      (aio_stat ...),
      (aio_stat ...),
      ...;
    </pre> </dd> 
<dt>aio_nop $callback-&gt;()</dt> 
<dd>This is a special request - it does nothing in itself and is only used for side effects, such as when you want to add a dummy request to a group so that finishing the requests in the group depends on executing the given code. <p>While this request does nothing, it still goes through the execution phase and still requires a worker thread. Thus, the callback will not be executed immediately but only after other requests in the queue have entered their execution phase. This can be used to measure request latency.</p> </dd> 
<dt>IO::AIO::aio_busy $fractional_seconds, $callback-&gt;() *NOT EXPORTED*</dt> 
<dd>Mainly used for debugging and benchmarking, this aio request puts one of the request workers to sleep for the given time. <p>While it is theoretically handy to have simple I/O scheduling requests like sleep and file handle readable/writable, the overhead this creates is immense (it blocks a thread for a long time) so do not use this function except to put your application under artificial I/O pressure.</p> </dd>
</dl> <h3>IO::AIO::WD - multiple working directories</h3>
<p>Your process only has one current working directory, which is used by all threads. This makes it hard to use relative paths (some other component could call &quot;chdir&quot; at any time, and it is hard to control when the path will be used by IO::AIO).</p>
<p>One solution for this is to always use absolute paths. This usually works, but can be quite slow (the kernel has to walk the whole path on every access), and can also be a hassle to implement.</p>
<p>Newer POSIX systems have a number of functions (openat, fdopendir, futimensat and so on) that make it possible to specify working directories per operation.</p>
<p>For portability, and because the clowns who &quot;designed&quot;, or shall I write, perpetrated this new interface were obviously half-drunk, this abstraction cannot be perfect, though.</p>
<p>IO::AIO allows you to convert directory paths into a so-called IO::AIO::WD object. This object stores the canonicalised, absolute version of the path, and on systems that allow it, also a directory file descriptor.</p>
<p>Everywhere where a pathname is accepted by IO::AIO (e.g. in &quot;aio_stat&quot; or &quot;aio_unlink&quot;), one can specify an array reference with an IO::AIO::WD object and a pathname instead (or the IO::AIO::WD object alone, which gets interpreted as &quot;[$wd, &quot;.&quot;]&quot;). If the pathname is absolute, the IO::AIO::WD object is ignored, otherwise the pathname is resolved relative to that IO::AIO::WD object.</p>
<p>For example, to get a wd object for <i>/etc</i> and then stat <i>passwd</i> inside, you would write:</p>

<pre>   aio_wd &quot;/etc&quot;, sub {
      my $etcdir = shift;
      # although $etcdir can be undef on error, there is generally no reason
      # to check for errors here, as aio_stat will fail with ENOENT
      # when $etcdir is undef.
      aio_stat [$etcdir, &quot;passwd&quot;], sub {
         # yay
      };
   };
</pre>
<p>The fact that &quot;aio_wd&quot; is a request and not a normal function shows that creating an IO::AIO::WD object is itself a potentially blocking operation, which is why it is done asynchronously.</p>
<p>To stat the directory obtained with &quot;aio_wd&quot; above, one could write either of the following three request calls:</p>

<pre>   aio_lstat &quot;/etc&quot;    , sub { ...  # pathname as normal string
   aio_lstat [$wd, &quot;.&quot;], sub { ...  # &quot;.&quot; relative to $wd (i.e. $wd itself)
   aio_lstat $wd       , sub { ...  # shorthand for the previous
</pre>
<p>As with normal pathnames, IO::AIO keeps a copy of the working directory object and the pathname string, so you could write the following without causing any issues due to $path getting reused:</p>

<pre>   my $path = [$wd, undef];
   for my $name (qw(abc def ghi)) {
      $path-&gt;[1] = $name;
      aio_stat $path, sub {
         # ...
      };
   }
</pre>
<p>There are some caveats: when directories get renamed (or deleted), the pathname string doesn't change, so will point to the new directory (or nowhere at all), while the directory fd, if available on the system, will still point to the original directory. Most functions accepting a pathname will use the directory fd on newer systems, and the string on older systems. Some functions (such as &quot;aio_realpath&quot;) will always rely on the string form of the pathname.</p>
<p>So this functionality is mainly useful to get some protection against &quot;chdir&quot;, to easily get an absolute path out of a relative path for future reference, and to speed up doing many operations in the same directory (e.g. when stat'ing all files in a directory).</p>
<p>The following functions implement this working directory abstraction:</p>
<dl> 
<dt>aio_wd $pathname, $callback-&gt;($wd)</dt> 
<dd>Asynchronously canonicalise the given pathname and convert it to an IO::AIO::WD object representing it. If possible and supported on the system, also open a directory fd to speed up pathname resolution relative to this working directory. <p>If something goes wrong, then &quot;undef&quot; is passwd to the callback instead of a working directory object and $! is set appropriately. Since passing &quot;undef&quot; as working directory component of a pathname fails the request with &quot;ENOENT&quot;, there is often no need for error checking in the &quot;aio_wd&quot; callback, as future requests using the value will fail in the expected way.</p> </dd> 
<dt>IO::AIO::CWD</dt> 
<dd>This is a compile time constant (object) that represents the process current working directory. <p>Specifying this object as working directory object for a pathname is as if the pathname would be specified directly, without a directory object. For example, these calls are functionally identical:</p>  <pre>   aio_stat &quot;somefile&quot;, sub { ... };
   aio_stat [IO::AIO::CWD, &quot;somefile&quot;], sub { ... };
    </pre> </dd>
</dl>
<p>To recover the path associated with an IO::AIO::WD object, you can use &quot;aio_realpath&quot;:</p>

<pre>   aio_realpath $wd, sub {
      warn &quot;path is $_[0]\n&quot;;
   };
</pre>
<p>Currently, &quot;aio_statvfs&quot; always, and &quot;aio_rename&quot; and &quot;aio_rmdir&quot; sometimes, fall back to using an absolue path.</p> <h3>IO::AIO::REQ CLASS</h3>
<p>All non-aggregate &quot;aio_*&quot; functions return an object of this class when called in non-void context.</p>
<dl> 
<dt>cancel $req</dt> 
<dd>Cancels the request, if possible. Has the effect of skipping execution when entering the <b>execute</b> state and skipping calling the callback when entering the the <b>result</b> state, but will leave the request otherwise untouched (with the exception of readdir). That means that requests that currently execute will not be stopped and resources held by the request will not be freed prematurely.</dd> 
<dt>cb $req $callback-&gt;(...)</dt> 
<dd>Replace (or simply set) the callback registered to the request.</dd>
</dl> <h3>IO::AIO::GRP CLASS</h3>
<p>This class is a subclass of IO::AIO::REQ, so all its methods apply to objects of this class, too.</p>
<p>A IO::AIO::GRP object is a special request that can contain multiple other aio requests.</p>
<p>You create one by calling the &quot;aio_group&quot; constructing function with a callback that will be called when all contained requests have entered the &quot;done&quot; state:</p>

<pre>   my $grp = aio_group sub {
      print &quot;all requests are done\n&quot;;
   };
</pre>
<p>You add requests by calling the &quot;add&quot; method with one or more &quot;IO::AIO::REQ&quot; objects:</p>

<pre>   $grp-&gt;add (aio_unlink &quot;...&quot;);
   add $grp aio_stat &quot;...&quot;, sub {
      $_[0] or return $grp-&gt;result (&quot;error&quot;);
      # add another request dynamically, if first succeeded
      add $grp aio_open &quot;...&quot;, sub {
         $grp-&gt;result (&quot;ok&quot;);
      };
   };
</pre>
<p>This makes it very easy to create composite requests (see the source of &quot;aio_move&quot; for an application) that work and feel like simple requests.</p>
<ul> <li>The IO::AIO::GRP objects will be cleaned up during calls to &quot;IO::AIO::poll_cb&quot;, just like any other request.</li> <li>They can be canceled like any other request. Canceling will cancel not only the request itself, but also all requests it contains.</li> <li>They can also can also be added to other IO::AIO::GRP objects.</li> <li>You must not add requests to a group from within the group callback (or any later time).</li>
</ul>
<p>Their lifetime, simplified, looks like this: when they are empty, they will finish very quickly. If they contain only requests that are in the &quot;done&quot; state, they will also finish. Otherwise they will continue to exist.</p>
<p>That means after creating a group you have some time to add requests (precisely before the callback has been invoked, which is only done within the &quot;poll_cb&quot;). And in the callbacks of those requests, you can add further requests to the group. And only when all those requests have finished will the the group itself finish.</p>
<dl> 
<dt>add $grp ...</dt> 
 
<dt>$grp-&gt;add (...)</dt> 
<dd>Add one or more requests to the group. Any type of IO::AIO::REQ can be added, including other groups, as long as you do not create circular dependencies. <p>Returns all its arguments.</p> </dd> 
<dt>$grp-&gt;cancel_subs</dt> 
<dd>Cancel all subrequests and clears any feeder, but not the group request itself. Useful when you queued a lot of events but got a result early. <p>The group request will finish normally (you cannot add requests to the group).</p> </dd> 
<dt>$grp-&gt;result (...)</dt> 
<dd>Set the result value(s) that will be passed to the group callback when all subrequests have finished and set the groups errno to the current value of errno (just like calling &quot;errno&quot; without an error number). By default, no argument will be passed and errno is zero.</dd> 
<dt>$grp-&gt;errno ([$errno])</dt> 
<dd>Sets the group errno value to $errno, or the current value of errno when the argument is missing. <p>Every aio request has an associated errno value that is restored when the callback is invoked. This method lets you change this value from its default (0).</p> <p>Calling &quot;result&quot; will also set errno, so make sure you either set $! before the call to &quot;result&quot;, or call c&lt;errno&gt; after it.</p> </dd> 
<dt>feed $grp $callback-&gt;($grp)</dt> 
<dd>Sets a feeder/generator on this group: every group can have an attached generator that generates requests if idle. The idea behind this is that, although you could just queue as many requests as you want in a group, this might starve other requests for a potentially long time. For example, &quot;aio_scandir&quot; might generate hundreds of thousands of &quot;aio_stat&quot; requests, delaying any later requests for a long time. <p>To avoid this, and allow incremental generation of requests, you can instead a group and set a feeder on it that generates those requests. The feed callback will be called whenever there are few enough (see &quot;limit&quot;, below) requests active in the group itself and is expected to queue more requests.</p> <p>The feed callback can queue as many requests as it likes (i.e. &quot;add&quot; does not impose any limits).</p> <p>If the feed does not queue more requests when called, it will be automatically removed from the group.</p> <p>If the feed limit is 0 when this method is called, it will be set to 2 automatically.</p> <p>Example:</p>  <pre>   # stat all files in @files, but only ever use four aio requests concurrently:
   my $grp = aio_group sub { print &quot;finished\n&quot; };
   limit $grp 4;
   feed $grp sub {
      my $file = pop @files
         or return;
      add $grp aio_stat $file, sub { ... };
   };
    </pre> </dd> 
<dt>limit $grp $num</dt> 
<dd>Sets the feeder limit for the group: The feeder will be called whenever the group contains less than this many requests. <p>Setting the limit to 0 will pause the feeding process.</p> <p>The default value for the limit is 0, but note that setting a feeder automatically bumps it up to 2.</p> </dd>
</dl> <h3>SUPPORT FUNCTIONS</h3>
<p><i>EVENT PROCESSING AND EVENT LOOP INTEGRATION</i></p>
<dl> 
<dt>$fileno = IO::AIO::poll_fileno</dt> 
<dd>Return the <i>request result pipe file descriptor</i>. This filehandle must be polled for reading by some mechanism outside this module (e.g. EV, Glib, select and so on, see below or the SYNOPSIS). If the pipe becomes readable you have to call &quot;poll_cb&quot; to check the results. <p>See &quot;poll_cb&quot; for an example.</p> </dd> 
<dt>IO::AIO::poll_cb</dt> 
<dd>Process some requests that have reached the result phase (i.e. they have been executed but the results are not yet reported). You have to call this &quot;regularly&quot; to finish outstanding requests. <p>Returns 0 if all events could be processed (or there were no events to process), or -1 if it returned earlier for whatever reason. Returns immediately when no events are outstanding. The amount of events processed depends on the settings of &quot;IO::AIO::max_poll_req&quot;, &quot;IO::AIO::max_poll_time&quot; and &quot;IO::AIO::max_outstanding&quot;.</p> <p>If not all requests were processed for whatever reason, the poll file descriptor will still be ready when &quot;poll_cb&quot; returns, so normally you don't have to do anything special to have it called later.</p> <p>Apart from calling &quot;IO::AIO::poll_cb&quot; when the event filehandle becomes ready, it can be beneficial to call this function from loops which submit a lot of requests, to make sure the results get processed when they become available and not just when the loop is finished and the event loop takes over again. This function returns very fast when there are no outstanding requests.</p> <p>Example: Install an Event watcher that automatically calls IO::AIO::poll_cb with high priority (more examples can be found in the SYNOPSIS section, at the top of this document):</p>  <pre>   Event-&gt;io (fd =&gt; IO::AIO::poll_fileno,
              poll =&gt; 'r', async =&gt; 1,
              cb =&gt; \&amp;IO::AIO::poll_cb);
    </pre> </dd> 
<dt>IO::AIO::poll_wait</dt> 
<dd>Wait until either at least one request is in the result phase or no requests are outstanding anymore. <p>This is useful if you want to synchronously wait for some requests to become ready, without actually handling them.</p> <p>See &quot;nreqs&quot; for an example.</p> </dd> 
<dt>IO::AIO::poll</dt> 
<dd>Waits until some requests have been handled. <p>Returns the number of requests processed, but is otherwise strictly equivalent to:</p>  <pre>   IO::AIO::poll_wait, IO::AIO::poll_cb
    </pre> </dd> 
<dt>IO::AIO::flush</dt> 
<dd>Wait till all outstanding AIO requests have been handled. <p>Strictly equivalent to:</p>  <pre>   IO::AIO::poll_wait, IO::AIO::poll_cb
      while IO::AIO::nreqs;
    </pre> <p>This function can be useful at program aborts, to make sure outstanding I/O has been done (&quot;IO::AIO&quot; uses an &quot;END&quot; block which already calls this function on normal exits), or when you are merely using &quot;IO::AIO&quot; for its more advanced functions, rather than for async I/O, e.g.:</p>  <pre>   my ($dirs, $nondirs);
   IO::AIO::aio_scandir &quot;/tmp&quot;, 0, sub { ($dirs, $nondirs) = @_ };
   IO::AIO::flush;
   # $dirs, $nondirs are now set
    </pre> </dd> 
<dt>IO::AIO::max_poll_reqs $nreqs</dt> 
 
<dt>IO::AIO::max_poll_time $seconds</dt> 
<dd>These set the maximum number of requests (default 0, meaning infinity) that are being processed by &quot;IO::AIO::poll_cb&quot; in one call, respectively the maximum amount of time (default 0, meaning infinity) spent in &quot;IO::AIO::poll_cb&quot; to process requests (more correctly the minimum amount of time &quot;poll_cb&quot; is allowed to use). <p>Setting &quot;max_poll_time&quot; to a non-zero value creates an overhead of one syscall per request processed, which is not normally a problem unless your callbacks are really really fast or your OS is really really slow (I am not mentioning Solaris here). Using &quot;max_poll_reqs&quot; incurs no overhead.</p> <p>Setting these is useful if you want to ensure some level of interactiveness when perl is not fast enough to process all requests in time.</p> <p>For interactive programs, values such as 0.01 to 0.1 should be fine.</p> <p>Example: Install an Event watcher that automatically calls IO::AIO::poll_cb with low priority, to ensure that other parts of the program get the CPU sometimes even under high AIO load.</p>  <pre>   # try not to spend much more than 0.1s in poll_cb
   IO::AIO::max_poll_time 0.1;
   # use a low priority so other tasks have priority
   Event-&gt;io (fd =&gt; IO::AIO::poll_fileno,
              poll =&gt; 'r', nice =&gt; 1,
              cb =&gt; &amp;IO::AIO::poll_cb);
    </pre> </dd>
</dl>
<p><i>CONTROLLING THE NUMBER OF THREADS</i></p>
<dl> 
<dt>IO::AIO::min_parallel $nthreads</dt> 
<dd>Set the minimum number of AIO threads to $nthreads. The current default is 8, which means eight asynchronous operations can execute concurrently at any one time (the number of outstanding requests, however, is unlimited). <p>IO::AIO starts threads only on demand, when an AIO request is queued and no free thread exists. Please note that queueing up a hundred requests can create demand for a hundred threads, even if it turns out that everything is in the cache and could have been processed faster by a single thread.</p> <p>It is recommended to keep the number of threads relatively low, as some Linux kernel versions will scale negatively with the number of threads (higher parallelity =&gt; MUCH higher latency). With current Linux 2.6 versions, 4-32 threads should be fine.</p> <p>Under most circumstances you don't need to call this function, as the module selects a default that is suitable for low to moderate load.</p> </dd> 
<dt>IO::AIO::max_parallel $nthreads</dt> 
<dd>Sets the maximum number of AIO threads to $nthreads. If more than the specified number of threads are currently running, this function kills them. This function blocks until the limit is reached. <p>While $nthreads are zero, aio requests get queued but not executed until the number of threads has been increased again.</p> <p>This module automatically runs &quot;max_parallel 0&quot; at program end, to ensure that all threads are killed and that there are no outstanding requests.</p> <p>Under normal circumstances you don't need to call this function.</p> </dd> 
<dt>IO::AIO::max_idle $nthreads</dt> 
<dd>Limit the number of threads (default: 4) that are allowed to idle (i.e., threads that did not get a request to process within the idle timeout (default: 10 seconds). That means if a thread becomes idle while $nthreads other threads are also idle, it will free its resources and exit. <p>This is useful when you allow a large number of threads (e.g. 100 or 1000) to allow for extremely high load situations, but want to free resources under normal circumstances (1000 threads can easily consume 30MB of RAM).</p> <p>The default is probably ok in most situations, especially if thread creation is fast. If thread creation is very slow on your system you might want to use larger values.</p> </dd> 
<dt>IO::AIO::idle_timeout $seconds</dt> 
<dd>Sets the minimum idle timeout (default 10) after which worker threads are allowed to exit. SEe &quot;IO::AIO::max_idle&quot;.</dd> 
<dt>IO::AIO::max_outstanding $maxreqs</dt> 
<dd>Sets the maximum number of outstanding requests to $nreqs. If you do queue up more than this number of requests, the next call to &quot;IO::AIO::poll_cb&quot; (and other functions calling &quot;poll_cb&quot;, such as &quot;IO::AIO::flush&quot; or &quot;IO::AIO::poll&quot;) will block until the limit is no longer exceeded. <p>In other words, this setting does not enforce a queue limit, but can be used to make poll functions block if the limit is exceeded.</p> <p>This is a bad function to use in interactive programs because it blocks, and a bad way to reduce concurrency because it is inexact. If you need to issue many requests without being able to call a poll function on demand, it is better to use an &quot;aio_group&quot; together with a feed callback.</p> <p>Its main use is in scripts without an event loop - when you want to stat a lot of files, you can write something like this:</p>  <pre>   IO::AIO::max_outstanding 32;
   for my $path (...) {
      aio_stat $path , ...;
      IO::AIO::poll_cb;
   }
   IO::AIO::flush;
    </pre> <p>The call to &quot;poll_cb&quot; inside the loop will normally return instantly, allowing the loop to progress, but as soon as more than 32 requests are in-flight, it will block until some requests have been handled. This keeps the loop from pushing a large number of &quot;aio_stat&quot; requests onto the queue (which, with many paths to stat, can use up a lot of memory).</p> <p>The default value for &quot;max_outstanding&quot; is very large, so there is no practical limit on the number of outstanding requests.</p> </dd>
</dl>
<p><i>STATISTICAL INFORMATION</i></p>
<dl> 
<dt>IO::AIO::nreqs</dt> 
<dd>Returns the number of requests currently in the ready, execute or pending states (i.e. for which their callback has not been invoked yet). <p>Example: wait till there are no outstanding requests anymore:</p>  <pre>   IO::AIO::poll_wait, IO::AIO::poll_cb
      while IO::AIO::nreqs;
    </pre> </dd> 
<dt>IO::AIO::nready</dt> 
<dd>Returns the number of requests currently in the ready state (not yet executed).</dd> 
<dt>IO::AIO::npending</dt> 
<dd>Returns the number of requests currently in the pending state (executed, but not yet processed by poll_cb).</dd>
</dl>
<p><i>SUBSECOND STAT TIME ACCESS</i></p>
<p>Both &quot;aio_stat&quot;/&quot;aio_lstat&quot; and perl's &quot;stat&quot;/&quot;lstat&quot; functions can generally find access/modification and change times with subsecond time accuracy of the system supports it, but perl's built-in functions only return the integer part.</p>
<p>The following functions return the timestamps of the most recent stat with subsecond precision on most systems and work both after &quot;aio_stat&quot;/&quot;aio_lstat&quot; and perl's &quot;stat&quot;/&quot;lstat&quot; calls. Their return value is only meaningful after a successful &quot;stat&quot;/&quot;lstat&quot; call, or during/after a successful &quot;aio_stat&quot;/&quot;aio_lstat&quot; callback.</p>
<p>This is similar to the Time::HiRes &quot;stat&quot; functions, but can return full resolution without rounding and work with standard perl &quot;stat&quot;, alleviating the need to call the special &quot;Time::HiRes&quot; functions, which do not act like their perl counterparts.</p>
<p>On operating systems or file systems where subsecond time resolution is not supported or could not be detected, a fractional part of 0 is returned, so it is always safe to call these functions.</p>
<dl> 
<dt>$seconds = IO::AIO::st_atime, IO::AIO::st_mtime, IO::AIO::st_ctime, IO::AIO::st_btime</dt> 
<dd>Return the access, modication, change or birth time, respectively, including fractional part. Due to the limited precision of floating point, the accuracy on most platforms is only a bit better than milliseconds for times around now - see the <i>nsec</i> function family, below, for full accuracy. <p>File birth time is only available when the OS and perl support it (on FreeBSD and NetBSD at the time of this writing, although support is adaptive, so if your OS/perl gains support, IO::AIO can take advantage of it). On systems where it isn't available, 0 is currently returned, but this might change to &quot;undef&quot; in a future version.</p> </dd> 
<dt>($atime, $mtime, $ctime, $btime, ...) = IO::AIO::st_xtime</dt> 
<dd>Returns access, modification, change and birth time all in one go, and maybe more times in the future version.</dd> 
<dt>$nanoseconds = IO::AIO::st_atimensec, IO::AIO::st_mtimensec, IO::AIO::st_ctimensec, IO::AIO::st_btimensec</dt> 
<dd>Return the fractional access, modification, change or birth time, in nanoseconds, as an integer in the range 0 to 999999999. <p>Note that no accessors are provided for access, modification and change times - you need to get those from &quot;stat _&quot; if required (&quot;int IO::AIO::st_atime&quot; and so on will <i>not</i> generally give you the correct value).</p> </dd> 
<dt>$seconds = IO::AIO::st_btimesec</dt> 
<dd>The (integral) seconds part of the file birth time, if available.</dd> 
<dt>($atime, $mtime, $ctime, $btime, ...) = IO::AIO::st_xtimensec</dt> 
<dd>Like the functions above, but returns all four times in one go (and maybe more in future versions).</dd> 
<dt>$counter = IO::AIO::st_gen</dt> 
<dd>Returns the generation counter (in practice this is just a random number) of the file. This is only available on platforms which have this member in their &quot;struct stat&quot; (most BSDs at the time of this writing) and generally only to the root usert. If unsupported, 0 is returned, but this might change to &quot;undef&quot; in a future version.</dd>
</dl>
<p>Example: print the high resolution modification time of <i>/etc</i>, using &quot;stat&quot;, and &quot;IO::AIO::aio_stat&quot;.</p>

<pre>   if (stat &quot;/etc&quot;) {
      printf &quot;stat(/etc) mtime: %f\n&quot;, IO::AIO::st_mtime;
   }
   IO::AIO::aio_stat &quot;/etc&quot;, sub {
      $_[0]
         and return;
      printf &quot;aio_stat(/etc) mtime: %d.%09d\n&quot;, (stat _)[9], IO::AIO::st_mtimensec;
   };
   IO::AIO::flush;
</pre>
<p>Output of the awbove on my system, showing reduced and full accuracy:</p>

<pre>   stat(/etc) mtime: 1534043702.020808
   aio_stat(/etc) mtime: 1534043702.020807792
</pre>
<p><i>MISCELLANEOUS FUNCTIONS</i></p>
<p>IO::AIO implements some functions that are useful when you want to use some &quot;Advanced I/O&quot; function not available to in Perl, without going the &quot;Asynchronous I/O&quot; route. Many of these have an asynchronous &quot;aio_*&quot; counterpart.</p>
<dl> 
<dt>$retval = IO::AIO::fexecve $fh, $argv, $envp</dt> 
<dd>A more-or-less direct equivalent to the POSIX &quot;fexecve&quot; functions, which allows you to specify the program to be executed via a file descriptor (or handle). Returns -1 and sets errno to &quot;ENOSYS&quot; if not available.</dd> 
<dt>$retval = IO::AIO::mount $special, $path, $fstype, $flags = 0, $data = undef</dt> 
<dd>Calls the GNU/Linux mount syscall with the given arguments. All except $flags are strings, and if $data is &quot;undef&quot;, a &quot;NULL&quot; will be passed. <p>The following values for $flags are available:</p> <p>&quot;IO::AIO::MS_RDONLY&quot;, &quot;IO::AIO::MS_NOSUID&quot;, &quot;IO::AIO::MS_NODEV&quot;, &quot;IO::AIO::MS_NOEXEC&quot;, &quot;IO::AIO::MS_SYNCHRONOUS&quot;, &quot;IO::AIO::MS_REMOUNT&quot;, &quot;IO::AIO::MS_MANDLOCK&quot;, &quot;IO::AIO::MS_DIRSYNC&quot;, &quot;IO::AIO::MS_NOATIME&quot;, &quot;IO::AIO::MS_NODIRATIME&quot;, &quot;IO::AIO::MS_BIND&quot;, &quot;IO::AIO::MS_MOVE&quot;, &quot;IO::AIO::MS_REC&quot;, &quot;IO::AIO::MS_SILENT&quot;, &quot;IO::AIO::MS_POSIXACL&quot;, &quot;IO::AIO::MS_UNBINDABLE&quot;, &quot;IO::AIO::MS_PRIVATE&quot;, &quot;IO::AIO::MS_SLAVE&quot;, &quot;IO::AIO::MS_SHARED&quot;, &quot;IO::AIO::MS_RELATIME&quot;, &quot;IO::AIO::MS_KERNMOUNT&quot;, &quot;IO::AIO::MS_I_VERSION&quot;, &quot;IO::AIO::MS_STRICTATIME&quot;, &quot;IO::AIO::MS_LAZYTIME&quot;, &quot;IO::AIO::MS_ACTIVE&quot;, &quot;IO::AIO::MS_NOUSER&quot;, &quot;IO::AIO::MS_RMT_MASK&quot;, &quot;IO::AIO::MS_MGC_VAL&quot; and &quot;IO::AIO::MS_MGC_MSK&quot;.</p> </dd> 
<dt>$retval = IO::AIO::umount $path, $flags = 0</dt> 
<dd>Invokes the GNU/Linux &quot;umount&quot; or &quot;umount2&quot; syscalls. Always calls &quot;umount&quot; if $flags is 0, otherwqise always tries to call &quot;umount2&quot;. <p>The following $flags are available:</p> <p>&quot;IO::AIO::MNT_FORCE&quot;, &quot;IO::AIO::MNT_DETACH&quot;, &quot;IO::AIO::MNT_EXPIRE&quot; and &quot;IO::AIO::UMOUNT_NOFOLLOW&quot;.</p> </dd> 
<dt>$numfd = IO::AIO::get_fdlimit</dt> 
<dd>Tries to find the current file descriptor limit and returns it, or &quot;undef&quot; and sets $! in case of an error. The limit is one larger than the highest valid file descriptor number.</dd> 
<dt>IO::AIO::min_fdlimit [$numfd]</dt> 
<dd>Try to increase the current file descriptor limit(s) to at least $numfd by changing the soft or hard file descriptor resource limit. If $numfd is missing, it will try to set a very high limit, although this is not recommended when you know the actual minimum that you require. <p>If the limit cannot be raised enough, the function makes a best-effort attempt to increase the limit as much as possible, using various tricks, while still failing. You can query the resulting limit using &quot;IO::AIO::get_fdlimit&quot;.</p> <p>If an error occurs, returns &quot;undef&quot; and sets $!, otherwise returns true.</p> </dd> 
<dt>IO::AIO::sendfile $ofh, $ifh, $offset, $count</dt> 
<dd>Calls the &quot;eio_sendfile_sync&quot; function, which is like &quot;aio_sendfile&quot;, but is blocking (this makes most sense if you know the input data is likely cached already and the output filehandle is set to non-blocking operations). <p>Returns the number of bytes copied, or -1 on error.</p> </dd> 
<dt>IO::AIO::fadvise $fh, $offset, $len, $advice</dt> 
<dd>Simply calls the &quot;posix_fadvise&quot; function (see its manpage for details). The following advice constants are available: &quot;IO::AIO::FADV_NORMAL&quot;, &quot;IO::AIO::FADV_SEQUENTIAL&quot;, &quot;IO::AIO::FADV_RANDOM&quot;, &quot;IO::AIO::FADV_NOREUSE&quot;, &quot;IO::AIO::FADV_WILLNEED&quot;, &quot;IO::AIO::FADV_DONTNEED&quot;. <p>On systems that do not implement &quot;posix_fadvise&quot;, this function returns ENOSYS, otherwise the return value of &quot;posix_fadvise&quot;.</p> </dd> 
<dt>IO::AIO::madvise $scalar, $offset, $len, $advice</dt> 
<dd>Simply calls the &quot;posix_madvise&quot; function (see its manpage for details). The following advice constants are available: &quot;IO::AIO::MADV_NORMAL&quot;, &quot;IO::AIO::MADV_SEQUENTIAL&quot;, &quot;IO::AIO::MADV_RANDOM&quot;, &quot;IO::AIO::MADV_WILLNEED&quot;, &quot;IO::AIO::MADV_DONTNEED&quot;. <p>If $offset is negative, counts from the end. If $length is negative, the remaining length of the $scalar is used. If possible, $length will be reduced to fit into the $scalar.</p> <p>On systems that do not implement &quot;posix_madvise&quot;, this function returns ENOSYS, otherwise the return value of &quot;posix_madvise&quot;.</p> </dd> 
<dt>IO::AIO::mprotect $scalar, $offset, $len, $protect</dt> 
<dd>Simply calls the &quot;mprotect&quot; function on the preferably AIO::mmap'ed $scalar (see its manpage for details). The following protect constants are available: &quot;IO::AIO::PROT_NONE&quot;, &quot;IO::AIO::PROT_READ&quot;, &quot;IO::AIO::PROT_WRITE&quot;, &quot;IO::AIO::PROT_EXEC&quot;. <p>If $offset is negative, counts from the end. If $length is negative, the remaining length of the $scalar is used. If possible, $length will be reduced to fit into the $scalar.</p> <p>On systems that do not implement &quot;mprotect&quot;, this function returns ENOSYS, otherwise the return value of &quot;mprotect&quot;.</p> </dd> 
<dt>IO::AIO::mmap $scalar, $length, $prot, $flags, $fh[, $offset]</dt> 
<dd>Memory-maps a file (or anonymous memory range) and attaches it to the given $scalar, which will act like a string scalar. Returns true on success, and false otherwise. <p>The scalar must exist, but its contents do not matter - this means you cannot use a nonexistent array or hash element. When in doubt, &quot;undef&quot; the scalar first.</p> <p>The only operations allowed on the mmapped scalar are &quot;substr&quot;/&quot;vec&quot;, which don't change the string length, and most read-only operations such as copying it or searching it with regexes and so on.</p> <p>Anything else is unsafe and will, at best, result in memory leaks.</p> <p>The memory map associated with the $scalar is automatically removed when the $scalar is undef'd or destroyed, or when the &quot;IO::AIO::mmap&quot; or &quot;IO::AIO::munmap&quot; functions are called on it.</p> <p>This calls the &quot;mmap&quot;(2) function internally. See your system's manual page for details on the $length, $prot and $flags parameters.</p> <p>The $length must be larger than zero and smaller than the actual filesize.</p> <p>$prot is a combination of &quot;IO::AIO::PROT_NONE&quot;, &quot;IO::AIO::PROT_EXEC&quot;, &quot;IO::AIO::PROT_READ&quot; and/or &quot;IO::AIO::PROT_WRITE&quot;,</p> <p>$flags can be a combination of &quot;IO::AIO::MAP_SHARED&quot; or &quot;IO::AIO::MAP_PRIVATE&quot;, or a number of system-specific flags (when not available, the are 0): &quot;IO::AIO::MAP_ANONYMOUS&quot; (which is set to &quot;MAP_ANON&quot; if your system only provides this constant), &quot;IO::AIO::MAP_LOCKED&quot;, &quot;IO::AIO::MAP_NORESERVE&quot;, &quot;IO::AIO::MAP_POPULATE&quot;, &quot;IO::AIO::MAP_NONBLOCK&quot;, &quot;IO::AIO::MAP_FIXED&quot;, &quot;IO::AIO::MAP_GROWSDOWN&quot;, &quot;IO::AIO::MAP_32BIT&quot;, &quot;IO::AIO::MAP_HUGETLB&quot;, &quot;IO::AIO::MAP_STACK&quot;, &quot;IO::AIO::MAP_FIXED_NOREPLACE&quot;, &quot;IO::AIO::MAP_SHARED_VALIDATE&quot;, &quot;IO::AIO::MAP_SYNC&quot; or &quot;IO::AIO::MAP_UNINITIALIZED&quot;.</p> <p>If $fh is &quot;undef&quot;, then a file descriptor of -1 is passed.</p> <p>$offset is the offset from the start of the file - it generally must be a multiple of &quot;IO::AIO::PAGESIZE&quot; and defaults to 0.</p> <p>Example:</p>  <pre>   use Digest::MD5;
   use IO::AIO;
   open my $fh, &quot;&lt;verybigfile&quot;
      or die &quot;$!&quot;;
   IO::AIO::mmap my $data, -s $fh, IO::AIO::PROT_READ, IO::AIO::MAP_SHARED, $fh
      or die &quot;verybigfile: $!&quot;;
   my $fast_md5 = md5 $data;
    </pre> </dd> 
<dt>IO::AIO::munmap $scalar</dt> 
<dd>Removes a previous mmap and undefines the $scalar.</dd> 
<dt>IO::AIO::mremap $scalar, $new_length, $flags = MREMAP_MAYMOVE[, $new_address = 0]</dt> 
<dd>Calls the Linux-specific <b><a href="/docs/linux/man/2-mremap/">mremap</a></b>(2) system call. The $scalar must have been mapped by &quot;IO::AIO::mmap&quot;, and $flags must currently either be 0 or &quot;IO::AIO::MREMAP_MAYMOVE&quot;. <p>Returns true if successful, and false otherwise. If the underlying mmapped region has changed address, then the true value has the numerical value 1, otherwise it has the numerical value 0:</p>  <pre>   my $success = IO::AIO::mremap $mmapped, 8192, IO::AIO::MREMAP_MAYMOVE
      or die &quot;mremap: $!&quot;;
   if ($success*1) {
      warn &quot;scalar has chanegd address in memory\n&quot;;
   }
    </pre> <p>&quot;IO::AIO::MREMAP_FIXED&quot; and the $new_address argument are currently implemented, but not supported and might go away in a future version.</p> <p>On systems where this call is not supported or is not emulated, this call returns falls and sets $! to &quot;ENOSYS&quot;.</p> </dd> 
<dt>IO::AIO::mlockall $flags</dt> 
<dd>Calls the &quot;eio_mlockall_sync&quot; function, which is like &quot;aio_mlockall&quot;, but is blocking.</dd> 
<dt>IO::AIO::munlock $scalar, $offset = 0, $length = undef</dt> 
<dd>Calls the &quot;munlock&quot; function, undoing the effects of a previous &quot;aio_mlock&quot; call (see its description for details).</dd> 
<dt>IO::AIO::munlockall</dt> 
<dd>Calls the &quot;munlockall&quot; function. <p>On systems that do not implement &quot;munlockall&quot;, this function returns ENOSYS, otherwise the return value of &quot;munlockall&quot;.</p> </dd> 
<dt>$fh = IO::AIO::accept4 $r_fh, $sockaddr, $sockaddr_maxlen, $flags</dt> 
<dd>Uses the GNU/Linux <a href="/docs/linux/man/2-accept4/">accept4</a>(2) syscall, if available, to accept a socket and return the new file handle on success, or sets $! and returns &quot;undef&quot; on error. <p>The remote name of the new socket will be stored in $sockaddr, which will be extended to allow for at least $sockaddr_maxlen octets. If the socket name does not fit into $sockaddr_maxlen octets, this is signaled by returning a longer string in $sockaddr, which might or might not be truncated.</p> <p>To accept name-less sockets, use &quot;undef&quot; for $sockaddr and 0 for $sockaddr_maxlen.</p> <p>The main reasons to use this syscall rather than portable <a href="/docs/linux/man/2-accept/">accept</a>(2) are that you can specify &quot;SOCK_NONBLOCK&quot; and/or &quot;SOCK_CLOEXEC&quot; flags and you can accept name-less sockets by specifying 0 for $sockaddr_maxlen, which is sadly not possible with perl's interface to &quot;accept&quot;.</p> </dd> 
<dt>IO::AIO::splice $r_fh, $r_off, $w_fh, $w_off, $length, $flags</dt> 
<dd>Calls the GNU/Linux <a href="/docs/linux/man/2-splice/">splice</a>(2) syscall, if available. If $r_off or $w_off are &quot;undef&quot;, then &quot;NULL&quot; is passed for these, otherwise they should be the file offset. <p>$r_fh and $w_fh should not refer to the same file, as splice might silently corrupt the data in this case.</p> <p>The following symbol flag values are available: &quot;IO::AIO::SPLICE_F_MOVE&quot;, &quot;IO::AIO::SPLICE_F_NONBLOCK&quot;, &quot;IO::AIO::SPLICE_F_MORE&quot; and &quot;IO::AIO::SPLICE_F_GIFT&quot;.</p> <p>See the <a href="/docs/linux/man/2-splice/">splice</a>(2) manpage for details.</p> </dd> 
<dt>IO::AIO::tee $r_fh, $w_fh, $length, $flags</dt> 
<dd>Calls the GNU/Linux <a href="/docs/linux/man/2-tee/">tee</a>(2) syscall, see its manpage and the description for &quot;IO::AIO::splice&quot; above for details.</dd> 
<dt>$actual_size = IO::AIO::pipesize $r_fh[, $new_size]</dt> 
<dd>Attempts to query or change the pipe buffer size. Obviously works only on pipes, and currently works only on GNU/Linux systems, and fails with -1/&quot;ENOSYS&quot; everywhere else. If anybody knows how to influence pipe buffer size on other systems, drop me a note.</dd> 
<dt>($rfh, $wfh) = IO::AIO::pipe2 [$flags]</dt> 
<dd>This is a direct interface to the Linux <b><a href="/docs/linux/man/2-pipe2/">pipe2</a></b>(2) system call. If $flags is missing or 0, then this should be the same as a call to perl's built-in &quot;pipe&quot; function and create a new pipe, and works on systems that lack the pipe2 syscall. On win32, this case invokes &quot;_pipe (..., 4096, O_BINARY)&quot;. <p>If $flags is non-zero, it tries to invoke the pipe2 system call with the given flags (Linux 2.6.27, glibc 2.9).</p> <p>On success, the read and write file handles are returned.</p> <p>On error, nothing will be returned. If the pipe2 syscall is missing and $flags is non-zero, fails with &quot;ENOSYS&quot;.</p> <p>Please refer to <b><a href="/docs/linux/man/2-pipe2/">pipe2</a></b>(2) for more info on the $flags, but at the time of this writing, &quot;IO::AIO::O_CLOEXEC&quot;, &quot;IO::AIO::O_NONBLOCK&quot; and &quot;IO::AIO::O_DIRECT&quot; (Linux 3.4, for packet-based pipes) were supported.</p> <p>Example: create a pipe race-free w.r.t. threads and fork:</p>  <pre>   my ($rfh, $wfh) = IO::AIO::pipe2 IO::AIO::O_CLOEXEC
      or die &quot;pipe2: $!\n&quot;;
    </pre> </dd> 
<dt>$fh = IO::AIO::memfd_create $pathname[, $flags]</dt> 
<dd>This is a direct interface to the Linux <b><a href="/docs/linux/man/2-memfd_create/">memfd_create</a></b>(2) system call. The (unhelpful) default for $flags is 0, but your default should be &quot;IO::AIO::MFD_CLOEXEC&quot;. <p>On success, the new memfd filehandle is returned, otherwise returns &quot;undef&quot;. If the memfd_create syscall is missing, fails with &quot;ENOSYS&quot;.</p> <p>Please refer to <b><a href="/docs/linux/man/2-memfd_create/">memfd_create</a></b>(2) for more info on this call.</p> <p>The following $flags values are available: &quot;IO::AIO::MFD_CLOEXEC&quot;, &quot;IO::AIO::MFD_ALLOW_SEALING&quot;, &quot;IO::AIO::MFD_HUGETLB&quot;, &quot;IO::AIO::MFD_HUGETLB_2MB&quot; and &quot;IO::AIO::MFD_HUGETLB_1GB&quot;.</p> <p>Example: create a new memfd.</p>  <pre>   my $fh = IO::AIO::memfd_create &quot;somenameforprocfd&quot;, IO::AIO::MFD_CLOEXEC
      or die &quot;memfd_create: $!\n&quot;;
    </pre> </dd> 
<dt>$fh = IO::AIO::pidfd_open $pid[, $flags]</dt> 
<dd>This is an interface to the Linux <b><a href="/docs/linux/man/2-pidfd_open/">pidfd_open</a></b>(2) system call. The default for $flags is 0. <p>On success, a new pidfd filehandle is returned (that is already set to close-on-exec), otherwise returns &quot;undef&quot;. If the syscall is missing, fails with &quot;ENOSYS&quot;.</p> <p>Example: open pid 6341 as pidfd.</p>  <pre>   my $fh = IO::AIO::pidfd_open 6341
      or die &quot;pidfd_open: $!\n&quot;;
    </pre> </dd> 
<dt>$status = IO::AIO::pidfd_send_signal $pidfh, $signal[, $siginfo[, $flags]]</dt> 
<dd>This is an interface to the Linux pidfd_send_signal system call. The default for $siginfo is &quot;undef&quot; and the default for $flags is 0. <p>Returns the system call status. If the syscall is missing, fails with &quot;ENOSYS&quot;.</p> <p>When specified, $siginfo must be a reference to a hash with one or more of the following members:</p> </dd>
</dl> <dl> 
<dt>code - the &quot;si_code&quot; member</dt> 
 
<dt>pid - the &quot;si_pid&quot; member</dt> 
 
<dt>uid - the &quot;si_uid&quot; member</dt> 
 
<dt>value_int - the &quot;si_value.sival_int&quot; member</dt> 
 
<dt>value_ptr - the &quot;si_value.sival_ptr&quot; member, specified as an integer</dt> 

</dl> <p>Example: send a SIGKILL to the specified process.</p>

<pre>   my $status = IO::AIO::pidfd_send_signal $pidfh, 9, undef
      and die &quot;pidfd_send_signal: $!\n&quot;;
</pre>
<p>Example: send a SIGKILL to the specified process with extra data.</p>

<pre>   my $status = IO::AIO::pidfd_send_signal $pidfh, 9,  { code =&gt; -1, value_int =&gt; 7 }
      and die &quot;pidfd_send_signal: $!\n&quot;;
</pre> <dl> 
<dt>$fh = IO::AIO::pidfd_getfd $pidfh, $targetfd[, $flags]</dt> 
<dd>This is an interface to the Linux pidfd_getfd system call. The default for $flags is 0. <p>On success, returns a dup'ed copy of the target file descriptor (specified as an integer) returned (that is already set to close-on-exec), otherwise returns &quot;undef&quot;. If the syscall is missing, fails with &quot;ENOSYS&quot;.</p> <p>Example: get a copy of standard error of another process and print soemthing to it.</p>  <pre>   my $errfh = IO::AIO::pidfd_getfd $pidfh, 2
      or die &quot;pidfd_getfd: $!\n&quot;;
   print $errfh &quot;stderr\n&quot;;
    </pre> </dd> 
<dt>$fh = IO::AIO::eventfd [$initval, [$flags]]</dt> 
<dd>This is a direct interface to the Linux <b><a href="/docs/linux/man/2-eventfd/">eventfd</a></b>(2) system call. The (unhelpful) defaults for $initval and $flags are 0 for both. <p>On success, the new eventfd filehandle is returned, otherwise returns &quot;undef&quot;. If the eventfd syscall is missing, fails with &quot;ENOSYS&quot;.</p> <p>Please refer to <b><a href="/docs/linux/man/2-eventfd/">eventfd</a></b>(2) for more info on this call.</p> <p>The following symbol flag values are available: &quot;IO::AIO::EFD_CLOEXEC&quot;, &quot;IO::AIO::EFD_NONBLOCK&quot; and &quot;IO::AIO::EFD_SEMAPHORE&quot; (Linux 2.6.30).</p> <p>Example: create a new eventfd filehandle:</p>  <pre>   $fh = IO::AIO::eventfd 0, IO::AIO::EFD_CLOEXEC
      or die &quot;eventfd: $!\n&quot;;
    </pre> </dd> 
<dt>$fh = IO::AIO::timerfd_create $clockid[, $flags]</dt> 
<dd>This is a direct interface to the Linux <b><a href="/docs/linux/man/2-timerfd_create/">timerfd_create</a></b>(2) system call. The (unhelpful) default for $flags is 0, but your default should be &quot;IO::AIO::TFD_CLOEXEC&quot;. <p>On success, the new timerfd filehandle is returned, otherwise returns &quot;undef&quot;. If the timerfd_create syscall is missing, fails with &quot;ENOSYS&quot;.</p> <p>Please refer to <b><a href="/docs/linux/man/2-timerfd_create/">timerfd_create</a></b>(2) for more info on this call.</p> <p>The following $clockid values are available: &quot;IO::AIO::CLOCK_REALTIME&quot;, &quot;IO::AIO::CLOCK_MONOTONIC&quot; &quot;IO::AIO::CLOCK_CLOCK_BOOTTIME&quot; (Linux 3.15) &quot;IO::AIO::CLOCK_CLOCK_REALTIME_ALARM&quot; (Linux 3.11) and &quot;IO::AIO::CLOCK_CLOCK_BOOTTIME_ALARM&quot; (Linux 3.11).</p> <p>The following $flags values are available (Linux 2.6.27): &quot;IO::AIO::TFD_NONBLOCK&quot; and &quot;IO::AIO::TFD_CLOEXEC&quot;.</p> <p>Example: create a new timerfd and set it to one-second repeated alarms, then wait for two alarms:</p>  <pre>   my $fh = IO::AIO::timerfd_create IO::AIO::CLOCK_BOOTTIME, IO::AIO::TFD_CLOEXEC
      or die &quot;timerfd_create: $!\n&quot;;
   defined IO::AIO::timerfd_settime $fh, 0, 1, 1
      or die &quot;timerfd_settime: $!\n&quot;;
   for (1..2) {
      8 == sysread $fh, my $buf, 8
         or die &quot;timerfd read failure\n&quot;;
      printf &quot;number of expirations (likely 1): %d\n&quot;,
         unpack &quot;Q&quot;, $buf;
   }
    </pre> </dd> 
<dt>($cur_interval, $cur_value) = IO::AIO::timerfd_settime $fh, $flags, $new_interval, $nbw_value</dt> 
<dd>This is a direct interface to the Linux <b><a href="/docs/linux/man/2-timerfd_settime/">timerfd_settime</a></b>(2) system call. Please refer to its manpage for more info on this call. <p>The new itimerspec is specified using two (possibly fractional) second values, $new_interval and $new_value).</p> <p>On success, the current interval and value are returned (as per &quot;timerfd_gettime&quot;). On failure, the empty list is returned.</p> <p>The following $flags values are available: &quot;IO::AIO::TFD_TIMER_ABSTIME&quot; and &quot;IO::AIO::TFD_TIMER_CANCEL_ON_SET&quot;.</p> <p>See &quot;IO::AIO::timerfd_create&quot; for a full example.</p> </dd> 
<dt>($cur_interval, $cur_value) = IO::AIO::timerfd_gettime $fh</dt> 
<dd>This is a direct interface to the Linux <b><a href="/docs/linux/man/2-timerfd_gettime/">timerfd_gettime</a></b>(2) system call. Please refer to its manpage for more info on this call. <p>On success, returns the current values of interval and value for the given timerfd (as potentially fractional second values). On failure, the empty list is returned.</p> </dd>
</dl> <h2>EVENT LOOP INTEGRATION</h2>
<p>It is recommended to use AnyEvent::AIO to integrate IO::AIO automatically into many event loops:</p>

<pre> # AnyEvent integration (EV, Event, Glib, Tk, POE, urxvt, pureperl...)
 use AnyEvent::AIO;
</pre>
<p>You can also integrate IO::AIO manually into many event loops, here are some examples of how to do this:</p>

<pre> # EV integration
 my $aio_w = EV::io IO::AIO::poll_fileno, EV::READ, \&amp;IO::AIO::poll_cb;
 # Event integration
 Event-&gt;io (fd =&gt; IO::AIO::poll_fileno,
            poll =&gt; 'r',
            cb =&gt; \&amp;IO::AIO::poll_cb);
 # Glib/Gtk2 integration
 add_watch Glib::IO IO::AIO::poll_fileno,
           in =&gt; sub { IO::AIO::poll_cb; 1 };
 # Tk integration
 Tk::Event::IO-&gt;fileevent (IO::AIO::poll_fileno, &quot;&quot;,
                           readable =&gt; \&amp;IO::AIO::poll_cb);
 # Danga::Socket integration
 Danga::Socket-&gt;AddOtherFds (IO::AIO::poll_fileno =&gt;
                             \&amp;IO::AIO::poll_cb);
</pre> <h3>FORK BEHAVIOUR</h3>
<p>Usage of pthreads in a program changes the semantics of fork considerably. Specifically, only async-safe functions can be called after fork. Perl doesn't know about this, so in general, you cannot call fork with defined behaviour in perl if pthreads are involved. IO::AIO uses pthreads, so this applies, but many other extensions and (for inexplicable reasons) perl itself often is linked against pthreads, so this limitation applies to quite a lot of perls.</p>
<p>This module no longer tries to fight your OS, or POSIX. That means IO::AIO only works in the process that loaded it. Forking is fully supported, but using IO::AIO in the child is not.</p>
<p>You might get around by not <i>using</i> IO::AIO before (or after) forking. You could also try to call the IO::AIO::reinit function in the child:</p>
<dl> 
<dt>IO::AIO::reinit</dt> 
<dd>Abandons all current requests and I/O threads and simply reinitialises all data structures. This is not an operation supported by any standards, but happens to work on GNU/Linux and some newer BSD systems. <p>The only reasonable use for this function is to call it after forking, if &quot;IO::AIO&quot; was used in the parent. Calling it while IO::AIO is active in the process will result in undefined behaviour. Calling it at any time will also result in any undefined (by POSIX) behaviour.</p> </dd>
</dl> <h3>LINUX-SPECIFIC CALLS</h3>
<p>When a call is documented as &quot;linux-specific&quot; then this means it originated on GNU/Linux. &quot;IO::AIO&quot; will usually try to autodetect the availability and compatibility of such calls regardless of the platform it is compiled on, so platforms such as FreeBSD which often implement these calls will work. When in doubt, call them and see if they fail with &quot;ENOSYS&quot;.</p> <h3>MEMORY USAGE</h3>
<p>Per-request usage:</p>
<p>Each aio request uses - depending on your architecture - around 100-200 bytes of memory. In addition, stat requests need a stat buffer (possibly a few hundred bytes), readdir requires a result buffer and so on. Perl scalars and other data passed into aio requests will also be locked and will consume memory till the request has entered the done state.</p>
<p>This is not awfully much, so queuing lots of requests is not usually a problem.</p>
<p>Per-thread usage:</p>
<p>In the execution phase, some aio requests require more memory for temporary buffers, and each thread requires a stack and other data structures (usually around 16k-128k, depending on the OS).</p> <h2>KNOWN BUGS</h2>
<p>Known bugs will be fixed in the next release :)</p> <h2>KNOWN ISSUES</h2>
<p>Calls that try to &quot;import&quot; foreign memory areas (such as &quot;IO::AIO::mmap&quot; or &quot;IO::AIO::aio_slurp&quot;) do not work with generic lvalues, such as non-created hash slots or other scalars I didn't think of. It's best to avoid such and either use scalar variables or making sure that the scalar exists (e.g. by storing &quot;undef&quot;) and isn't &quot;funny&quot; (e.g. tied).</p>
<p>I am not sure anything can be done about this, so this is considered a known issue, rather than a bug.</p> <h2>SEE ALSO</h2>
<p>AnyEvent::AIO for easy integration into event loops, Coro::AIO for a more natural syntax and IO::FDPass for file descriptor passing.</p> <h2>AUTHOR</h2>
<pre> Marc Lehmann &lt;schmorp@schmorp.de&gt;
 http://home.schmorp.de/
</pre>
