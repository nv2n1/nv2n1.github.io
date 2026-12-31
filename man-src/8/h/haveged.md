---
title: "haveged(8)"
name: "haveged"
section: "8"
letter: "h"
url: "/docs/linux/man/8-haveged/"
description: "haveged – Generate random numbers and feed Linux's random device."
---

<p>haveged – Generate random numbers and feed Linux's random device.</p> <h2>SYNOPSIS</h2>
<pre><code>haveged [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>haveged</b> generates an unpredictable stream of random numbers harvested from the indirect effects of hardware events on hidden processor state (caches, branch predictors, memory translation tables, etc) using the HAVEGE (HArdware Volatile Entropy Gathering and Expansion) algorithm. The algorithm operates in user space, no special privilege is required for file system access to the output stream.</p>
<p>Linux pools randomness for distribution by the /dev/random and /dev/urandom device interfaces. The standard mechanisms of filling the /dev/random pool may not be sufficient to meet demand on systems with high needs or limited user interaction. In those circumstances, <b>haveged</b> may be run as a privileged daemon to fill the /dev/random pool whenever the supply of random bits in /dev/random falls below the low water mark of the device.</p>
<p><b>haveged</b> tunes itself to its environment and provides the same built-in test suite for the output stream as used on certified hardware security devices. See <b>NOTES</b> below for further information.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-b nnn, --buffer=nnn</dt> 
<dd>Set collection buffer size to nnn KW. Default is 128KW (or 512KB).</dd> 
<dt>-c cmd, --command=cmd</dt> 
<dd>Switch to command mode and send a command to an already running <b>haveged</b> process or daemon. Currently the only known commands are <i>close</i> to close the current communication socket of the running <b>haveged</b> process as well as <i>root</i>=<i>&lt;new_root&gt;</i> where <i>&lt;new_root&gt;</i> is a place holder for the path of the real new root directory which should provide a haveged installation. The <b>haveged</b> process or daemon will perform a <b><a href="/docs/linux/man/2-chroot/">chroot</a></b>(2) system call followed by a <b><a href="/docs/linux/man/3-execv/">execv</a></b>(3) to become rebased <b>within</b> the new root directory.</dd> 
<dt>-C , --no-command</dt> 
<dd>Disable command mode. The daemon will not open a command socket or create a semaphore. This reduces attack surface when command mode is not needed (e.g. for the long-running system service). Command mode is still available for sending commands to a running instance via <b>-c</b>.</dd> 
<dt>-d nnn, --data=nnn</dt> 
<dd>Set data cache size to nnn KB. Default is 16 or as determined dynamically.</dd> 
<dt>-f file, --file=file</dt> 
<dd>Set output file path for non-daemon use. Default is &quot;sample&quot;, use &quot;-&quot; for stdout.</dd> 
<dt>-F , --Foreground</dt> 
<dd>Run daemon in foreground. Do not fork and detach.</dd> 
<dt>-e , --once</dt> 
<dd>Provide entropy to the kernel once and quit immediatelly.</dd> 
<dt>-i nnn, --inst=nnn</dt> 
<dd>Set instruction cache size to nnn KB. Default is 16 or as determined dynamically.</dd> 
<dt>-n nnn, --number=nnn</dt> 
<dd>Set number of bytes written to the output file. The value may be specified using one of the suffixes k, m, g, or t. The upper bound of this value is &quot;16t&quot; (2^44 Bytes = 16TB). A value of 0 indicates unbounded output and forces output to stdout. This argument is required if the daemon interface is not present. If the daemon interface is present, this setting takes precedence over any --run value.</dd> 
<dt>-o &lt;spec&gt;, --onlinetest=&lt;spec&gt;</dt> 
<dd>Specify online tests to run. The &lt;spec&gt; consists of optional &quot;t&quot;ot and &quot;c&quot;ontinuous groups, each group indicates the procedures to be run, using &quot;a&lt;n&gt;&quot; to indicate a AIS-31 procedure A variant, and &quot;b&quot; to indicate AIS procedure B. The specifications are order independent (procedure B always runs first in each group) and case insensitive. The a&lt;n&gt; variations exist to mitigate the a slow autocorrelation test (test5). Normally all procedure A tests, except the first are iterated 257 times. An a&lt;n&gt; option indicates test5 should only be executed every modulo &lt;n&gt; times during the procedure's 257 repetitions. The effect is so noticeable that A8 is the usual choice. <p>The &quot;tot&quot; tests run only at initialization - there are no negative performance consequences except for a slight increase in the time required to initialize. The &quot;tot&quot; tests guarantee haveged has initialized properly. The use of both test procedures in the &quot;tot&quot; test is highly recommended because the two test emphasize different aspects of RNG quality.</p> <p>In continuous testing, the test sequence is cycled repeatedly. For example, the string &quot;tbca8b&quot; (suitable for an AIS NTG.1 device) would run procedure B for the &quot;tot&quot; test, then cycle between procedure A8 and procedure B continuously for all further output. Continuous testing does not come for free, impacting both throughput and resource consumption. Continual testing also opens up the possibility of a test failure. A strict retry procedure recovers from spurious failure in all but the most extreme circumstances. When the retry fails, operation will terminate unless a &quot;w&quot; has been appended to the test token to make the test advisory only. In our example above, the string &quot;tbca8wbw&quot; would make all continuous tests advisory. For more detailed information on AIS retries see <b>NOTES</b> below.</p> <p>Complete control over the test configuration is provided for flexibility. The defaults (ta8bcb&quot; if run as a daemon and &quot;ta8b&quot; otherwise) are suitable for most circumstances.</p>  </dd> 
<dt>-p file, --pidfile=file</dt> 
<dd>Set file path for the daemon pid file. Default is &quot;/var/run/haveged.pid&quot;,</dd> 
<dt>-r n, --run=n</dt> 
<dd>Set run level for daemon interface: <p>n = 0 Run as daemon - must be root. Fills /dev/random when the supply of random bits <br/> falls below the low water mark of the device.</p> <p>n = 1 Display configuration info and terminate.</p> <p>n &gt; 1 Write &lt;n&gt; kb of output. Deprecated (use --number instead), only provided for backward compatibility.</p> <p>If --number is specified, values other than 0,1 are ignored. Default is 0.</p> </dd> 
<dt>-v n, --verbose=n</dt> 
<dd>Set diagnostic bitmap as sum of following options: <p>1=Show build/tuning summary on termination, summary for online test retries.</p> <p>2=Show online test retry details</p> <p>4=Show timing for collections</p> <p>8=Show collection loop layout</p> <p>16=Show collection loop code offsets</p> <p>32=Show all online test completion detail</p> <p>64=Show info on RNDADDENTROPY operation</p> <p>Default is 0. Use -1 for all diagnostics.</p> </dd> 
<dt>-w nnn, --write=nnn</dt> 
<dd>Set write_wakeup_threshold of daemon interface to nnn bits. Applies only to run level 0.</dd> 
<dt>-V, --version</dt> 
<dd>Print version information and exit</dd> 
<dt>-?, --help</dt> 
<dd>This summary of program options.  </dd>
</dl> <h2>NOTES</h2>
<p>haveged tunes the HAVEGE algorithm for maximum effectiveness using a hierarchy of defaults, command line options, virtual file system information, and cpuid information where available. Under most circumstances, user input is not required for excellent results.</p>
<p>Run-time testing provides assurance of correct haveged operation. The run-time test suite is modeled upon the AIS-31 specification of the German Common Criteria body, BIS. This specification is typically applied to hardware devices, requiring formal certification and mandated start-up and continuous operational testing. Because haveged runs on many different hardware platforms, certification cannot be a goal, but the AIS-31 test suite provides the means to assess haveged output with the same operational tests applied to certified hardware devices.</p>
<p>AIS test procedure A performs 6 tests to check for statistically inconspicuous behavior. AIS test procedure B performs more theoretical tests such as checking multi-step transition probabilities and making an empirical entropy estimate. Procedure A is the much more resource and compute intensive of the two but is still recommended for the haveged start-up tests. Procedure B is well suited to use of haveged as a daemon because the test entropy estimate confirms the entropy estimate haveged uses when adding entropy to the /dev/random device.</p>
<p>No test is perfect. There is a 10e-4 probability that a perfect generator will fail either of the test procedures. AIS-31 mandates a strict retry policy to filter out false alarms and haveged always logs test procedure failures. Retries are expected but rarely observed except when large data sets are generated with continuous testing. See the <b><a href="/docs/linux/man/3-libhavege/">libhavege</a>(3)</b> notes for more detailed information.</p>
 <h2>FILES</h2>
<p>If running as a daemon, access to the following files is required</p> <p><i>/dev/random</i></p>
<p><i>/proc/sys/kernel/osrelease</i></p>
<p><i>/proc/sys/kernel/random/poolsize</i></p>
<p><i>/proc/sys/kernel/random/write_wakeup_threshold</i></p>  <h2>DIAGNOSTICS</h2>
<p>Haveged returns 0 for success and non-zero for failure. The failure return code is 1 &quot;general failure&quot; unless execution is terminated by signal &lt;n&gt;, in which case the return code will be 128 + &lt;n&gt;. The following diagnostics are issued to stderr upon non-zero termination:</p>
<p>Cannot fork into the background</p>
<p>Call to <a href="/docs/linux/man/3-daemon/">daemon</a>(3) failed.</p><p>Cannot open file &lt;s&gt; for writing.</p><p>Could not open sample file &lt;s&gt; for writing.</p><p>Cannot write data in file:</p><p>Could not write data to the sample file.</p><p>Couldn't get pool size.</p><p>Unable to read /proc/sys/kernel/random/poolsize</p><p>Couldn't initialize HAVEGE rng</p><p>Invalid data or instruction cache size.</p><p>Couldn't open PID file &lt;s&gt; for writing</p><p>Unable to write daemon PID</p><p>Couldn't open random device</p><p>Could not open /dev/random for read-write.</p><p>Couldn't query entropy-level from kernel: error</p><p>Call to <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) failed.</p><p>Couldn't open PID file &lt;path&gt; for writing</p><p>Error writing /var/run/haveged.pid</p><p>Fail:set_watermark()</p><p>Unable to write to /proc/sys/kernel/random/write_wakeup_threshold</p><p>RNDADDENTROPY failed!</p><p>Call to <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) to add entropy failed</p><p>RNG failed</p><p>The random number generator failed self-test or encountered a fatal error.</p><p>Select error</p><p>Call to <a href="/docs/linux/man/2-select/">select</a>(2) failed.</p><p>Stopping due to signal &lt;n&gt;</p><p>Signal &lt;n&gt; caught.</p><p>Unable to setup online tests</p><p>Memory unavailable for online test resources.</p>
 <h2>EXAMPLES</h2>
