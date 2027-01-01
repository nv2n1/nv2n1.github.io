---

title: "buffer(1)"
name: "buffer"
section: "1"
letter: "b"
url: "/docs/linux/man/1-buffer/"
description: "buffer – very fast reblocking program"
---

<p>buffer – very fast reblocking program</p> <h2>SYNTAX</h2>
<p><b>buffer</b> [<b>-S size</b>] [<b>-b blocks</b>] [<b>-s size</b>] [<b>-z size</b>] [<b>-m size</b>] [<b>-p percentage</b>] [<b>-u microseconds</b>] [<b>-B</b>] [<b>-t</b>] [<b>-Z</b>] [<b>-i filename</b>] [<b>-o filename</b>] [<b>-d</b>]</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-i filename</b></dt> 
<dd>Use the given file as the input file. The default is stdin.</dd> 
<dt><b>-o filename</b></dt> 
<dd>Use the given file as the output file. The default is stdout.</dd> 
<dt><b>-S size</b></dt> 
<dd>After every chunk of this size has been written, print out how much has been written so far. Also prints the total throughput. By default this is not set.</dd> 
<dt><b>-s size</b></dt> 
<dd>Size in bytes of each block. The default blocksize is 10k to match the normal output of the <i><a href="/docs/linux/man/1-tar/">tar</a>(1)</i> program.</dd> 
<dt><b>-z size</b></dt> 
<dd>Combines the <b>-S</b> and <b>-s</b> flags.</dd> 
<dt><b>-b blocks</b></dt> 
<dd>Number of blocks to allocate to shared memory circular buffer. Defaults to the number required to fill up the shared memory requested.</dd> 
<dt><b>-m size</b></dt> 
<dd>Maximum size of the shared memory chunk to allocate for the circular queue. Defaults to one megabyte.</dd> 
<dt><b>-p percentage</b></dt> 
<dd>Only start a write when the given percentage of the internal queue is full. A percentage around 75 often proves best. Defaults to zero.</dd> 
<dt><b>-u microseconds</b></dt> 
<dd>After every write pause for this many microseconds. Defaults to zero. (Surprisingly a small sleep, 100 usecs, after each write can greatly enhance throughput on some drives.)</dd> 
<dt><b>-B</b></dt> 
<dd>Force each block written to be padded out to the blocksize. This is needed by some tape and cartridge drives. Defaults to unpadded. This only affects the last block written.</dd> 
<dt><b>-t</b></dt> 
<dd>On exiting print to stderr a brief message showing the total number of bytes written.</dd> 
<dt><b>-Z</b></dt> 
<dd>If reading/writing directly to a character device (like a tape drive) then after each gigabyte perform an lseek to the start of the file. Use this flag with extreme care. It can only be used on devices where an lseek does not rewind the tape but does reset the kernels position flags. It is used to allow more than 2 gigabytes to be written.</dd> 
<dt><b>-d</b></dt> 
<dd>Print debug information to stderr during operation.</dd>
</dl>
<p>Sizes are a number with an optional trailing character. A 'b' multiplies the size by 512, a 'k' by 1024 and an 'm' by a meg.</p> <h2>DESCRIPTION</h2>
<p><i>Buffer</i> reads from standard input reblocking to the given blocksize and writes each block to standard output.</p>
<p>Internally <i>buffer</i> is a pair of processes communicating via a large circular queue held in shared memory. The reader process only has to block when the queue is full and the writer process when the queue is empty. <i>Buffer</i> is designed to try and keep the writer side continuously busy so that it can stream when writing to tape drives. When used to write tapes with an intervening network <i>buffer</i> can result in a considerable increase in throughput.</p>
<p>The default settings for <i>buffer</i> are normally good enough. If you are a heavy tape user then it is worth your while trying out various different combinations of options. In particular running a <i>buffer</i> at both ends of the pipe can provide a substantial increase (see last example below).</p> <h2>EXAMPLES</h2>
<p>$ <b>buffer &lt; /etc/termcap &gt; /dev/rst8</b></p>
<p>$ <b>tar cf - . | rsh somehost 'buffer &gt; /dev/rst8'</b></p>
<p>$ <b>dump fu - | rsh somehost 'buffer -s 16k &gt; /dev/nrst8'</b> <br/> $ <b>tar cf - . | buffer |</b> <br/>    rsh somehost 'buffer -S 500K -p 75 &gt; /dev/rst0'<b></b></p> <h2>BUFFER LIMITS</h2>
<p>There are 2 limits in <i>buffer</i> affecting the maximum total buffer size: The maximum number of blocks (2048) and the maximum size of a block (512kB). This results in a maximum total buffer size of 1GB.</p>
<p>Note that there is also a kernel limit for the maximum size of a shared memory segment (used by <i>buffer</i> internally) which is typically much lower than the limits in <i>buffer</i>. So if <i>buffer</i> complains about not being able to create a shared memory segment, this limit might have to be raised using the command <b>sysctl kernel.shmmax=</b><i>XXX</i> (see also sysctl(1) and <a href="/docs/linux/man/5-proc/">proc</a>(5)).</p>
 <h2>BUGS</h2>
<p>Internally, for printing purposes, buffer counts in terms of the number of kilobytes output. If the blocksize you use is not a whole number of kilobytes then the numbers printed will be inaccurate.</p>
 <h2>THANKS</h2>
<p>Thanks to Kevin Twidle &lt;kpt@doc.ic.ac.uk&gt; for a lot of early suggestions and patches to make it work with non-tar/dump tapes to exabyte drives.</p>
<p>Thanks to Andi Karrer &lt;karrer@bernina.ethz.ch&gt;, Rumi Zahir &lt;rumi@iis.ethz.ch&gt; and Christoph Wicki &lt;wicki@iis.ethz.ch&gt; for patches to make buffer work when trying to write single tape files of greater than 2 gigabytes.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 1990, 1991 by Lee McLoughlin.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-dd/">dd</a>(1), <a href="/docs/linux/man/1-tar/">tar</a>(1), <a href="/docs/linux/man/1-rsh/">rsh</a>(1)</p>
