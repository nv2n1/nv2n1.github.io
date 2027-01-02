---
title: "Coro::AIO(3)"
name: "coro-aio"
section: "3"
letter: "c"
url: "/docs/linux/man/3-coro-aio/"
description: "Coro::AIO – truly asynchronous file and directory I/O"
---

<p>Coro::AIO – truly asynchronous file and directory I/O</p> <h2>SYNOPSIS</h2>
<pre><code>   use Coro::AIO;
   # can now use any of the aio requests your IO::AIO module supports.
   # read 1MB of /etc/passwd, without blocking other coroutines
   my $fh = aio_open "/etc/passwd", O_RDONLY, 0
      or die "/etc/passwd: $!";
   aio_read $fh, 0, 1_000_000, my $buf, 0
      or die "aio_read: $!";
   aio_close $fh;</code></pre><h2>DESCRIPTION</h2>
<p>This module is an AnyEvent user, you need to make sure that you use and run a supported event loop.</p>
<p>This module implements a thin wrapper around IO::AIO. All of the functions that expect a callback are being wrapped by this module.</p>
<p>The API is exactly the same as that of the corresponding IO::AIO routines, except that you have to specify <i>all</i> arguments, even the ones optional in IO::AIO, <i>except</i> the callback argument. Instead of calling a callback, the routines return the values normally passed to the callback. Everything else, including $! and perls stat cache, are set as expected after these functions return.</p>
<p>You can mix calls to &quot;IO::AIO&quot; functions with calls to this module. You <i>must not</i>, however, call these routines from within IO::AIO callbacks, as this causes a deadlock. Start a coro inside the callback instead.</p>
<p>This module also loads AnyEvent::AIO to integrate into the event loop in use, so please refer to its (and AnyEvent's) documentation on how it selects an appropriate event module.</p>
<p>All other functions exported by default by IO::AIO (e.g. &quot;aioreq_pri&quot;) will be exported by default by Coro::AIO, too.</p>
<p>Functions that can be optionally imported from IO::AIO can be imported from Coro::AIO or can be called directly, e.g. &quot;Coro::AIO::nreqs&quot;.</p>
<p>You cannot specify priorities with &quot;aioreq_pri&quot; if your coroutine has a non-zero priority, as this module overwrites the request priority with the current coroutine priority in that case.</p>
<p>For your convenience, here are the changed function signatures for most of the requests, for documentation of these functions please have a look at IO::AIO. Note that requests added by newer versions of IO::AIO will be automatically wrapped as well.</p>
<dl> 
<dt>@results = aio_wait $req</dt> 
<dd>This is not originally an IO::AIO request: what it does is to wait for $req to finish and return the results. This is most useful with &quot;aio_group&quot; requests. <p>Is currently implemented by replacing the $req callback (and is very much like a wrapper around &quot;$req-&gt;cb ()&quot;).</p> </dd> 
<dt>$fh = aio_open $pathname, $flags, $mode</dt> 
 
<dt>$status = aio_close $fh</dt> 
 
<dt>$retval = aio_read $fh,$offset,$length, $data,$dataoffset</dt> 
 
<dt>$retval = aio_write $fh,$offset,$length, $data,$dataoffset</dt> 
 
<dt>$retval = aio_sendfile $out_fh, $in_fh, $in_offset, $length</dt> 
 
<dt>$retval = aio_readahead $fh,$offset,$length</dt> 
 
<dt>$status = aio_stat $fh_or_path</dt> 
 
<dt>$status = aio_lstat $fh</dt> 
 
<dt>$status = aio_unlink $pathname</dt> 
 
<dt>$status = aio_rmdir $pathname</dt> 
 
<dt>$entries = aio_readdir $pathname</dt> 
 
<dt>($dirs, $nondirs) = aio_scandir $path, $maxreq</dt> 
 
<dt>$status = aio_fsync $fh</dt> 
 
<dt>$status = aio_fdatasync $fh</dt> 
 
<dt>... = aio_xxx ...</dt> 
<dd>Any additional aio requests follow the same scheme: same parameters except you must not specify a callback but instead get the callback arguments as return values.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Coro::Socket and Coro::Handle for non-blocking socket operation.</p> <h2>AUTHOR/SUPPORT/CONTACT</h2>
<pre>   Marc A. Lehmann &lt;schmorp@schmorp.de&gt;
   http://software.schmorp.de/pkg/Coro.html
</pre>
