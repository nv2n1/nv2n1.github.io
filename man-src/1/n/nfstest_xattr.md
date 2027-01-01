---
title: "nfstest_xattr(1)"
name: "nfstest_xattr"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nfstest_xattr/"
description: "nfstest_xattr – Extended Attributes tests"
---

<p>nfstest_xattr – Extended Attributes tests</p> <h2>SYNOPSIS</h2>
<pre><code>nfstest_xattr --server &lt;server&gt; [options]</code></pre><h2>DESCRIPTION</h2>
<p>Verify correct functionality of extended attributes</p>
<p>Extended attributes are name:value pairs associated permanently with files and directories, similar to the environment strings associated with a process. An attribute may be defined or undefined. If it is defined, its value may be empty or non-empty. Extended attributes are extensions to the normal attributes which are associated with all inodes in the system. They are often used to provide additional functionality to a filesystem.</p>
<p>Tests are divided into five groups: getxattr, setxattr, removexattr, listxattr and cinfo. The getxattr tests verify the retrieval of extended attribute values. The setxattr tests verify the creation or modification of extended attributes. The removexattr tests verify the removal of extended attributes. The listxattr tests verify the listing of extended attributes. And finally, the cinfo tests verify the change info returned by the server is correct when the file is either modified or not from a different client.</p>
<p>Furthermore, when a different client is holding a read delegation, verify the delegation is recalled only when creating, modifying or removing an extended attribute. On the other hand, verify the read delegation is not recalled when listing attributes or retrieving their values.</p>
<p>Negative testing is included like retrieval or removal of an extended attribute name which does not exist. Creating an attribute which already exists should fail while using XATTR_CREATE flag. Trying to modify an attribute which does not exist should fail if using XATTR_REPLACE flag.</p>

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
<dd>NFS version, e.g., 3, 4, 4.1, etc. [default: 4.2]</dd> 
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
<dt>--num-xattrs=NUM_XATTRS</dt> 
<dd>Number of extended attributes to create for listxattr tests with many attributes [default: 20]</dd> 
<dt>--client=CLIENT</dt> 
<dd>Remote NFS client and options used for delegation tests. Clients are separated by a ',' and each client definition is a list of arguments separated by a ':' given in the following order if positional arguments is used (see examples): clientname:server:export:nfsversion:port:proto:sec:mtpoint [default: 'nfsversion=3:proto=tcp:port=2049']</dd> 
<dt>--client-nfsvers=CLIENT_NFSVERS</dt> 
<dd>Comma separated list of valid NFS versions to use in the --client option. An NFS version from this list, which is different than that given by --nfsversion, is selected and included in the --client option [default: 4.0,4.1]</dd>
</dl> <h2>TESTS</h2> <h3>ngetxattr01</h3>
<pre>Verify getting extended attribute</pre> <h3>ngetxattr02</h3>
<pre>Verify getting extended attribute fails when attribute does not exist</pre> <h3>dgetxattr01</h3>
<pre>Verify getting extended attribute
when delegation is granted on second client</pre> <h3>dgetxattr02</h3>
<pre>Verify getting extended attribute fails when attribute does not exist
when delegation is granted on second client</pre> <h3>nsetxattr01</h3>
<pre>Verify setting extended attribute with SETXATTR4_EITHER when attribute does not exist</pre> <h3>nsetxattr02</h3>
<pre>Verify setting extended attribute with SETXATTR4_CREATE when attribute does not exist</pre> <h3>nsetxattr03</h3>
<pre>Verify setting extended attribute with SETXATTR4_REPLACE fails when attribute does not exist</pre> <h3>nsetxattr04</h3>
<pre>Verify setting extended attribute with SETXATTR4_EITHER when attribute already exists</pre> <h3>nsetxattr05</h3>
<pre>Verify setting extended attribute with SETXATTR4_CREATE fails when attribute already exists</pre> <h3>nsetxattr06</h3>
<pre>Verify setting extended attribute with SETXATTR4_REPLACE when attribute already exists</pre> <h3>dsetxattr01</h3>
<pre>Verify setting extended attribute with SETXATTR4_EITHER when attribute does not exist
when delegation is granted on second client</pre> <h3>dsetxattr02</h3>
<pre>Verify setting extended attribute with SETXATTR4_CREATE when attribute does not exist
when delegation is granted on second client</pre> <h3>dsetxattr03</h3>
<pre>Verify setting extended attribute with SETXATTR4_REPLACE fails when attribute does not exist
when delegation is granted on second client</pre> <h3>dsetxattr04</h3>
<pre>Verify setting extended attribute with SETXATTR4_EITHER when attribute already exists
when delegation is granted on second client</pre> <h3>dsetxattr05</h3>
<pre>Verify setting extended attribute with SETXATTR4_CREATE fails when attribute already exists
when delegation is granted on second client</pre> <h3>dsetxattr06</h3>
<pre>Verify setting extended attribute with SETXATTR4_REPLACE when attribute already exists
when delegation is granted on second client</pre> <h3>nremovexattr01</h3>
<pre>Verify removing extended attribute</pre> <h3>nremovexattr02</h3>
<pre>Verify removing extended attribute fails when attribute does not exist</pre> <h3>dremovexattr01</h3>
<pre>Verify removing extended attribute
when delegation is granted on second client</pre> <h3>dremovexattr02</h3>
<pre>Verify removing extended attribute fails when attribute does not exist
when delegation is granted on second client</pre> <h3>nlistxattr01</h3>
<pre>Verify listing extended attributes with no user namespace attributes</pre> <h3>nlistxattr02</h3>
<pre>Verify listing extended attribute</pre> <h3>nlistxattr03</h3>
<pre>Verify listing extended attribute (many attributes)</pre> <h3>dlistxattr01</h3>
<pre>Verify listing extended attributes with no user namespace attributes
when delegation is granted on second client</pre> <h3>dlistxattr02</h3>
<pre>Verify listing extended attribute
when delegation is granted on second client</pre> <h3>dlistxattr03</h3>
<pre>Verify listing extended attribute (many attributes)
when delegation is granted on second client</pre> <h3>ncinfo01</h3>
<pre>Verify SETXATTR change info with SETXATTR4_EITHER when attribute does not exist</pre> <h3>ncinfo02</h3>
<pre>Verify SETXATTR change info with SETXATTR4_EITHER when attribute already exists</pre> <h3>ncinfo03</h3>
<pre>Verify SETXATTR change info with SETXATTR4_CREATE when attribute does not exist</pre> <h3>ncinfo04</h3>
<pre>Verify SETXATTR change info with SETXATTR4_REPLACE when attribute already exists</pre> <h3>mcinfo01</h3>
<pre>Verify SETXATTR change info with SETXATTR4_EITHER when attribute does not exist
when file is modified on second client</pre> <h3>mcinfo02</h3>
<pre>Verify SETXATTR change info with SETXATTR4_EITHER when attribute already exists
when file is modified on second client</pre> <h3>mcinfo03</h3>
<pre>Verify SETXATTR change info with SETXATTR4_CREATE when attribute does not exist
when file is modified on second client</pre> <h3>mcinfo04</h3>
<pre>Verify SETXATTR change info with SETXATTR4_REPLACE when attribute already exists
when file is modified on second client</pre> <h3>getxattr</h3>
<pre>Run all GETXATTR tests: ngetxattr01, ngetxattr02, dgetxattr01,
dgetxattr02</pre> <h3>ngetxattr</h3>
<pre>Run all GETXATTR tests when no open on second client: ngetxattr01,
ngetxattr02</pre> <h3>dgetxattr</h3>
<pre>Run all GETXATTR tests when delegation is granted on second client:
dgetxattr01, dgetxattr02</pre> <h3>setxattr</h3>
<pre>Run all SETXATTR tests: nsetxattr01, nsetxattr02, nsetxattr03,
nsetxattr04, nsetxattr05, nsetxattr06, dsetxattr01, dsetxattr02,
dsetxattr03, dsetxattr04, dsetxattr05, dsetxattr06</pre> <h3>nsetxattr</h3>
<pre>Run all SETXATTR tests when no open on second client: nsetxattr01,
nsetxattr02, nsetxattr03, nsetxattr04, nsetxattr05, nsetxattr06</pre> <h3>dsetxattr</h3>
<pre>Run all SETXATTR tests when delegation is granted on second client:
dsetxattr01, dsetxattr02, dsetxattr03, dsetxattr04, dsetxattr05,
dsetxattr06</pre> <h3>removexattr</h3>
<pre>Run all REMOVEXATTR tests: nremovexattr01, nremovexattr02,
dremovexattr01, dremovexattr02</pre> <h3>nremovexattr</h3>
<pre>Run all REMOVEXATTR tests when no open on second client: nremovexattr01,
nremovexattr02</pre> <h3>dremovexattr</h3>
<pre>Run all REMOVEXATTR tests when delegation is granted on second client:
dremovexattr01, dremovexattr02</pre> <h3>listxattr</h3>
<pre>Run all LISTXATTRS tests: nlistxattr01, nlistxattr02, nlistxattr03,
dlistxattr01, dlistxattr02, dlistxattr03</pre> <h3>nlistxattr</h3>
<pre>Run all LISTXATTRS tests when no open on second client: nlistxattr01,
nlistxattr02, nlistxattr03</pre> <h3>dlistxattr</h3>
<pre>Run all LISTXATTRS tests when delegation is granted on second client:
dlistxattr01, dlistxattr02, dlistxattr03</pre> <h3>cinfo</h3>
<pre>Run all CINFO tests: ncinfo01, ncinfo02, ncinfo03, ncinfo04, mcinfo01,
mcinfo02, mcinfo03, mcinfo04</pre> <h3>ncinfo</h3>
<pre>Run all CINFO tests when no open on second client: ncinfo01, ncinfo02,
ncinfo03, ncinfo04</pre> <h3>mcinfo</h3>
<pre>Run all CINFO tests when file is modified on second client: mcinfo01,
mcinfo02, mcinfo03, mcinfo04</pre> <h3>all</h3>
<pre>Run all tests: ngetxattr01, ngetxattr02, dgetxattr01, dgetxattr02,
nsetxattr01, nsetxattr02, nsetxattr03, nsetxattr04, nsetxattr05,
nsetxattr06, dsetxattr01, dsetxattr02, dsetxattr03, dsetxattr04,
dsetxattr05, dsetxattr06, nremovexattr01, nremovexattr02,
dremovexattr01, dremovexattr02, nlistxattr01, nlistxattr02,
nlistxattr03, dlistxattr01, dlistxattr02, dlistxattr03, ncinfo01,
ncinfo02, ncinfo03, ncinfo04, mcinfo01, mcinfo02, mcinfo03, mcinfo04</pre> <h2>EXAMPLES</h2>
<p>The only required option is --server <br/> $ nfstest_xattr --server 192.168.0.11</p> <h2>NOTES</h2>
<p>The user id in the local host and the host specified by --client must have access to run commands as root using the 'sudo' command without the need for a password.</p>
<p>The user id must be able to 'ssh' to remote host without the need for a password.</p>
<p>Valid only for NFS version 4.2 and above.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-baseobj/">baseobj</a>(3),</b> <b><a href="/docs/linux/man/3-formatstr/">formatstr</a>(3),</b> <b><a href="/docs/linux/man/3-nfstest-test_util/">nfstest.test_util</a>(3),</b> <b><a href="/docs/linux/man/1-nfstest_alloc/">nfstest_alloc</a>(1),</b> <b><a href="/docs/linux/man/1-nfstest_cache/">nfstest_cache</a>(1),</b> <b><a href="/docs/linux/man/1-nfstest_delegation/">nfstest_delegation</a>(1),</b> <b><a href="/docs/linux/man/1-nfstest_dio/">nfstest_dio</a>(1),</b> <b>nfstest_fcmp(1),</b> <b><a href="/docs/linux/man/1-nfstest_file/">nfstest_file</a>(1),</b> <b><a href="/docs/linux/man/1-nfstest_interop/">nfstest_interop</a>(1),</b> <b><a href="/docs/linux/man/1-nfstest_io/">nfstest_io</a>(1),</b> <b><a href="/docs/linux/man/1-nfstest_lock/">nfstest_lock</a>(1),</b> <b><a href="/docs/linux/man/1-nfstest_pkt/">nfstest_pkt</a>(1),</b> <b><a href="/docs/linux/man/1-nfstest_pnfs/">nfstest_pnfs</a>(1),</b> <b><a href="/docs/linux/man/1-nfstest_posix/">nfstest_posix</a>(1),</b> <b>nfstest_rdma(1),</b> <b><a href="/docs/linux/man/1-nfstest_sparse/">nfstest_sparse</a>(1),</b> <b>nfstest_ssc(1),</b> <b><a href="/docs/linux/man/1-nfstest_xid/">nfstest_xid</a>(1),</b> <b><a href="/docs/linux/man/3-packet-nfs-nfs4_const/">packet.nfs.nfs4_const</a>(3)</b></p>
 <h2>BUGS</h2>
<p>No known bugs.</p> <h2>AUTHOR</h2>
<p>Jorge Mora (mora@netapp.com)</p>
