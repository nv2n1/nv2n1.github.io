---

title: "nfstest_lock(1)"
name: "nfstest_lock"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nfstest_lock/"
description: "nfstest_lock – Locking tests"
---

<p>nfstest_lock – Locking tests</p> <h2>SYNOPSIS</h2>
<pre><code>nfstest_lock --server &lt;server&gt; [--client &lt;client&gt;] [options]</code></pre><h2>DESCRIPTION</h2>
<p>Basic locking tests verify that a lock is granted using various arguments to fcntl. These include blocking and non-blocking locks, read or write locks, where the file is opened either for reading, writing or both. It also checks different ranges including limit conditions.</p>
<p>Non-overlapping tests verity that locks are granted on both the client under test and a second process or a remote client when locking the same file.</p>
<p>Overlapping tests verity that a lock is granted on the client under test and a second process or a remote client trying to lock the same file will be denied if a non-blocking lock is issue or will be blocked if a blocking lock is issue on the second process or remote client.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt>--version</dt> 
<dd>show program's version number and exit</dd> 
<dt>-h, --help</dt> 
<dd>show this help message and exit</dd> 
<dt>-f FILE, --file=FILE</dt> 
<dd>File where options are specified besides the system wide file /etc/nfstest, user wide file $HOME/.nfstest or in the current directory .nfstest file  </dd>
</dl> <h3>NFS specific options:</h3>
<dl> 
<dt>-s SERVER, --server=SERVER</dt> 
<dd>Server name or IP address</dd> 
<dt>-e EXPORT, --export=EXPORT</dt> 
<dd>Exported file system to mount [default: '/']</dd> 
<dt>--nfsversion=NFSVERSION</dt> 
<dd>NFS version, e.g., 3, 4, 4.1, etc. [default: 4.1]</dd> 
<dt>-m MTPOINT, --mtpoint=MTPOINT</dt> 
<dd>Mount point [default: '/mnt/t']</dd> 
<dt>-p PORT, --port=PORT</dt> 
<dd>NFS server port [default: 2049]</dd> 
<dt>--proto=PROTO</dt> 
<dd>NFS protocol name [default: 'tcp']</dd> 
<dt>--sec=SEC</dt> 
<dd>Security flavor [default: 'sys']</dd> 
<dt>--nconnect=NCONNECT</dt> 
<dd>Multiple TCP connections option [default: '1']</dd> 
<dt>-o MTOPTS, --mtopts=MTOPTS</dt> 
<dd>Mount options [default: 'hard,rsize=4096,wsize=4096']</dd> 
<dt>--datadir=DATADIR</dt> 
<dd>Data directory where files are created, directory is created on the mount point [default: '']  </dd>
</dl> <h3>Logging options:</h3>
<dl> 
<dt>-v VERBOSE, --verbose=VERBOSE</dt> 
<dd>Verbose level for debug messages [default: 'opts|info|dbg1|dbg2|dbg3']</dd> 
<dt>--tverbose=TVERBOSE</dt> 
<dd>Verbose level for test messages [default: '2']</dd> 
<dt>--createlog</dt> 
<dd>Create log file</dd> 
<dt>--rexeclog</dt> 
<dd>Create rexec log files</dd> 
<dt>--warnings</dt> 
<dd>Display warnings</dd> 
<dt>--tag=TAG</dt> 
<dd>Informational tag, it is displayed as an INFO message [default: '']</dd> 
<dt>--notty</dt> 
<dd>Do not use terminal colors on output</dd> 
<dt>--isatty</dt> 
<dd>Use terminal colors on output -- useful when running with nohup  </dd>
</dl> <h3>Packet trace options:</h3>
<dl> 
<dt>--createtraces</dt> 
<dd>Create a packet trace for each test</dd> 
<dt>--tbsize=TBSIZE</dt> 
<dd>Capture buffer size for tcpdump [default: 192k]</dd> 
<dt>--trcdelay=TRCDELAY</dt> 
<dd>Seconds to delay before stopping packet trace [default: 2.0]</dd> 
<dt>--keeptraces</dt> 
<dd>Do not remove any trace files [default: remove trace files if no errors]</dd> 
<dt>--rmtraces</dt> 
<dd>Remove trace files [default: remove trace files if no errors]</dd> 
<dt>-i INTERFACE, --interface=INTERFACE</dt> 
<dd>Device interface [default: automatically selected]</dd> 
<dt>--subtraces</dt> 
<dd>Create a packet trace for each sub-test. Use it with caution since it will create a lot of packet traces. Use --createtraces instead unless trying to get a packet trace for a specific sub-test. Best if it is used in combination with the --runtest option.  </dd>
</dl> <h3>File options:</h3>
<dl> 
<dt>--nfiles=NFILES</dt> 
<dd>Number of files to create [default: 2]</dd> 
<dt>--filesize=FILESIZE</dt> 
<dd>File size to use for test files [default: 64k]</dd> 
<dt>--rsize=RSIZE</dt> 
<dd>Read size to use when reading files [default: 4k]</dd> 
<dt>--wsize=WSIZE</dt> 
<dd>Write size to use when writing files [default: 4k]</dd> 
<dt>--iodelay=IODELAY</dt> 
<dd>Seconds to delay I/O operations [default: 0.1]</dd> 
<dt>--offset-delta=OFFSET_DELTA</dt> 
<dd>Read/Write offset delta [default: 4k]  </dd>
</dl> <h3>Path options:</h3>
<dl> 
<dt>--sudo=SUDO</dt> 
<dd>Full path of binary for sudo [default: '/usr/bin/sudo']</dd> 
<dt>--kill=KILL</dt> 
<dd>Full path of binary for kill [default: '/usr/bin/kill']</dd> 
<dt>--nfsstat=NFSSTAT</dt> 
<dd>Full path of binary for nfsstat [default: '/usr/sbin/nfsstat']</dd> 
<dt>--tcpdump=TCPDUMP</dt> 
<dd>Full path of binary for tcpdump [default: '/usr/sbin/tcpdump']</dd> 
<dt>--iptables=IPTABLES</dt> 
<dd>Full path of binary for iptables [default: '/usr/sbin/iptables']</dd> 
<dt>--messages=MESSAGES</dt> 
<dd>Full path of log messages file [default: '/var/log/messages']</dd> 
<dt>--trcevents=TRCEVENTS</dt> 
<dd>Full path of tracing events directory [default: '/sys/kernel/debug/tracing/events']</dd> 
<dt>--trcpipe=TRCPIPE</dt> 
<dd>Full path of trace pipe file [default: '/sys/kernel/debug/tracing/trace_pipe']</dd> 
<dt>--tmpdir=TMPDIR</dt> 
<dd>Temporary directory [default: '/tmp']  </dd>
</dl> <h3>Debug options:</h3>
<dl> 
<dt>--nocleanup</dt> 
<dd>Do not cleanup created files</dd> 
<dt>--notimestamps</dt> 
<dd>Do not display timestamps in debug messages</dd> 
<dt>--bugmsgs=BUGMSGS</dt> 
<dd>File containing test messages to mark as bugs if they failed</dd> 
<dt>--nomount</dt> 
<dd>Do not mount server and run the tests on local disk space</dd> 
<dt>--basename=BASENAME</dt> 
<dd>Base name for all files and logs [default: automatically generated]</dd> 
<dt>--nfsdebug=NFSDEBUG</dt> 
<dd>Set NFS kernel debug flags and save log messages [default: '']</dd> 
<dt>--rpcdebug=RPCDEBUG</dt> 
<dd>Set RPC kernel debug flags and save log messages [default: '']</dd> 
<dt>--tracepoints=TRACEPOINTS</dt> 
<dd>List of trace points modules to enable [default: '']</dd> 
<dt>--nfsstats</dt> 
<dd>Get NFS stats [default: 'False']</dd> 
<dt>--pktdisp</dt> 
<dd>Display main packets related to the given test</dd> 
<dt>--nfserrors</dt> 
<dd>Fail every NFS error found in the packet trace</dd> 
<dt>--client-ipaddr=CLIENT_IPADDR</dt> 
<dd>IP address of localhost  </dd>
</dl> <h3>Reporting options:</h3>
<dl> 
<dt>--xunit-report</dt> 
<dd>Generate xUnit compatible test report</dd> 
<dt>--xunit-report-file=XUNIT_REPORT_FILE</dt> 
<dd>Path to xout report file  </dd>
</dl> <h3>Test options:</h3>
<dl> 
<dt>--runtest=RUNTEST</dt> 
<dd>Comma separated list of tests to run, if list starts with a '^' then all tests are run except the ones listed [default: 'all']</dd> 
<dt>--client=CLIENT</dt> 
<dd>Remote NFS client and options used for conflicting lock tests. Clients are separated by a ',' and each client definition is a list of arguments separated by a ':' given in the following order if positional arguments is used (see examples): clientname:server:export:nfsversion:port:proto:sec:mtpoint</dd> 
<dt>--nfsopts=NFSOPTS</dt> 
<dd>Local process NFS options used for conflicting lock tests. Processes are separated by a ',' and each process definition is a list of arguments separated by a ':' given in the following order if positional arguments is used (see examples): :server:export:nfsversion:port:proto:sec:mtpoint</dd> 
<dt>--offset=OFFSET</dt> 
<dd>Offset of first lock granted [default: 4k]</dd> 
<dt>--length=LENGTH</dt> 
<dd>Length of first lock granted [default: 4k]</dd> 
<dt>--unlock-delay=UNLOCK_DELAY</dt> 
<dd>Time in seconds to unlock first lock [default: 2.0]</dd> 
<dt>--lockw-timeout=LOCKW_TIMEOUT</dt> 
<dd>Time in seconds to wait for blocked lock after conflicting lock has been released [default: 30]</dd> 
<dt>--opentype=OPENTYPE</dt> 
<dd>List of open types to test [default: read,write,rdwr]</dd> 
<dt>--locktype=LOCKTYPE</dt> 
<dd>List of lock types to test [default: read,write]</dd> 
<dt>--opentype2=OPENTYPE2</dt> 
<dd>List of open types to test on remote client [default: read,write,rdwr]</dd> 
<dt>--locktype2=LOCKTYPE2</dt> 
<dd>List of lock types to test on remote client [default: read,write]</dd> 
<dt>--setlock=SETLOCK</dt> 
<dd>List of set lock types to test [default: immediate,block]</dd>
</dl> <h2>TESTS</h2> <h3>btest01</h3>
<pre>Basic locking tests
These tests verify that a lock is granted using various arguments
to fcntl. These include blocking and non-blocking locks, read or
write locks, where the file is opened either for reading, writing
or both. It also checks different ranges including limit conditions.</pre> <h3>noverlap</h3>
<pre>Run all non-overlapping locking tests: nptest01, nptest02, nptest03,
nptest04, nctest01, nctest02, nctest03, nctest04</pre> <h3>nptest</h3>
<pre>Run all non-overlapping locking tests using a second process: nptest01,
nptest02, nptest03, nptest04</pre> <h3>nptest01</h3>
<pre>Locking non-overlapping range from a second process where end2 &lt; start1
process1:                     |------------------|
process2: |--------|</pre> <h3>nptest02</h3>
<pre>Locking non-overlapping range from a second process where end2 == start1 - 1
process1:                     |------------------|
process2: |------------------|</pre> <h3>nptest03</h3>
<pre>Locking non-overlapping range from a second process where start2 &gt; end1
process1: |------------------|
process2:                               |--------|</pre> <h3>nptest04</h3>
<pre>Locking non-overlapping range from a second process where start2 == end1 + 1
process1: |------------------|
process2:                     |------------------|</pre> <h3>nctest</h3>
<pre>Run all non-overlapping locking tests using a second client: nctest01,
nctest02, nctest03, nctest04</pre> <h3>nctest01</h3>
<pre>Locking non-overlapping range from a second client where end2 &lt; start1
client1:                      |------------------|
client2:  |--------|</pre> <h3>nctest02</h3>
<pre>Locking non-overlapping range from a second client where end2 == start1 - 1
client1:                      |------------------|
client2:  |------------------|</pre> <h3>nctest03</h3>
<pre>Locking non-overlapping range from a second client where start2 &gt; end1
client1:  |------------------|
client2:                                |--------|</pre> <h3>nctest04</h3>
<pre>Locking non-overlapping range from a second client where start2 == end1 + 1
client1:  |------------------|
client2:                      |------------------|</pre> <h3>overlap</h3>
<pre>Run all overlapping locking tests: optest01, optest02, optest03,
optest04, optest05, optest06, optest07, optest08, optest09, octest01,
octest02, octest03, octest04, octest05, octest06, octest07, octest08,
octest09</pre> <h3>optest</h3>
<pre>Run all overlapping locking tests using a second process: optest01,
optest02, optest03, optest04, optest05, optest06, optest07, optest08,
optest09</pre> <h3>optest01</h3>
<pre>Locking same range from a second process
process1:                     |------------------|
process2:                     |------------------|</pre> <h3>optest02</h3>
<pre>Locking overlapping range from a second process where start2 &lt; start1
process1:                     |------------------|
process2:           |------------------|</pre> <h3>optest03</h3>
<pre>Locking overlapping range from a second process where end2 &gt; end1
process1:                     |------------------|
process2:                               |------------------|</pre> <h3>optest04</h3>
<pre>Locking overlapping range from a second process where range2 is entirely within range1
process1:                     |------------------|
process2:                          |--------|</pre> <h3>optest05</h3>
<pre>Locking overlapping range from a second process where range1 is entirely within range2
process1:                     |------------------|
process2:                |----------------------------|</pre> <h3>optest06</h3>
<pre>Locking full file range from a second process</pre> <h3>optest07</h3>
<pre>Locking overlapping range from a second process where end2 == start1
process1:                     |------------------|
process2:  |------------------|</pre> <h3>optest08</h3>
<pre>Locking overlapping range from a second process where start2 == end1
process1:  |------------------|
process2:                     |------------------|</pre> <h3>optest09</h3>
<pre>Locking overlapping range from multiple processes where range2 and
range3 are entirely within range1
  process1:                     |-----------------------------|
  process2:                          |--------|
  process3:                                    |--------|</pre> <h3>octest</h3>
