---
title: "nfstest_rdma(1)"
name: "nfstest_rdma"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nfstest_rdma/"
description: "nfstest_rdma – NFS-over-RDMA functional tests"
---

<p>nfstest_rdma – NFS-over-RDMA functional tests</p> <h2>SYNOPSIS</h2>
<pre><code>nfstest_rdma --server &lt;server&gt; [options]</code></pre><h2>DESCRIPTION</h2>
<p>Verify correct functionality of NFS-over-RDMA</p>
<p>Remote Direct Memory Access (RDMA) provides fast data transfers between servers and storage. NFS over RDMA is best used when a large amount of data needs to be transferred with higher performance than regular NFS. NFS over RDMA is usually used over InfiniBand which provides higher performance and a lower latency.</p>
<p>Although NFS over RDMA is mostly used over InfiniBand, Ethernet could be used as the link protocol as well. RDMA over Converged Ethernet (RoCE) which allows RDMA over Ethernet by encapsulating the InfiniBand transport packet over Ethernet. RoCE provides a couple of variants: RoCEv1 and RoCEv2. One is RoCEv1 which is an Ethernet link layer protocol and provides RDMA functionality between two hosts in the same Ethernet broadcast domain. While the second is RoCEv2 or RRoCE (Remote RoCE) which is an internet layer protocol so these packets can be routed. RoCEv2 runs over UDP/IPv4 or UDP/IPv6. There is also another variant called iWARP which runs over the TCP protocol. Testing is currently supported for all of these variants except for iWARP.</p>
<p>NFS over RDMA has a couple of extra layers in the packet: InfiniBand layer and RPC-over-RDMA or RPCoRDMA layer. The InfiniBand layer contains the OpCode which specifies the type of RDMA operation to perform and the PSN which is the packet sequence number. The RPCoRDMA layer contains the XID and the RDMA chunk lists. The RDMA read chunk list is used to transfer DDP (Direct Data Placement) data from the NFS client to the server, e.g., NFS write call. On the other hand, the RDMA write chunk list is used to transfer DDP data from the NFS server back to the client, e.g., NFS read reply. Only certain NFS operations can be transferred using DDP and only the opaque part of the operation is transferred using either RDMA reads or writes while the rest of the NFS packet is transferred via the receive buffer using the RDMA SEND operation. Finally, the RDMA reply chunk is used to transfer replies having a variable length reply which could be larger than the receive buffer and could not be transferred using the write chunk list because it does not contain a single large opaque item.</p>
<p>Tests are divided into three groups: basic, read and write. The basic tests deal mostly with verifying NFS packets using the reply chunk and some other basic RDMA functionality. The read tests deal with verifying NFS read which in turn verify the RDMA write functionality. Finally, the write tests deal with verifying NFS write which in turn verify the RDMA read functionality. Also, if the NFS read or write is small enough the client could not use the RDMA write or read functionality, but instead could use the receive buffer and transfer the data using the RDMA SEND operations.</p>
<p>Tests verify the RPCoRDMA layer is sent when necessary and that the RDMA chunk lists are sent with the correct information which includes the number of chunks, number of segments in each chunk and the correct information for each segment. Tests verify each segment information is correct and their corresponding RDMA read or write information which includes correct handle, virtual offset, DMA length and the XDR position for the case of RDMA reads. In addition, the correct number of RDMA I/O fragments is also verified and their corresponding lengths and packet sequence numbers.</p>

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
<dd>NFS server port [default: 20049]</dd> 
<dt>--proto=PROTO</dt> 
<dd>NFS protocol name [default: 'rdma']</dd> 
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
<dt>--small-filesize=SMALL_FILESIZE</dt> 
<dd>File size to use for small files [default: 4k]</dd> 
<dt>--large-filesize=LARGE_FILESIZE</dt> 
<dd>File size to use for large files [default: 1m]</dd> 
<dt>--strict</dt> 
<dd>Mark warnings for missing fragments as failures [default: False]</dd>
</dl> <h2>TESTS</h2> <h3>basic</h3>
<pre>Run all NFS-over-RDMA basic functionality tests: basic01, basic02,
basic03, basic04, basic05</pre> <h3>basic01</h3>
<pre>Verify basic NFS-over-RDMA functionality</pre> <h3>basic02</h3>
<pre>Verify NFS-over-RDMA reply chunk on EXCHANGE_ID/SETCLIENTID</pre> <h3>basic03</h3>
<pre>Verify NFS-over-RDMA reply chunk on READDIR</pre> <h3>basic04</h3>
<pre>Verify NFS-over-RDMA reply chunk on READLINK</pre> <h3>basic05</h3>
<pre>Verify NFS-over-RDMA reply chunk on GETATTR(FATTR4_ACL)</pre> <h3>read</h3>
<pre>Run all NFS-over-RDMA functionality tests where file is opened for
reading: read01, read02, read03, read04</pre> <h3>read01</h3>
<pre>Verify NFS-over-RDMA functionality on a file opened for reading (very small file)</pre> <h3>read02</h3>
<pre>Verify NFS-over-RDMA functionality on a file opened for reading (small file)</pre> <h3>read03</h3>
<pre>Verify NFS-over-RDMA functionality on a file opened for reading (medium file)</pre> <h3>read04</h3>
<pre>Verify NFS-over-RDMA functionality on a file opened for reading (large file)</pre> <h3>write</h3>
<pre>Run all NFS-over-RDMA functionality tests where file is opened for
writing: write01, write02, write03, write04</pre> <h3>write01</h3>
<pre>Verify NFS-over-RDMA functionality on a file opened for writing (very small file)</pre> <h3>write02</h3>
<pre>Verify NFS-over-RDMA functionality on a file opened for writing (small file)</pre> <h3>write03</h3>
<pre>Verify NFS-over-RDMA functionality on a file opened for writing (medium file)</pre> <h3>write04</h3>
<pre>Verify NFS-over-RDMA functionality on a file opened for writing (large file)</pre> <h3>all</h3>
<pre>Run all tests: basic01, basic02, basic03, basic04, basic05, read01,
read02, read03, read04, write01, write02, write03, write04</pre> <h2>EXAMPLES</h2>
<p>The only required option is --server <br/> $ nfstest_rdma --server 192.168.0.11</p> <h2>NOTES</h2>
<p>The user id in the local host must have access to run commands as root using the 'sudo' command without the need for a password.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-formatstr/">formatstr</a>(3),</b> <b><a href="/docs/linux/man/3-nfstest-test_util/">nfstest.test_util</a>(3),</b> <b><a href="/docs/linux/man/1-nfstest_alloc/">nfstest_alloc</a>(1),</b> <b><a href="/docs/linux/man/1-nfstest_cache/">nfstest_cache</a>(1),</b> <b><a href="/docs/linux/man/1-nfstest_delegation/">nfstest_delegation</a>(1),</b> <b><a href="/docs/linux/man/1-nfstest_dio/">nfstest_dio</a>(1),</b> <b>nfstest_fcmp(1),</b> <b><a href="/docs/linux/man/1-nfstest_file/">nfstest_file</a>(1),</b> <b><a href="/docs/linux/man/1-nfstest_interop/">nfstest_interop</a>(1),</b> <b><a href="/docs/linux/man/1-nfstest_io/">nfstest_io</a>(1),</b> <b><a href="/docs/linux/man/1-nfstest_lock/">nfstest_lock</a>(1),</b> <b><a href="/docs/linux/man/1-nfstest_pkt/">nfstest_pkt</a>(1),</b> <b><a href="/docs/linux/man/1-nfstest_pnfs/">nfstest_pnfs</a>(1),</b> <b><a href="/docs/linux/man/1-nfstest_posix/">nfstest_posix</a>(1),</b> <b><a href="/docs/linux/man/1-nfstest_sparse/">nfstest_sparse</a>(1),</b> <b>nfstest_ssc(1),</b> <b>nfstest_xattr(1),</b> <b><a href="/docs/linux/man/1-nfstest_xid/">nfstest_xid</a>(1),</b> <b><a href="/docs/linux/man/3-packet-application-rpc_const/">packet.application.rpc_const</a>(3),</b> <b>packet.application.rpcordma_const(3),</b> <b><a href="/docs/linux/man/3-packet-nfs-nfs3_const/">packet.nfs.nfs3_const</a>(3),</b> <b><a href="/docs/linux/man/3-packet-nfs-nfs4_const/">packet.nfs.nfs4_const</a>(3),</b> <b>packet.transport.ib(3),</b> <b>packet.transport.rdmap(3)</b></p>
 <h2>BUGS</h2>
<p>No known bugs.</p> <h2>AUTHOR</h2>
<p>Jorge Mora (mora@netapp.com)</p>
