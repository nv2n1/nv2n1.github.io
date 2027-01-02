---
title: "uftrace-recv(1)"
name: "uftrace-recv"
section: "1"
letter: "u"
url: "/docs/linux/man/1-uftrace-recv/"
description: "uftrace-recv – Receive tracing data from socket and save it to files"
---

<p>uftrace-recv – Receive tracing data from socket and save it to files</p> <h2>SYNOPSIS</h2>
<pre><code>uftrace recv [options]</code></pre><h2>DESCRIPTION</h2>
<p>This command receives tracing data from the network and saves it to files. Data will be sent using uftrace-record with --host option.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-d <i>DATA</i>, --data=<i>DATA</i></dt> 
<dd>Specify directory name to save received data.</dd> 
<dt>--port=<i>PORT</i></dt> 
<dd>Use given port instead of the default (8090).</dd> 
<dt>--run-cmd=<i>COMMAND</i></dt> 
<dd>Run given (shell) command as soon as receive data. For example, one can run uftrace replay for received data.</dd>
</dl> <h2>EXAMPLE</h2>
<p>The uftrace recv command should be run before sending data by record command.</p>
<dl> 
 
<dd> <pre># HOST
$ uftrace recv -d recv_data --port 1234
    </pre> </dd>
</dl>
<p>Above command starts a server with port by given (default 8090) to receive data from remote client.</p>
<dl> 
 
<dd> <pre># CLIENT
$ uftrace record -d example_data --host localhost --port 1234 example
    </pre> </dd>
</dl>
<p>Above command sends the trace data to a remote server that pointed by given --host option (localhost in this case) after running the example program. And as you see, you can choose save directory by using -d option (sending data will save to example_data in this case).</p>
<dl> 
 
<dd> <pre># HOST : Check received data
$ uftrace replay -d recv_data/example_data
# DURATION    TID     FUNCTION
            [17308] | main() {
            [17308] |   a() {
            [17308] |     b() {
            [17308] |       c() {
   1.058 us [17308] |         getpid();
   4.356 us [17308] |       } /* c */
   4.664 us [17308] |     } /* b */
   4.845 us [17308] |   } /* a */
   5.076 us [17308] | } /* main */
    </pre> </dd>
</dl>
<p>You can find saved trace data of example from recv_data’s subdirectory example_data. Obviously, you should check at HOST.</p> <h2>SEE ALSO</h2>
<p>uftrace(1), uftrace-record(1)</p> <h2>AUTHORS</h2>
<p>Namhyung Kim <a href="mailto:namhyung@gmail.com">namhyung@gmail.com</a>.</p>
