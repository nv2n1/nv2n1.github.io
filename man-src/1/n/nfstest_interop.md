---

title: "nfstest_interop(1)"
name: "nfstest_interop"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nfstest_interop/"
description: "nfstest_interop – NFS interoperability tests"
---

<p>nfstest_interop – NFS interoperability tests</p> <h2>SYNOPSIS</h2>
<pre><code>nfstest_interop --server &lt;server&gt; [options]</code></pre><h2>DESCRIPTION</h2>
<p>Basic interoperability tests verify that a file written with different versions of NFS is written correctly. The contents of the file are verified by reading the file back using one of the NFS versions.</p>
<p>The tests append different data from different versions of NFS one at a time then reads the contents of the file to verify it was written correctly. This is done twice for each test:</p>
<p> <br/> 1) Mount different versions of NFS (NFSv3, NFSv4, NFSv4.1) <br/> 2) Create empty file <br/> 3) Append data using NFSv3 <br/> 4) Append data using NFSv4 <br/> 5) Append data using NFSv4.1 <br/> 6) Read file and verify contents are correct <br/> 7) Append data using NFSv3 <br/> 8) Append data using NFSv4 <br/> 9) Append data using NFSv4.1 <br/> 10) Read file and verify contents are correct</p>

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
<dt>--datasize=DATASIZE</dt> 
<dd>Size of data to be written by each version of NFS [default: '10']</dd>
</dl> <h2>TESTS</h2> <h3>test01</h3>
<pre>Verify appending data with NFSv3 is correctly read using NFSv3</pre> <h3>test02</h3>
<pre>Verify appending data with NFSv3 is correctly read using NFSv4</pre> <h3>test03</h3>
<pre>Verify appending data with NFSv3 is correctly read using NFSv4.1</pre> <h3>test04</h3>
<pre>Verify appending data with NFSv4 is correctly read using NFSv3</pre> <h3>test05</h3>
<pre>Verify appending data with NFSv4 is correctly read using NFSv4</pre> <h3>test06</h3>
<pre>Verify appending data with NFSv4 is correctly read using NFSv4.1</pre> <h3>test07</h3>
<pre>Verify appending data with NFSv4.1 is correctly read using NFSv3</pre> <h3>test08</h3>
<pre>Verify appending data with NFSv4.1 is correctly read using NFSv4</pre> <h3>test09</h3>
<pre>Verify appending data with NFSv4.1 is correctly read using NFSv4.1</pre> <h3>test10</h3>
<pre>Verify appending data with NFSv3 and NFSv4 is correctly read using NFSv3</pre> <h3>test11</h3>
<pre>Verify appending data with NFSv3 and NFSv4 is correctly read using NFSv4</pre> <h3>test12</h3>
<pre>Verify appending data with NFSv3 and NFSv4 is correctly read using NFSv4.1</pre> <h3>test13</h3>
<pre>Verify appending data with NFSv4 and NFSv3 is correctly read using NFSv3</pre> <h3>test14</h3>
<pre>Verify appending data with NFSv4 and NFSv3 is correctly read using NFSv4</pre> <h3>test15</h3>
<pre>Verify appending data with NFSv4 and NFSv3 is correctly read using NFSv4.1</pre> <h3>test16</h3>
<pre>Verify appending data with NFSv3 and NFSv4.1 is correctly read using NFSv3</pre> <h3>test17</h3>
<pre>Verify appending data with NFSv3 and NFSv4.1 is correctly read using NFSv4</pre> <h3>test18</h3>
<pre>Verify appending data with NFSv3 and NFSv4.1 is correctly read using NFSv4.1</pre> <h3>test19</h3>
<pre>Verify appending data with NFSv4.1 and NFSv3 is correctly read using NFSv3</pre> <h3>test20</h3>
<pre>Verify appending data with NFSv4.1 and NFSv3 is correctly read using NFSv4</pre> <h3>test21</h3>
<pre>Verify appending data with NFSv4.1 and NFSv3 is correctly read using NFSv4.1</pre> <h3>test22</h3>
<pre>Verify appending data with NFSv4 and NFSv4.1 is correctly read using NFSv3</pre> <h3>test23</h3>
<pre>Verify appending data with NFSv4 and NFSv4.1 is correctly read using NFSv4</pre> <h3>test24</h3>
<pre>Verify appending data with NFSv4 and NFSv4.1 is correctly read using NFSv4.1</pre> <h3>test25</h3>
<pre>Verify appending data with NFSv4.1 and NFSv4 is correctly read using NFSv3</pre> <h3>test26</h3>
<pre>Verify appending data with NFSv4.1 and NFSv4 is correctly read using NFSv4</pre> <h3>test27</h3>
<pre>Verify appending data with NFSv4.1 and NFSv4 is correctly read using NFSv4.1</pre> <h3>test28</h3>
<pre>Verify appending data with NFSv3, NFSv4 and NFSv4.1 is correctly read using NFSv3</pre> <h3>test29</h3>
<pre>Verify appending data with NFSv3, NFSv4 and NFSv4.1 is correctly read using NFSv4</pre> <h3>test30</h3>
<pre>Verify appending data with NFSv3, NFSv4 and NFSv4.1 is correctly read using NFSv4.1</pre> <h3>test31</h3>
<pre>Verify appending data with NFSv4, NFSv3 and NFSv4.1 is correctly read using NFSv3</pre> <h3>test32</h3>
<pre>Verify appending data with NFSv4, NFSv3 and NFSv4.1 is correctly read using NFSv4</pre> <h3>test33</h3>
<pre>Verify appending data with NFSv4, NFSv3 and NFSv4.1 is correctly read using NFSv4.1</pre> <h3>test34</h3>
<pre>Verify appending data with NFSv4, NFSv4.1 and NFSv3 is correctly read using NFSv3</pre> <h3>test35</h3>
<pre>Verify appending data with NFSv4, NFSv4.1 and NFSv3 is correctly read using NFSv4</pre> <h3>test36</h3>
<pre>Verify appending data with NFSv4, NFSv4.1 and NFSv3 is correctly read using NFSv4.1</pre> <h3>test37</h3>
<pre>Verify appending data with NFSv4.1, NFSv4 and NFSv3 is correctly read using NFSv3</pre> <h3>test38</h3>
<pre>Verify appending data with NFSv4.1, NFSv4 and NFSv3 is correctly read using NFSv4</pre> <h3>test39</h3>
<pre>Verify appending data with NFSv4.1, NFSv4 and NFSv3 is correctly read using NFSv4.1</pre> <h3>test40</h3>
<pre>Verify appending data with NFSv4.1, NFSv3 and NFSv4 is correctly read using NFSv3</pre> <h3>test41</h3>
<pre>Verify appending data with NFSv4.1, NFSv3 and NFSv4 is correctly read using NFSv4</pre> <h3>test42</h3>
<pre>Verify appending data with NFSv4.1, NFSv3 and NFSv4 is correctly read using NFSv4.1</pre> <h3>test43</h3>
<pre>Verify appending data with NFSv3, NFSv4.1 and NFSv4 is correctly read using NFSv3</pre> <h3>test44</h3>
<pre>Verify appending data with NFSv3, NFSv4.1 and NFSv4 is correctly read using NFSv4</pre> <h3>test45</h3>
<pre>Verify appending data with NFSv3, NFSv4.1 and NFSv4 is correctly read using NFSv4.1</pre> <h3>all</h3>
<pre>Run all tests: test01, test02, test03, test04, test05, test06, test07,
test08, test09, test10, test11, test12, test13, test14, test15, test16,
test17, test18, test19, test20, test21, test22, test23, test24, test25,
test26, test27, test28, test29, test30, test31, test32, test33, test34,
test35, test36, test37, test38, test39, test40, test41, test42, test43,
test44, test45</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-nfstest-test_util/">nfstest.test_util</a>(3),</b> <b><a href="/docs/linux/man/1-nfstest_alloc/">nfstest_alloc</a>(1),</b> <b><a href="/docs/linux/man/1-nfstest_cache/">nfstest_cache</a>(1),</b> <b><a href="/docs/linux/man/1-nfstest_delegation/">nfstest_delegation</a>(1),</b> <b><a href="/docs/linux/man/1-nfstest_dio/">nfstest_dio</a>(1),</b> <b>nfstest_fcmp(1),</b> <b><a href="/docs/linux/man/1-nfstest_file/">nfstest_file</a>(1),</b> <b><a href="/docs/linux/man/1-nfstest_io/">nfstest_io</a>(1),</b> <b><a href="/docs/linux/man/1-nfstest_lock/">nfstest_lock</a>(1),</b> <b><a href="/docs/linux/man/1-nfstest_pkt/">nfstest_pkt</a>(1),</b> <b><a href="/docs/linux/man/1-nfstest_pnfs/">nfstest_pnfs</a>(1),</b> <b><a href="/docs/linux/man/1-nfstest_posix/">nfstest_posix</a>(1),</b> <b>nfstest_rdma(1),</b> <b><a href="/docs/linux/man/1-nfstest_sparse/">nfstest_sparse</a>(1),</b> <b>nfstest_ssc(1),</b> <b>nfstest_xattr(1),</b> <b><a href="/docs/linux/man/1-nfstest_xid/">nfstest_xid</a>(1),</b> <b><a href="/docs/linux/man/3-packet-nfs-nfs3_const/">packet.nfs.nfs3_const</a>(3),</b> <b><a href="/docs/linux/man/3-packet-nfs-nfs4_const/">packet.nfs.nfs4_const</a>(3)</b></p>
 <h2>BUGS</h2>
<p>No known bugs.</p> <h2>AUTHOR</h2>
<p>Jorge Mora (mora@netapp.com)</p>
