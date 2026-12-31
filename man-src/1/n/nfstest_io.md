---

title: "nfstest_io(1)"
name: "nfstest_io"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nfstest_io/"
description: "nfstest_io – I/O tool"
---

<p>nfstest_io – I/O tool</p> <h2>SYNOPSIS</h2>
<pre><code>nfstest_io -d &lt;datadir&gt; [options]</code></pre><h2>DESCRIPTION</h2>
<p>This I/O tool is used to create and manipulate files of different types. The arguments allow running for a specified period of time as well as running multiple processes. Each process modifies a single file at a time and the file name space is different for each process so there are no collisions between two different processes modifying the same file.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt>--version</dt> 
<dd>show program's version number and exit</dd> 
<dt>-h, --help</dt> 
<dd>show this help message and exit</dd> 
<dt>-d DATADIR, --datadir=DATADIR</dt> 
<dd>Top level directory where files will be created, it will be created if it does not exist</dd> 
<dt>-s SEED, --seed=SEED</dt> 
<dd>Seed to initialized the random number generator [default: automatically generated]</dd> 
<dt>-n NPROCS, --nprocs=NPROCS</dt> 
<dd>Number of processes to use [default: 1]</dd> 
<dt>-r RUNTIME, --runtime=RUNTIME</dt> 
<dd>Run time [default: '0']</dd> 
<dt>-v VERBOSE, --verbose=VERBOSE</dt> 
<dd>Verbose level: none|info|debug|dbg1-7|all [default: 'none']</dd> 
<dt>-e, --exiterr</dt> 
<dd>Exit on first error  </dd>
</dl> <h3>Read and write:</h3>
<dl> 
<dt>--read=READ</dt> 
<dd>Read file percentage [default: 40.0]</dd> 
<dt>--write=WRITE</dt> 
<dd>Write file percentage [default: 40.0]</dd> 
<dt>--rdwr=RDWR</dt> 
<dd>Read/write file percentage [default: 20.0]</dd> 
<dt>--randio=RANDIO</dt> 
<dd>Random file access percentage [default: 50.0]</dd> 
<dt>--iodelay=IODELAY</dt> 
<dd>Seconds to delay I/O operations [default: 0.0]</dd> 
<dt>--direct</dt> 
<dd>Use direct I/O</dd> 
<dt>--rdwronly</dt> 
<dd>Use read and write only, no rename, remove, etc.  </dd>
</dl> <h3>File operations:</h3>
<dl> 
<dt>--create=CREATE</dt> 
<dd>Create file percentage [default: 5.0]</dd> 
<dt>--odgrade=ODGRADE</dt> 
<dd>Open downgrade percentage [default: 5.0]</dd> 
<dt>--osync=OSYNC</dt> 
<dd>Open file with O_SYNC [default: 10.0]</dd> 
<dt>--fsync=FSYNC</dt> 
<dd>Percentage of fsync after write [default: 2.0]</dd> 
<dt>--rename=RENAME</dt> 
<dd>Rename file percentage [default: 5.0]</dd> 
<dt>--remove=REMOVE</dt> 
<dd>Remove file percentage [default: 5.0]</dd> 
<dt>--trunc=TRUNC</dt> 
<dd>Truncate file percentage [default: 2.0]</dd> 
<dt>--ftrunc=FTRUNC</dt> 
<dd>Truncate opened file percentage [default: 2.0]</dd> 
<dt>--link=LINK</dt> 
<dd>Create hard link percentage [default: 1.0]</dd> 
<dt>--slink=SLINK</dt> 
<dd>Create symbolic link percentage [default: 0.2]</dd> 
<dt>--readdir=READDIR</dt> 
<dd>List contents of directory percentage [default: 0.5]</dd> 
<dt>--lock=LOCK</dt> 
<dd>Lock file percentage [default: 20.0]</dd> 
<dt>--unlock=UNLOCK</dt> 
<dd>Unlock file percentage [default: 80.0]</dd> 
<dt>--tlock=TLOCK</dt> 
<dd>Lock test percentage [default: 20.0]</dd> 
<dt>--lockfull=LOCKFULL</dt> 
<dd>Lock full file percentage [default: 50.0]</dd> 
<dt>--minfiles=MINFILES</dt> 
<dd>Minimum number of files to create before any file operation is executed [default: 10]  </dd>
</dl> <h3>File size options:</h3>
<dl> 
<dt>--fsizeavg=FSIZEAVG</dt> 
<dd>File size average [default: 1m]</dd> 
<dt>--fsizedev=FSIZEDEV</dt> 
<dd>File size standard deviation [default: 256k]</dd> 
<dt>--rsize=RSIZE</dt> 
<dd>Read block size [default: 64k]</dd> 
<dt>--rsizedev=RSIZEDEV</dt> 
<dd>Read block size standard deviation [default: 8k]</dd> 
<dt>--wsize=WSIZE</dt> 
<dd>Write block size [default: 64k]</dd> 
<dt>--wsizedev=WSIZEDEV</dt> 
<dd>Write block size standard deviation [default: 8k]</dd> 
<dt>--sizemult=SIZEMULT</dt> 
<dd>Size multiplier [default: 1.0]  </dd>
</dl> <h3>Logging options:</h3>
<dl> 
<dt>--createlog</dt> 
<dd>Create log file</dd> 
<dt>--createlogs</dt> 
<dd>Create a log file for each process</dd> 
<dt>--logdir=LOGDIR</dt> 
<dd>Log directory [default: '/tmp']</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-nfstest-file_io/">nfstest.file_io</a>(3),</b> <b><a href="/docs/linux/man/1-nfstest_alloc/">nfstest_alloc</a>(1),</b> <b><a href="/docs/linux/man/1-nfstest_cache/">nfstest_cache</a>(1),</b> <b><a href="/docs/linux/man/1-nfstest_delegation/">nfstest_delegation</a>(1),</b> <b><a href="/docs/linux/man/1-nfstest_dio/">nfstest_dio</a>(1),</b> <b>nfstest_fcmp(1),</b> <b><a href="/docs/linux/man/1-nfstest_file/">nfstest_file</a>(1),</b> <b><a href="/docs/linux/man/1-nfstest_interop/">nfstest_interop</a>(1),</b> <b><a href="/docs/linux/man/1-nfstest_lock/">nfstest_lock</a>(1),</b> <b><a href="/docs/linux/man/1-nfstest_pkt/">nfstest_pkt</a>(1),</b> <b><a href="/docs/linux/man/1-nfstest_pnfs/">nfstest_pnfs</a>(1),</b> <b><a href="/docs/linux/man/1-nfstest_posix/">nfstest_posix</a>(1),</b> <b>nfstest_rdma(1),</b> <b><a href="/docs/linux/man/1-nfstest_sparse/">nfstest_sparse</a>(1),</b> <b>nfstest_ssc(1),</b> <b>nfstest_xattr(1),</b> <b><a href="/docs/linux/man/1-nfstest_xid/">nfstest_xid</a>(1)</b></p>
 <h2>BUGS</h2>
<p>No known bugs.</p> <h2>AUTHOR</h2>
<p>Jorge Mora (mora@netapp.com)</p>