<dl> 
<dt>Write 1.5MB of random data to the file /tmp/random</dt> 
<dd>haveged -n 1.5M -f /tmp/random</dd> 
<dt>Generate a /tmp/keyfile for disk encryption with LUKS</dt> 
<dd>haveged -n 2048 -f /tmp/keyfile</dd> 
<dt>Overwrite partition /dev/sda1 with random data. Be careful, all data on the partition will be lost!</dt> 
<dd>haveged -n 0 | dd of=/dev/sda1</dd> 
<dt>Generate random ASCII passwords of the length 16 characters</dt> 
<dd>(haveged -n 1000 -f - 2&gt;/dev/null | tr -cd '[:graph:]' | fold -w 16 &amp;&amp; echo ) | head</dd> 
<dt>Write endless stream of random bytes to the pipe. Utility pv measures the speed by which data are written to the pipe.</dt> 
<dd>haveged -n 0 | pv &gt; /dev/null</dd> 
<dt>Evaluate speed of haveged to generate 1GB of random data</dt> 
<dd>haveged -n 1g -f - | dd of=/dev/null</dd> 
<dt>Create a random key file containing 65 random keys for the encryption program aespipe.</dt> 
<dd>haveged -n 3705 -f - 2&gt;/dev/null | uuencode -m - | head -n 66 | tail -n 65</dd> 
<dt>Test the randomness of the generated data with dieharder test suite</dt> 
<dd>haveged -n 0 | dieharder -g 200 -a</dd> 
<dt>Test the randomness of the generated data with PractRand test suite</dt> 
<dd>haveged -n 0 | practrand-RNG_test stdin64 -tlmax 16G -multithreaded</dd> 
<dt>Generate 16k of data, testing with procedure A and B with detailed test results. No c result seen because a single buffer fill did not contain enough data to complete the test.</dt> 
<dd>haveged -n 16k -o tba8ca8 -v 33</dd> 
<dt>Generate 16k of data as above with larger buffer. The c test now completes - enough data now generated to complete the test.</dt> 
<dd>haveged -n 16k -o tba8ca8 -v 33 -b 512</dd> 
<dt>Generate 16m of data as above, observe many c test completions with default buffer size.</dt> 
<dd>haveged -n 16m -o tba8ca8 -v 33</dd> 
<dt>Generate large amounts of data - in this case 16TB. Enable initialization test but made continuous tests advisory only to avoid a possible situation that program will terminate because of procedureB failing two times in a row. The probability of procedureB to fail two times in a row can be estimated as &lt;TB to generate&gt;/3000 which yields 0.5% for 16TB.</dt> 
<dd>haveged -n 16T -o tba8cbw -f - | pv &gt; /dev/null</dd> 
<dt>Generate large amounts of data (16TB). Disable continuous tests for the maximum throughput but run the online tests at the startup to make sure that generator for properly initialized:</dt> 
<dd>haveged -n 16T -o tba8c -f - | pv &gt; /dev/null</dd> 
<dt>Create a password equivalent to a key strength of 256 bit</dt> 
<dd>haveged -f - -n 32 2&gt;/dev/null | base64 | tr -d =  </dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt><b><a href="/docs/linux/man/3-libhavege/">libhavege</a>(3),</b></dt> 
<dd><b><a href="/docs/linux/man/8-cryptsetup/">cryptsetup</a>(8),</b> <b><a href="/docs/linux/man/1-aespipe/">aespipe</a>(1),</b> <b><a href="/docs/linux/man/1-pv/">pv</a>(1),</b> <b>openssl(1),</b> <b><a href="/docs/linux/man/1-uuencode/">uuencode</a>(1)</b>  </dd>
</dl> <h2>REFERENCES</h2>
<p><i>HArdware Volatile Entropy Gathering and Expansion: generating unpredictable random numbers at user level</i> by A. Seznec, N. Sendrier, INRIA Research Report, RR-4592, October 2002</p>
<p><i>A proposal for: Functionality classes for random number generators</i> by W. Killmann and W. Schindler, version 2.0, Bundesamt fur Sicherheit in der Informationstechnik (BSI), September, 2011</p>
<p><i>A Statistical Test Suite for the Validation of Random NUmber Generators and Pseudorandom Number Generators for Cryptographic Applications,</i> special publication SP800-22, National Institute of Standards and Technology, revised April, 2010</p>
<p>Additional information can also be found at <b>http://www.issihosts.com/haveged/</b></p>
 <h2>AUTHORS</h2>
<p>Gary Wuertz &lt;gary@issiweb.com&gt; and Jirka Hladky &lt;hladky jiri AT gmail DOT com&gt;</p>