<pre>Run all overlapping locking tests using a second client: octest01,
octest02, octest03, octest04, octest05, octest06, octest07, octest08,
octest09</pre> <h3>octest01</h3>
<pre>Locking same range from a second client
client1:                      |------------------|
client2:                      |------------------|</pre> <h3>octest02</h3>
<pre>Locking overlapping range from a second client where start2 &lt; start1
client1:                      |------------------|
client2:            |------------------|</pre> <h3>octest03</h3>
<pre>Locking overlapping range from a second client where end2 &gt; end1
client1:                      |------------------|
client2:                                |------------------|</pre> <h3>octest04</h3>
<pre>Locking overlapping range from a second client where range2 is entirely within range1
client1:                      |------------------|
client2:                           |--------|</pre> <h3>octest05</h3>
<pre>Locking overlapping range from a second client where range1 is entirely within range2
client1:                      |------------------|
client2:                 |----------------------------|</pre> <h3>octest06</h3>
<pre>Locking full file range from a second client</pre> <h3>octest07</h3>
<pre>Locking overlapping range from a second client where end2 == start1
client1:                      |------------------|
client2:   |------------------|</pre> <h3>octest08</h3>
<pre>Locking overlapping range from a second client where start2 == end1
client1:   |------------------|
client2:                      |------------------|</pre> <h3>octest09</h3>
<pre>Locking overlapping range from multiple clients where range2 and
range3 are entirely within range1
  client1:                     |-----------------------------|
  client2:                          |--------|
  client3:                                    |--------|</pre> <h3>all</h3>
