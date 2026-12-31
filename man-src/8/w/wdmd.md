---
title: "wdmd(8)"
name: "wdmd"
section: "8"
letter: "w"
url: "/docs/linux/man/8-wdmd/"
description: "wdmd – watchdog multiplexing daemon"
---

<p>wdmd – watchdog multiplexing daemon</p>
 <h2>SYNOPSIS</h2>
<pre><code>wdmd [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>This daemon opens /dev/watchdog and allows multiple independent sources to detmermine whether each KEEPALIVE is done. Every test interval (default 10 seconds), the daemon tests each source. If any test fails, the KEEPALIVE is not done. In the default configuration, the watchdog timer will reset the system if no KEEPALIVE is done for 60 seconds (&quot;fire timeout&quot;). This means that if a single test fails 5-6 times in row, the watchdog will fire and reset the system. With multiple test sources, fewer separate failures back to back can also cause a reset, e.g.</p>
<p>T seconds, P pass, F fail <br/> T00: test1 P, test2 P, test3 P: KEEPALIVE done <br/> T10: test1 F, test2 F, test3 P: KEEPALIVE skipped <br/> T20: test1 F, test2 P, test3 P: KEEPALIVE skipped <br/> T30: test1 P, test2 F, test3 P: KEEPALIVE skipped <br/> T40: test1 P, test2 P, test3 F: KEEPALIVE skipped <br/> T50: test1 F, test2 F, test3 P: KEEPALIVE skipped <br/> T60: test1 P, test2 F, test3 P: KEEPALIVE skipped <br/> T60: watchdog fires, system resets</p>
<p>(Depending on timings, the system may be reset sometime shortly before T60, and the tests at T60 would not be run.)</p>
<p>A crucial aspect to the design and function of wdmd is that if any single source does not pass the test for the length of the fire timeout, the watchdog is guaranteed to fire, regardless of whether other sources on the system have passed or failed. A spurious reset due to the combined effects of multiple failing tests as shown above, is an accepted side effect.</p>
<p>The wdmd init script will load the softdog module if no other watchdog module has been loaded.</p>
<p>wdmd cannot be used on the system with any other program that needs to open /dev/watchdog, e.g. <a href="/docs/linux/man/8-watchdog/">watchdog</a>(8).</p>
 <h3>Test Source: clients</h3>
<p>Using libwdmd, programs connect to wdmd via a unix socket, and send regular messages to wdmd to update an expiry time for their connection. Every test interval, wdmd will check if the expiry time for a connection has been reached. If so, the test for that client fails.</p>
 <h3>Test Source: scripts</h3>
<p>wdmd will run scripts from a designated directory every test interval. If a script exits with 0, the test is considered a success, otherwise a failure. If a script does not exit by the end of the test interval, it is considered a failure.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>--version, -V</b></dt> 
<dd>Print version.  </dd> 
<dt><b>--help, -h</b></dt> 
<dd>Print usage.  </dd> 
<dt><b>--dump, -d</b></dt> 
<dd>Print debug information from the daemon.  </dd> 
<dt><b>--probe, -p</b></dt> 
<dd>Print path of functional watchdog device. Exit code 0 indicates a <br/> functional device was found. Exit code 1 indicates a functional device <br/> was not found.  </dd> 
<dt><b>-D</b></dt> 
<dd>Enable debugging to stderr and don't fork.  </dd> 
<dt><b>-H</b><i> 0|1</i></dt> 
<dd>Enable (1) or disable (0) high priority features such as realtime <br/> scheduling priority and mlockall.  </dd> 
<dt><b>-G</b><i> name</i></dt> 
<dd>Group ownership for the socket.  </dd> 
<dt><b>-S</b><i> 0|1</i></dt> 
<dd>Enable (1) or disable (0) script tests.  </dd> 
<dt><b>-s</b><i> path</i></dt> 
<dd>Path to scripts dir.  </dd> 
<dt><b>-k</b><i> num</i></dt> 
<dd>Kill unfinished scripts after num seconds.  </dd> 
<dt><b>-w</b><i> path</i></dt> 
<dd>The path to the watchdog device to try first.  </dd> 
<dt><b>--trytimeout, -t</b><i> seconds</i></dt> 
<dd>Set the timeout for the watchdog device. Use this to check for supported <br/> timeout values.  </dd> 
<dt><b>--forcefire, -F</b></dt> 
<dd>Force the watchdog to fire and reset the machine. Use with -t.   </dd>
</dl>
