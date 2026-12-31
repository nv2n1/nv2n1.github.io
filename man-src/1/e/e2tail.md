---

title: "e2tail(1)"
name: "e2tail"
section: "1"
letter: "e"
url: "/docs/linux/man/1-e2tail/"
description: "e2tail – a basic version of the tail command for an ext2 filesystem"
---

<p>e2tail – a basic version of the tail command for an ext2 filesystem</p> <h2>SYNOPSIS</h2>
<pre><code>e2tail [options] file</code></pre><h2>DESCRIPTION</h2>
<p>The <b><a href="/docs/linux/man/1-e2tail/">e2tail</a>(1)</b> command implements a basic version of the <b><a href="/docs/linux/man/1-tail/">tail</a>(1)</b> command.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-n <i>num_lines</i></b></dt> 
<dd>The number of lines to display</dd> 
<dt><b>-f</b></dt> 
<dd>Output appended data as the file grows. This is inode dependent, so if the file is renamed, it will keep checking it.</dd> 
<dt><b>-F</b></dt> 
<dd>Output appended data as the file grows. This is file name dependent, so if the file is renamed, it will check on any new files with the same name as the original. This is useful for watching log files that may be rotated out occasionally. This was requested by a person in the computer security field for monitoring 'honeypot' type machines.</dd> 
<dt><b>-s <i>sleep_interval</i></b></dt> 
<dd>The number of seconds to sleep before checking if the file has grown while in 'follow' mode. The default is 1.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Check `/var/log/messages` on `/dev/sdc1` every 10 seconds</p>
<p> <br/> e2tail -s 10 -F /dev/sdc1:/var/log/messages</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-e2tools/">e2tools</a></b>(7), <b><a href="/docs/linux/man/1-e2ln/">e2ln</a></b>(1), <b><a href="/docs/linux/man/1-e2ls/">e2ls</a></b>(1), <b><a href="/docs/linux/man/1-e2mkdir/">e2mkdir</a></b>(1), <b><a href="/docs/linux/man/1-e2cp/">e2cp</a></b>(1), <b><a href="/docs/linux/man/1-e2rm/">e2rm</a></b>(1), <b><a href="/docs/linux/man/1-e2mv/">e2mv</a></b>(1).</p> <h2>AUTHOR</h2>
<p>The <b>e2tools</b> were written by Keith Sheffield &lt;sheff@pobox.com&gt;.</p>
<p>This manual page was written by Lucas Wall &lt;lwall@debian.org&gt;, for the Debian project (but may be used by others).</p>
