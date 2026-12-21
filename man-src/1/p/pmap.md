---

title: "pmap(1)"
name: "pmap"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmap/"
description: "pmap – report memory map of a process"
---

<p>pmap – report memory map of a process</p> <h2>SYNOPSIS</h2>
<pre><code>pmap [option ...] pid ...</code></pre><h2>DESCRIPTION</h2>
<p>The <b>pmap</b> command reports the memory map of a process or processes.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-x</b>, <b>--extended</b></dt> 
<dd>Show the extended format.</dd> 
<dt><b>-d</b>, <b>--device</b></dt> 
<dd>Show the device format.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Do not display some header or footer lines.</dd> 
<dt><b>-A</b>, <b>--range</b> <i>low</i>,<i>high</i></dt> 
<dd>Limit results to the given range to <i>low</i> and <i>high</i> address range. Notice that the low and high arguments are single string separated with comma.</dd> 
<dt><b>-X</b></dt> 
<dd>Show even more details than the <b>-x</b> option. WARNING: format changes according to <i>/proc/PID/smaps</i></dd> 
<dt><b>-XX</b></dt> 
<dd>Show everything the kernel provides</dd> 
<dt><b>-p</b>, <b>--show-path</b></dt> 
<dd>Show full path to files in the mapping column</dd> 
<dt><b>-k</b>, <b>--use-kernel-name</b></dt> 
<dd>If available, use names provided by the kernel instead of &quot;[ anon ]&quot;</dd> 
<dt><b>-c</b>, <b>--read-rc</b></dt> 
<dd>Read the default configuration</dd> 
<dt><b>-C</b>, <b>--read-rc-from</b> <i>file</i></dt> 
<dd>Read the configuration from <i>file</i></dd> 
<dt><b>-n</b>, <b>--create-rc</b></dt> 
<dd>Create new default configuration</dd> 
<dt><b>-N</b>, <b>--create-rc-to</b> <i>file</i></dt> 
<dd>Create new configuration to <i>file</i></dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display help text and exit.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Display version information and exit.</dd>
</dl> <h2>EXIT STATUS</h2>
<dl> 
<dt><b>0</b></dt> 
<dd>Success.</dd> 
<dt><b>1</b></dt> 
<dd>Failure.</dd> 
<dt><b>42</b></dt> 
<dd>Did not find all processes asked for.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ps/">ps</a></b>(1), <b><a href="/docs/linux/man/1-pgrep/">pgrep</a></b>(1)</p> <h2>STANDARDS</h2>
<p>No standards apply, but <b>pmap</b> looks an awful lot like a SunOS command.</p> <h2>REPORTING BUGS</h2>
<p>Please send bug reports to <a href="mailto:procps@freelists.org">procps@freelists.org</a>.</p>
