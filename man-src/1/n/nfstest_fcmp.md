---
title: "nfstest_fcmp(1)"
name: "nfstest_fcmp"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nfstest_fcmp/"
description: "nfstest_fcmp – NFS file compare"
---

<p>nfstest_fcmp – NFS file compare</p> <h2>SYNOPSIS</h2>
<pre><code>nfstest_fcmp --server &lt;server&gt; [options]</code></pre><h2>DESCRIPTION</h2>
<p>Create a file using one set of NFS mount options and then verify the data is correct by reading the file using another set of NFS mount options.</p>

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
<dd>Mount options [default: 'hard']</dd> 
<dt>--datadir=DATADIR</dt> 
<dd>Data directory where files are created, directory is created on the mount point [default: '']  </dd>
</dl> <h3>Logging options:</h3>
<dl> 
<dt>-v VERBOSE, --verbose=VERBOSE</dt> 
<dd>Verbose level for debug messages [default: 'opts|info|dbg1|dbg2|dbg3']</dd> 
<dt>--tverbose=TVERBOSE</dt> 
<dd>Verbose level for test messages [default: '1']</dd> 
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
<dd>Device interface [default: automatically selected]  </dd>
</dl> <h3>File options:</h3>
<dl> 
<dt>--nfiles=NFILES</dt> 
<dd>Number of files to create [default: 0]</dd> 
<dt>--filesize=FILESIZE</dt> 
<dd>File size to use for test files [default: 1m]</dd> 
<dt>--rsize=RSIZE</dt> 
<dd>Read size to use when reading files [default: 64k]</dd> 
<dt>--wsize=WSIZE</dt> 
<dd>Write size to use when writing files [default: 64k]</dd> 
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
<dt>--nfsopts=NFSOPTS</dt> 
<dd>NFS options used for comparing test file. NFS mount definition is a list of arguments separated by a ':' given in the following order if positional arguments are used (see examples): ::export:nfsversion:port:proto:sec</dd> 
<dt>--cmpopts=CMPOPTS</dt> 
<dd>NFS mount options used for comparing test file other than the ones specified in --nfsopts [default: 'hard']</dd>
</dl> <h2>TESTS</h2> <h3>test01</h3>
<pre>Verify data read from file is correct</pre> <h3>test02</h3>
<pre>Verify data written to file is correct</pre> <h3>all</h3>
<pre>Run all tests: test01, test02</pre> <h2>EXAMPLES</h2>
<p>Use positional arguments with nfsversion=3 for second mount: <br/> nfstest_fcmp -s 192.168.0.2 -e /exports --nfsopts :::3</p>
<p>Use named arguments instead: <br/> nfstest_fcmp -s 192.168.0.2 -e /exports --nfsopts nfsversion=3</p> <h2>NOTES</h2>
<p>The user id in the local host must have access to run commands as root using the 'sudo' command without the need for a password.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-nfstest-test_util/">nfstest.test_util</a>(3),</b> <b><a href="/docs/linux/man/1-nfstest_alloc/">nfstest_alloc</a>(1),</b> <b><a href="/docs/linux/man/1-nfstest_cache/">nfstest_cache</a>(1),</b> <b><a href="/docs/linux/man/1-nfstest_delegation/">nfstest_delegation</a>(1),</b> <b><a href="/docs/linux/man/1-nfstest_dio/">nfstest_dio</a>(1),</b> <b><a href="/docs/linux/man/1-nfstest_file/">nfstest_file</a>(1),</b> <b><a href="/docs/linux/man/1-nfstest_interop/">nfstest_interop</a>(1),</b> <b><a href="/docs/linux/man/1-nfstest_io/">nfstest_io</a>(1),</b> <b><a href="/docs/linux/man/1-nfstest_lock/">nfstest_lock</a>(1),</b> <b><a href="/docs/linux/man/1-nfstest_pkt/">nfstest_pkt</a>(1),</b> <b><a href="/docs/linux/man/1-nfstest_pnfs/">nfstest_pnfs</a>(1),</b> <b><a href="/docs/linux/man/1-nfstest_posix/">nfstest_posix</a>(1),</b> <b>nfstest_rdma(1),</b> <b><a href="/docs/linux/man/1-nfstest_sparse/">nfstest_sparse</a>(1),</b> <b>nfstest_ssc(1),</b> <b>nfstest_xattr(1),</b> <b><a href="/docs/linux/man/1-nfstest_xid/">nfstest_xid</a>(1)</b></p>
 <h2>BUGS</h2>
<p>No known bugs.</p> <h2>AUTHOR</h2>
<p>Jorge Mora (mora@netapp.com)</p>
