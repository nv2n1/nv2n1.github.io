---
title: "nbdkit-exitwhen-filter(1)"
name: "nbdkit-exitwhen-filter"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbdkit-exitwhen-filter/"
description: "nbdkit-exitwhen-filter – exit gracefully when an event occurs"
---

<p>nbdkit-exitwhen-filter – exit gracefully when an event occurs</p> <h2>SYNOPSIS</h2>
<pre><code> nbdkit --filter=exitwhen PLUGIN
                          [exit-when-file-created=FILENAME]
                          [exit-when-file-deleted=FILENAME]
                          [exit-when-pipe-closed=FD]
                          [exit-when-process-exits=PID]
                          [exit-when-script=SCRIPT]
                          [exit-when-poll=SECS]</code></pre><h2>DESCRIPTION</h2>
<p>&quot;nbdkit-exitwhen-filter&quot; is an nbdkit filter that causes nbdkit to exit gracefully when some external event occurs. Built-in events are: a file being created or deleted, a pipe being closed, or a process exiting. You can also define custom events using an external script or command.</p>
<p>After the event occurs nbdkit refuses new connections, waits for all current clients to disconnect, and then exits.</p>
<p>A similar filter is <b>nbdkit-exitlast-filter</b>(1). For other ways to ensure that nbdkit exits when you want see <b>nbdkit-captive</b>(1) and <b>nbdkit-service</b>(1).</p> <h2>EXAMPLES</h2>
<pre> nbdkit --filter=exitwhen memory 1G exit-when-file-created=/tmp/stop
</pre>
<p>nbdkit will run normally until something creates <i>/tmp/stop</i>, whereupon nbdkit will refuse new connections and exit as soon as the last client has disconnected. If <i>/tmp/stop</i> exists before nbdkit starts, it will exit immediately.</p>

<pre> nbdkit --filter=exitwhen memory 1G exit-when-process-exits=1234
</pre>
<p>nbdkit will exit gracefully when PID 1234 exits and all connections close. If you want to exit when the parent process of nbdkit exits, consider using the <i>--exit-with-parent</i> flag instead.</p> <h2>PARAMETERS</h2>
<p>You can define multiple &quot;exit-when-*&quot; events on the command line: nbdkit will exit if any of the events happens. If there are no &quot;exit-when-*&quot; events then the filter does nothing.</p>
<dl> 
<dt><b>exit-when-file-created=</b>FILENAME</dt> 
 
<dt><b>exit-when-file-deleted=</b>FILENAME</dt> 
<dd>Exit when the named file is created or deleted.</dd> 
<dt><b>exit-when-pipe-closed=</b>FD</dt> 
<dd>The read end of a <b><a href="/docs/linux/man/2-pipe/">pipe</a></b>(2) is passed to nbdkit in the given file descriptor number. Exit when the pipe is closed. The filter does not read any data from the pipe. <p>For an example of how to use this parameter, see: https://gitlab.com/nbdkit/nbdkit/-/blob/master/tests/test-exitwhen-pipe-closed.c</p> </dd> 
<dt><b>exit-when-process-exits=</b>PID</dt> 
<dd>Exit when process ID &quot;PID&quot; exits. <p>Note there is a small race between passing the process ID to the filter and the filter checking it for the first time. During this window the original PID might exit and an unrelated program might get the same PID, thus holding nbdkit open for longer than wanted. The pipe method above is more reliable if you are able to modify the other process.</p> </dd> 
<dt><b>exit-when-script=&quot;</b>SCRIPT<b>&quot;</b></dt> 
<dd>Create a custom event using the script or command &quot;SCRIPT&quot;. The &quot;SCRIPT&quot; can be a program, shell script or a command with optional parameters. Note if using a filename here: you may need to use the absolute path because nbdkit changes directory when it daemonizes. <p>The script should exit with code 88 if the event is detected. The filter does different things depending on the exit code of the script:</p> </dd>
</dl> <dl> 
<dt>0</dt> 
<dd><i>The event has not been triggered</i>, so nbdkit continues to process requests as normal.</dd> 
<dt>&quot;1-87&quot;</dt> 
<dd>An error is logged, but the event is <i>not</i> triggered and nbdkit continues to process requests as normal.</dd> 
<dt>88</dt> 
<dd><i>The event has been triggered</i>. nbdkit will refuse new connections and exit gracefully as soon as all current clients disconnect.</dd> 
<dt>&quot;89-&quot;</dt> 
<dd>Exit codes 89 and above are reserved for future use. The behaviour may change in future if scripts return any of these exit codes.</dd>
</dl> 
<dl> 
<dt><b>exit-when-poll=</b>SECS</dt> 
<dd>When nbdkit is serving clients this filter does not need to poll because it can check for events when a client connects or disconnects. However when nbdkit is idle the filter needs to poll for events every &quot;SECS&quot; seconds and if any event happens exit immediately. <p>The default is 60 seconds.</p> </dd>
</dl> <h2>NOTES</h2> <h3>Compared to <i>--exit-with-parent</i></h3>
<p>The nbdkit server option <i>--exit-with-parent</i> causes nbdkit to exit when the parent process exits. It seems similar to:</p>

<pre> nbdkit --filter=exitwhen ... exit-when-process-exits=$$
</pre>
<p>($$ is the parent PID of nbdkit).</p>
<p>But there are significant differences caused by the implementation. <i>--exit-with-parent</i> is implemented using the Linux feature &quot;PR_SET_PDEATHSIG&quot; (&quot;PROC_PDEATHSIG_CTL&quot; on FreeBSD). This causes a signal to be sent to the server when the parent process dies. On receiving the signal nbdkit closes client connections and terminates at once.</p>
<p>On the other hand &quot;exit-when-process-exits&quot; monitors the other process (which does not need to be the parent) and shuts down the server in a different way: currently open connections are allowed to continue until they close.</p>
<p>Neither of these methods is completely reliable in all cases: signals can be lost and there is a possible (albeit very small) race when passing the PID to &quot;exit-when-process-exits&quot;. More reliable methods of clean up are &quot;exit-when-pipe-closed&quot; or putting all of the processes into a cgroup. (See <b>nbdkit-captive</b>(1) and <b>nbdkit-service</b>(1)).</p> <h3>Query --dump-plugin output</h3>
<p>Not all events are supported on all platforms. To query which events the filter supports use:</p>

<pre> $ nbdkit null --filter=exitwhen --dump-plugin
 [...]
 exitwhen_file_created=yes
 exitwhen_file_deleted=yes
 exitwhen_process_exits=yes
 exitwhen_pipe_closed=yes
 exitwhen_script=yes
</pre> <h2>FILES</h2>
<dl> 
<dt><i>$filterdir</i><i>/nbdkit-exitwhen-filter.so</i></dt> 
<dd>The filter. <p>Use &quot;nbdkit --dump-config&quot; to find the location of $filterdir.</p> </dd>
</dl> <h2>VERSION</h2>
<p>&quot;nbdkit-exitwhen-filter&quot; first appeared in nbdkit 1.24.</p> <h2>SEE ALSO</h2>
<p><b>nbdkit</b>(1), <b>nbdkit-exitlast-filter</b>(1), <b>nbdkit-ip-filter</b>(1), <b>nbdkit-limit-filter</b>(1), <b>nbdkit-rate-filter</b>(1), <b>nbdkit-time-limit-filter</b>(1), <b>nbdkit-captive</b>(1), <b>nbdkit-service</b>(1), <b>nbdkit-filter</b>(3), <b>nbdkit-plugin</b>(3).</p> <h2>AUTHORS</h2>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