<pre>Run all tests: btest01, nptest01, nptest02, nptest03, nptest04,
nctest01, nctest02, nctest03, nctest04, optest01, optest02, optest03,
optest04, optest05, optest06, optest07, optest08, optest09, octest01,
octest02, octest03, octest04, octest05, octest06, octest07, octest08,
octest09</pre> <h2>EXAMPLES</h2>
<p>Run the tests which use only the main client (no client option): <br/> nfstest_lock --server 192.168.0.2 --export /exports</p>
<p>Use short options instead: <br/> nfstest_lock -s 192.168.0.2 -e /exports</p>
<p>Use positional arguments with nfsversion=3 for extra client: <br/> nfstest_lock -s 192.168.0.2 -e /exports --client 192.168.0.10:::3</p>
<p>Use named arguments instead: <br/> nfstest_lock -s 192.168.0.2 -e /exports --client 192.168.0.10:nfsversion=3</p>
<p>Use positional arguments with nfsversion=3 for second process: <br/> nfstest_lock -s 192.168.0.2 -e /exports --nfsopts :::3</p>
<p>Use named arguments instead: <br/> nfstest_lock -s 192.168.0.2 -e /exports --nfsopts nfsversion=3</p> <h2>NOTES</h2>
<p>The user id in the local host and the host specified by --client must have access to run commands as root using the 'sudo' command without the need for a password.</p>
<p>The user id must be able to 'ssh' to remote host without the need for a password.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-baseobj/">baseobj</a>(3),</b> <b><a href="/docs/linux/man/3-formatstr/">formatstr</a>(3),</b> <b><a href="/docs/linux/man/3-nfstest-test_util/">nfstest.test_util</a>(3),</b> <b><a href="/docs/linux/man/1-nfstest_alloc/">nfstest_alloc</a>(1),</b> <b><a href="/docs/linux/man/1-nfstest_cache/">nfstest_cache</a>(1),</b> <b><a href="/docs/linux/man/1-nfstest_delegation/">nfstest_delegation</a>(1),</b> <b><a href="/docs/linux/man/1-nfstest_dio/">nfstest_dio</a>(1),</b> <b>nfstest_fcmp(1),</b> <b><a href="/docs/linux/man/1-nfstest_file/">nfstest_file</a>(1),</b> <b><a href="/docs/linux/man/1-nfstest_interop/">nfstest_interop</a>(1),</b> <b><a href="/docs/linux/man/1-nfstest_io/">nfstest_io</a>(1),</b> <b><a href="/docs/linux/man/1-nfstest_pkt/">nfstest_pkt</a>(1),</b> <b><a href="/docs/linux/man/1-nfstest_pnfs/">nfstest_pnfs</a>(1),</b> <b><a href="/docs/linux/man/1-nfstest_posix/">nfstest_posix</a>(1),</b> <b>nfstest_rdma(1),</b> <b><a href="/docs/linux/man/1-nfstest_sparse/">nfstest_sparse</a>(1),</b> <b>nfstest_ssc(1),</b> <b>nfstest_xattr(1),</b> <b><a href="/docs/linux/man/1-nfstest_xid/">nfstest_xid</a>(1),</b> <b><a href="/docs/linux/man/3-packet-nfs-nfs3_const/">packet.nfs.nfs3_const</a>(3),</b> <b><a href="/docs/linux/man/3-packet-nfs-nfs4_const/">packet.nfs.nfs4_const</a>(3),</b> <b><a href="/docs/linux/man/3-packet-nfs-nlm4_const/">packet.nfs.nlm4_const</a>(3)</b></p>
 <h2>BUGS</h2>
<p>No known bugs.</p> <h2>AUTHOR</h2>
<p>Jorge Mora (mora@netapp.com)</p>
