---
title: "afp_speedtest(1)"
name: "afp_speedtest"
section: "1"
letter: "a"
url: "/docs/linux/man/1-afp_speedtest/"
description: "afp_speedtest – Simple AFP file transfer benchmarking tool"
---

<p>afp_speedtest – Simple AFP file transfer benchmarking tool</p> <h2>Synopsis</h2>
<pre><code>afp_speedtest [-1234567acDeiLTVvy] [-h host] [-p port] [-s volume] [-P path] [-S volume2] [-u user] [-w password] [-n iterations] [-W warmup] [-t delay] [-d size] [-z sizes] [-q quantum] [-r requests] [-F file] [-f test]</code></pre><h2>Description</h2>
<p><b>afp_speedtest</b> is an AFP benchmark testsuite for read, write, copy and server-side copy operations. It can operate in two modes:</p>
<dl> 
<dt>•</dt> 
<dd><b>AFP Mode</b> (default): Tests AFP protocol performance over the network</dd> 
<dt>•</dt> 
<dd><b>Local Mode</b> (-L): Direct filesystem I/O baseline benchmarking using POSIX syscalls</dd>
</dl>
<p>The tool supports comprehensive performance analysis including:</p>
<dl> 
<dt>•</dt> 
<dd>Multiple iteration testing with warmup runs</dd> 
<dt>•</dt> 
<dd>Statistical analysis (mean, median, standard deviation, percentiles)</dd> 
<dt>•</dt> 
<dd>File size sweeping to test performance across different file sizes</dd> 
<dt>•</dt> 
<dd>TCP network metrics tracking (AFP mode only)</dd> 
<dt>•</dt> 
<dd>CSV output format for data analysis</dd>
</dl> <h2>Options</h2>
<p><b>-1</b> : Use AFP 2.1 protocol version</p>
<p><b>-2</b> : Use AFP 2.2 protocol version</p>
<p><b>-3</b> : Use AFP 3.0 protocol version</p>
<p><b>-4</b> : Use AFP 3.1 protocol version</p>
<p><b>-5</b> : Use AFP 3.2 protocol version</p>
<p><b>-6</b> : Use AFP 3.3 protocol version</p>
<p><b>-7</b> : Use AFP 3.4 protocol version (default)</p>
<p><b>-a</b> : Don’t flush to disk after write</p>
<p><b>-c</b> : CSV output mode (automatically enables statistics and quiet mode)</p>
<p><b>-d</b> <i>size</i> : File size in Mbytes (default: 64 MB, or default size sweep if not specified)</p>
<p><b>-D</b> : Disable O_DIRECT in Local mode (auto-enabled by default for realistic AFP comparison) : Use this flag to test buffered I/O performance with kernel page cache : Ignored in AFP mode (O_DIRECT not applicable)</p>
<p><b>-e</b> : Use sparse file</p>
<p><b>-f</b> <i>tests</i> : Comma-separated list of tests to run: Read, Write, Copy, ServerCopy (default: Write) : Note: ServerCopy is automatically skipped in Local mode as it requires an AFP server</p>
<p><b>-F</b> <i>file</i> : Read from existing file in volume root folder (default: creates temporary files)</p>
<p><b>-h</b> <i>host</i> : Server hostname or IP address (default: localhost, ignored in Local mode)</p>
<p><b>-i</b> : Interactive mode – prompt user before each test (used for debugging)</p>
<p><b>-L</b> : Local mode – use POSIX calls for direct filesystem I/O instead of AFP protocol : Must be used with -P to specify directory path : Provides baseline performance measurements without network/protocol overhead</p>
<p><b>-n</b> <i>iterations</i> : Number of test iterations to run (default: 1) : When &gt; 1, automatically enables statistics output</p>
<p><b>-p</b> <i>port</i> : Server port number (default: 548, ignored in Local mode)</p>
<p><b>-P</b> <i>path</i> : Local directory path for Local mode testing (required when using -L)</p>
<p><b>-q</b> <i>size</i> : Packet/buffer size in Kbytes (default: detected server quantum in AFP mode, 1024 KB in Local mode)</p>
<p><b>-r</b> <i>number</i> : Number of outstanding pipelined requests for parallel I/O operations (default: 1) : Higher values allow multiple in-flight AFP requests, improving throughput on high-latency connections : Note: Values &gt; 1 require careful tuning and may not benefit all scenarios</p>
<p><b>-s</b> <i>volume</i> : Volume name to mount for testing (AFP mode only, ignored in Local mode)</p>
<p><b>-S</b> <i>volume</i> : Second volume name for cross-volume copy testing (AFP mode only)</p>
<p><b>-t</b> <i>seconds</i> : Delay in seconds between test iterations (default: 0) : Useful for cooling down between iterations or simulating real-world usage patterns</p>
<p><b>-T</b> : Show statistics (mean, median, std dev, min, max, P95) : Automatically enabled when iterations &gt; 1 or when using size sweep</p>
<p><b>-u</b> <i>user</i> : Username for AFP server authentication (default: current uid, ignored in Local mode)</p>
<p><b>-v</b> : Verbose output</p>
<p><b>-V</b> : Very verbose output</p>
<p><b>-w</b> <i>password</i> : Password for AFP server authentication (ignored in Local mode)</p>
<p><b>-W</b> <i>warmup</i> : Number of warmup runs excluded from statistics (default: 1) : Warmup runs are marked with [W#] prefix and not included in statistics</p>
<p><b>-y</b> : Use a new file for each run (default: reuse same filename)</p>
<p><b>-z</b> <i>sizes</i> : File size sweep mode – comma-separated list of sizes in MB : Example: -z 0.004,0.008,0.016,0.032,0.064,0.128,0.256,0.512,1,2,4,8,16,32,64,128,256,512 : Minimum: 0.004 MB (4 KB), Maximum: 1024 MB : If neither -d nor -z is specified, uses default 18-size sweep: 4KB,8KB,16KB,32KB,64KB,128KB,256KB,512KB,1MB,2MB,4MB,8MB,16MB,32MB,64MB,128MB,256MB,512MB</p> <h2>Configuration</h2>
<p>The test runner AFP client only supports the ClearTxt UAM currently. Configure the UAM in netatalk’s afp.conf:</p>
<dl> 
 
<dd> <pre>[Global]
uam list = uams_clrtxt.so
</pre> </dd>
</dl> <h2>Output Modes</h2> <h3>Text Mode (Default)</h3>
<p>Displays formatted tables with:</p>
<dl> 
<dt>•</dt> 
<dd>Per-iteration timing results with throughput</dd> 
<dt>•</dt> 
<dd>Statistical summaries (when enabled)</dd> 
<dt>•</dt> 
<dd>Network/TCP metrics comparison tables (AFP mode only)</dd> 
<dt>•</dt> 
<dd>File size performance summary table (size sweep mode)</dd> 
<dt>•</dt> 
<dd>TCP metrics evolution table (AFP mode with size sweep)</dd>
</dl> <h3>CSV Mode (-c)</h3>
<p>Generates three CSV tables for data analysis:</p>
<dl> 
<dt>1.</dt> 
<dd><b>Test Data Table</b>: Individual iteration results (test_name, iteration, file_size_mb, microseconds, throughput_mbs)</dd> 
<dt>2.</dt> 
<dd><b>File Size Summary Table</b>: Aggregated statistics per file size (mean, median, min, max throughput and timing)</dd> 
<dt>3.</dt> 
<dd><b>TCP Metrics Evolution Table</b> (AFP mode only): Initial vs final TCP metrics across all tests</dd>
</dl> <h2>Examples</h2> <h3>AFP Mode Examples</h3>
<p>Run 5 iterations of all four benchmark tests over AFP:</p>
<dl> 
 
<dd> <pre>afp_speedtest -h 10.0.0.10 -s speed1 -u myuser -w mypass -n 5 -f Read,Write,Copy,ServerCopy
</pre> </dd>
</dl>
<p>Run a single 64 MB write test:</p>
<dl> 
 
<dd> <pre>afp_speedtest -h 10.0.0.10 -s speed1 -u myuser -w mypass -d 64 -f Write
</pre> </dd>
</dl>
<p>Run file size sweep with 10 iterations per size and export to CSV:</p>
<dl> 
 
<dd> <pre>afp_speedtest -h 10.0.0.10 -s speed1 -u myuser -w mypass -n 10 -c -f Read,Write &gt; results.csv
</pre> </dd>
</dl> <h3>Local Mode Examples</h3>
<p>Baseline filesystem performance with 5 iterations:</p>
<dl> 
 
<dd> <pre>afp_speedtest -L -P /mnt/fast_disk -n 5 -f Read,Write,Copy
</pre> </dd>
</dl>
<p>Local mode with custom file size sweep:</p>
<dl> 
 
<dd> <pre>afp_speedtest -L -P /tmp/test -z 1,4,16,64,256 -n 3 -f Read,Write
</pre> </dd>
</dl>
<p>Local mode with buffered I/O (O_DIRECT disabled) and CSV output:</p>
<dl> 
 
<dd> <pre>afp_speedtest -L -D -P /mnt/nvme -c -n 10 -f Read,Write &gt; nvme_buffered.csv
</pre> </dd>
</dl>
<p>Local mode with O_DIRECT (default, for AFP comparison):</p>
<dl> 
 
<dd> <pre>afp_speedtest -L -P /mnt/nvme -c -n 10 -f Read,Write &gt; nvme_direct.csv
</pre> </dd>
</dl> <h2>Output Example</h2>
<dl> 
 
<dd> <pre>AFP Speedtest - Configuration
════════════════════════════════════════
 Mode:            Local (Direct Filesystem I/O)
 AFP Version:     N/A (Local)
 Directory:       /tmp/speedtest
 Tests:           Read,Write,Copy
 File Size:       64 MB
 Iterations:      5
 Warmup Runs:     1
 Statistics:      Enabled
===== Test Passes for Read =====
Read quantum 1024 KB, size 64 MB
Warmup: 1 runs, Measured: 5 runs
run	  microsec	  MB/s
[W1]	    11739	5451.91
1	     9511	6729.05
2	     9700	6597.94
3	     9174	6976.24
4	     8949	7151.64
5	     9050	7071.82
===== Statistics for Read =====
File Size:      64 MB
Iterations:     5
Mean:           9277 μs (6898.93 MB/s)
Median:         9174 μs (6976.24 MB/s)
Std Dev:        284 μs (3.06%)
Min:            8949 μs (7151.64 MB/s)
Max:            9700 μs (6597.94 MB/s)
</pre> </dd>
</dl> <h2>See Also</h2>
<p><b>afp_lantest</b>(1), <b><a href="/docs/linux/man/8-afpd/">afpd</a></b>(8)</p>
