---
title: "nfstest_ssc(1)"
name: "nfstest_ssc"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nfstest_ssc/"
description: "nfstest_ssc – Server side copy tests"
---

<p>nfstest_ssc – Server side copy tests</p> <h2>SYNOPSIS</h2>
<pre><code>nfstest_ssc --server &lt;server&gt; [options]</code></pre><h2>DESCRIPTION</h2>
<p>Verify correct functionality of server side copy</p>
<p>Copying a file via NFS the client reads the data from the source file and then writes the same data to the destination file which is located in the same server or it could be located in a different server. Either way the file data is transferred twice, once for reading and the second for writing. Server side copy allows unnecessary network traffic to be eliminated. The intra-server copy allows the client to request the server to perform the copy internally thus avoiding any data being sent through the network at all. In the case for the inter-server copy where the destination server is different from the source server, the client authorizes both servers to interact directly with one another.</p>
<p>The system call copy_file_range is used to send both intra and inter server side copy requests to the correct server.</p>
<p>Basic server side copy tests verify the actual file range from the source file(s) are copied correctly to the destination file(s). Most tests deal with a single source and destination file while verifying the data is copied correctly. Also it verifies the data is copied starting from the correct source offset and it is copied to the correct offset on the destination file. Other tests deal with multiple files: copying multiple source files to a single destination file, a single source file to multiple destination files, or N number of source files to M number of destination files.</p>
<p>Some tests include testing at the protocol level by taking a packet trace and inspecting the actual packets sent to the server or servers. For the intra-server side copy, these tests verify the COPY/CLONE operation is sent to the server with correct arguments. For the inter-server side copy, these tests verify the COPY_NOTIFY operation is sent to the source server with correct arguments to authorize the source server to allow the destination server to copy the data directly; then the client sends the COPY operation to the destination server so it could initiate the actual copy.</p>
<p>The server side copy could either be synchronous or asynchronous depending on both client and server(s). The client could issue either a synchronous or asynchronous copy and the server could either copy the file data in either mode depending on implementation or other factors. In either case, the tests verify the correct functionality for both cases. The CB_OFFLOAD operation is used by the destination server to report the actual results of the copy when it is done. The client could also actively query the destination server for status on a current asynchronous copy using the OFFLOAD_STATUS operation. Also the client has a mechanism to cancel a given asynchronous copy using the OFFLOAD_CANCEL operation.</p>
<p>Negative testing is included whenever possible since some testing cannot be done at the protocol level because the copy_file_range system call does some error checking of its own and the NFS client won't even send a COPY_NOTIFY or COPY operation to the server letting the server deal with the error. Negative tests include trying to copy an invalid source range, having an invalid value for either the offset or the length, trying to copy a region on a source file opened as write only, a destination file opened as read only or the file is a non-regular file type.</p>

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
<dd>File size to use for test files [default: 256k]</dd> 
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
<dt>--dst-server=DST_SERVER</dt> 
<dd>Destination server for inter server side copy [default: none]</dd> 
<dt>--dst-export=DST_EXPORT</dt> 
<dd>Destination export for inter server side copy [default: none]</dd> 
<dt>--ncopies=NCOPIES</dt> 
<dd>Number of concurrent copies to use on intra14 and inter14 tests [default: 4]</dd> 
<dt>--src-files=SRC_FILES</dt> 
<dd>Number of source files to use concurrently on intra15 and inter15 tests [default: 3]</dd> 
<dt>--dst-files=DST_FILES</dt> 
<dd>Number of destination files to use concurrently on intra15 and inter15 tests [default: 2]</dd> 
<dt>--pre-write=PRE_WRITE</dt> 
<dd>Write destination file before copy_file_range [default: 1]</dd> 
<dt>--locks=LOCKS</dt> 
<dd>Lock files [default: 1]</dd>
</dl> <h2>TESTS</h2> <h3>intra</h3>
<pre>Run all intra server side copy tests: intra01, intra02, intra03,
intra04, intra05, intra06, intra07, intra08, intra09, intra10, intra11,
intra12, intra13, intra14, intra15</pre> <h3>pintra</h3>
<pre>Run all positive intra server side copy tests: intra01, intra02,
intra03, intra04, intra05, intra06, intra07, intra08, intra14, intra15</pre> <h3>nintra</h3>
<pre>Run all negative intra server side copy tests: intra09, intra10,
intra11, intra12, intra13</pre> <h3>intra01</h3>
<pre>Verify intra server side COPY succeeds</pre> <h3>intra02</h3>
<pre>Verify intra server side COPY succeeds when using source offset</pre> <h3>intra03</h3>
<pre>Verify intra server side COPY succeeds when using destination offset</pre> <h3>intra04</h3>
<pre>Verify intra server side COPY succeeds when using NULL as source offset</pre> <h3>intra05</h3>
<pre>Verify intra server side COPY succeeds when using NULL as destination
offset</pre> <h3>intra06</h3>
<pre>Verify intra server side COPY succeeds when using count = 0</pre> <h3>intra07</h3>
<pre>Verify intra server side COPY succeeds when the source file is opened
as read/write</pre> <h3>intra08</h3>
<pre>Verify intra server side COPY succeeds when the destination file is
opened as read/write</pre> <h3>intra09</h3>
<pre>Verify intra server side COPY fails when the source file is opened
as write only</pre> <h3>intra10</h3>
<pre>Verify intra server side COPY fails when the destination file is opened
as read only</pre> <h3>intra11</h3>
<pre>Verify intra server side COPY succeeds when source offset is beyond the
end of the file</pre> <h3>intra12</h3>
<pre>Verify intra server side COPY succeeds when source offset plus count
is beyond the end of the file</pre> <h3>intra13</h3>
<pre>Verify intra server side COPY may fail when both source and destination
files point to the same file</pre> <h3>intra14</h3>
<pre>Verify intra server side COPY succeeds when using multiple source and
destination offsets</pre> <h3>intra15</h3>
<pre>Verify intra server side COPY succeeds when using multiple source and
destination files</pre> <h3>inter</h3>
<pre>Run all inter server side copy tests: inter01, inter02, inter03,
inter04, inter05, inter06, inter07, inter08, inter09, inter10, inter11,
inter12, inter13, inter14, inter15</pre> <h3>pinter</h3>
<pre>Run all positive inter server side copy tests: inter01, inter02,
inter03, inter04, inter05, inter06, inter07, inter08, inter13, inter14,
inter15</pre> <h3>ninter</h3>
<pre>Run all negative inter server side copy tests: inter09, inter10,
inter11, inter12</pre> <h3>inter01</h3>
<pre>Verify inter server side COPY succeeds</pre> <h3>inter02</h3>
<pre>Verify inter server side COPY succeeds when using source offset</pre> <h3>inter03</h3>
<pre>Verify inter server side COPY succeeds when using destination offset</pre> <h3>inter04</h3>
<pre>Verify inter server side COPY succeeds when using NULL as source offset</pre> <h3>inter05</h3>
<pre>Verify inter server side COPY succeeds when using NULL as destination
offset</pre> <h3>inter06</h3>
<pre>Verify inter server side COPY succeeds when using count = 0</pre> <h3>inter07</h3>
<pre>Verify inter server side COPY succeeds when the source file is opened
as read/write</pre> <h3>inter08</h3>
<pre>Verify inter server side COPY succeeds when the destination file is
opened as read/write</pre> <h3>inter09</h3>
<pre>Verify inter server side COPY fails when the source file is opened
as write only</pre> <h3>inter10</h3>
<pre>Verify inter server side COPY fails when the destination file is opened
as read only</pre> <h3>inter11</h3>
<pre>Verify inter server side COPY succeeds when source offset is beyond the
end of the file</pre> <h3>inter12</h3>
<pre>Verify inter server side COPY succeeds when source offset plus count
is beyond the end of the file</pre> <h3>inter13</h3>
<pre>Verify inter server side COPY succeeds when both source and destination
file names are the same</pre> <h3>inter14</h3>
<pre>Verify inter server side COPY succeeds when using multiple source and
destination offsets</pre> <h3>inter15</h3>
<pre>Verify inter server side COPY succeeds when using multiple source and
destination files</pre> <h3>positive</h3>
<pre>Run all positive server side copy tests: intra01, intra02, intra03,
intra04, intra05, intra06, intra07, intra08, intra14, intra15, inter01,
inter02, inter03, inter04, inter05, inter06, inter07, inter08, inter13,
inter14, inter15</pre> <h3>negative</h3>
<pre>Run all negative server side copy tests: intra09, intra10, intra11,
intra12, intra13, inter09, inter10, inter11, inter12</pre> <h3>all</h3>
<pre>Run all tests: intra01, intra02, intra03, intra04, intra05, intra06,
intra07, intra08, intra09, intra10, intra11, intra12, intra13, intra14,
intra15, inter01, inter02, inter03, inter04, inter05, inter06, inter07,
inter08, inter09, inter10, inter11, inter12, inter13, inter14, inter15</pre> <h2>EXAMPLES</h2>
<p>The only required option is --server <br/> $ nfstest_ssc --server 192.168.0.11</p> <h2>NOTES</h2>
<p>The user id in the local host and the host specified by --dst-server must have access to run commands as root using the 'sudo' command without the need for a password.</p>
<p>The user id must be able to 'ssh' to remote host without the need for a password.</p>
<p>Valid only for NFS version 4.2 and above.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-baseobj/">baseobj</a>(3),</b> <b><a href="/docs/linux/man/3-formatstr/">formatstr</a>(3),</b> <b><a href="/docs/linux/man/3-nfstest-test_util/">nfstest.test_util</a>(3),</b> <b><a href="/docs/linux/man/1-nfstest_alloc/">nfstest_alloc</a>(1),</b> <b><a href="/docs/linux/man/1-nfstest_cache/">nfstest_cache</a>(1),</b> <b><a href="/docs/linux/man/1-nfstest_delegation/">nfstest_delegation</a>(1),</b> <b><a href="/docs/linux/man/1-nfstest_dio/">nfstest_dio</a>(1),</b> <b>nfstest_fcmp(1),</b> <b><a href="/docs/linux/man/1-nfstest_file/">nfstest_file</a>(1),</b> <b><a href="/docs/linux/man/1-nfstest_interop/">nfstest_interop</a>(1),</b> <b><a href="/docs/linux/man/1-nfstest_io/">nfstest_io</a>(1),</b> <b><a href="/docs/linux/man/1-nfstest_lock/">nfstest_lock</a>(1),</b> <b><a href="/docs/linux/man/1-nfstest_pkt/">nfstest_pkt</a>(1),</b> <b><a href="/docs/linux/man/1-nfstest_pnfs/">nfstest_pnfs</a>(1),</b> <b><a href="/docs/linux/man/1-nfstest_posix/">nfstest_posix</a>(1),</b> <b>nfstest_rdma(1),</b> <b><a href="/docs/linux/man/1-nfstest_sparse/">nfstest_sparse</a>(1),</b> <b>nfstest_xattr(1),</b> <b><a href="/docs/linux/man/1-nfstest_xid/">nfstest_xid</a>(1),</b> <b><a href="/docs/linux/man/3-packet-nfs-nfs3_const/">packet.nfs.nfs3_const</a>(3),</b> <b><a href="/docs/linux/man/3-packet-nfs-nfs4_const/">packet.nfs.nfs4_const</a>(3)</b></p>
 <h2>BUGS</h2>
<p>No known bugs.</p> <h2>AUTHOR</h2>
<p>Jorge Mora (mora@netapp.com)</p>
