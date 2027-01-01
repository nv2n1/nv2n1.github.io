---

title: "pcsc-spy(1)"
name: "pcsc-spy"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pcsc-spy/"
description: "pcsc-spy – A PC/SC spy command"
---

<p>pcsc-spy – A PC/SC spy command</p> <h2>SYNOPSIS</h2>
<pre><code>pcsc-spy [-n|--nocolor] [-d|--diffable] [-h|--help] [-v|--version] [-t|--thread] [fifo_filename]</code></pre><h2>DESCRIPTION</h2>
<p>pcsc-spy displays PC/SC calls of an application. It must be used with the <i>libpcscspy.so.0</i> library.</p>
<p>To be able to spy the PC/SC layer, the application flow must be modified using &quot;LIBPCSCLITE_DELEGATE&quot; so that all PC/SC calls are redirected.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b>, <b>--diffable</b></dt> 
<dd>Remove the variable parts (like handler values) from the output so that two execution can be more easily compared.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display a short help text.</dd> 
<dt><b>-n</b>, <b>--nocolor</b></dt> 
<dd>Disable the output colorization (if you want redirect the output in a file for example).</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Print the version of the <i>pcsc-spy</i> program plus a copyright, a list of authors.</dd> 
<dt><b>-t</b>, <b>--thread</b></dt> 
<dd>Add a thread number before each line of log to identify the calls from the same threads.</dd>
</dl> <h2>EXAMPLES</h2>
<p>We will use the &quot;LIBPCSCLITE_DELEGATE&quot; environment variable to load our spying library.</p>
<p>Example:</p>

<pre> sh /usr/share/doc/libpcsclite-dev/setup_spy.sh
 export LIBPCSCLITE_DELEGATE=/lib/x86_64-linux-gnu/libpcscspy.so.0
 LIBPCSCLITE_DELEGATE=/lib/x86_64-linux-gnu/libpcscspy.so.0 my_application
</pre> <h3>Starting the spy tool</h3>
<pre> pcsc-spy
</pre>
<p>If a command argument is passed we use it instead of the default <i>~/pcsc-spy</i> FIFO file. It is then possible to record an execution log and use pcsc-spy multiple times on the same log.</p>
<p>To create the log file just do:</p>

<pre> mkfifo ~/pcsc-spy
 cat ~/pcsc-spy &gt; logfile
</pre>
<p>and run your PC/SC application.</p> <h2>FILES</h2>
<p><i>~/pcsc-spy</i> FIFO file is used by <i>libpcscspy.so.0</i> to send the raw log lines</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-pcscd/">pcscd</a></b>(8)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Ludovic Rousseau &lt;rousseau@free.fr&gt;</p>
