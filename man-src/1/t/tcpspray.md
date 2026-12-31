---

title: "tcpspray(1)"
name: "tcpspray"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tcpspray/"
description: "tcpspray – print average throughput for a tcp connection"
---

<p>tcpspray – print average throughput for a tcp connection</p> <h2>SYNOPSIS</h2>
<pre><code>tcpspray [ -v ] [ -e ] [ -h ] [ -b blksize ] [ -n nblks ] [ -f filename ] hostname</code></pre><h2>DESCRIPTION</h2>
<p><i>tcpspray</i> sends data to either the discard or echo TCP service on the specified host and prints the average throughput.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b></dt> 
<dd>Prints a dot for each block sent. Will also print a backspace for each block received in echo mode. Note: the I/O required for this option will affect the throughput rates.</dd> 
<dt><b>-e</b></dt> 
<dd>Use the TCP echo service instead of discard (the default) and print throughput rates for both transmission and reception.</dd> 
<dt><b>-h</b></dt> 
<dd>Print a usage description.</dd> 
<dt><b>-b</b><i> blksize</i></dt> 
<dd>Sets the size of a block (the internal buffer) in bytes. Defaults to 1024.</dd> 
<dt><b>-n</b><i> nblks</i></dt> 
<dd>Sets the number of blocks to transfer. Defaults to 100.</dd> 
<dt><b>-f</b><i> filename</i></dt> 
<dd>Copy the contents of the specified file into the internal buffer (sized by <b>-b</b> option). The buffer is zeroed by default. If the file is larger than the buffer, only the first <i>blksize</i> bytes will be used. If the file is smaller than the buffer, the remaining bytes are zeroed. <p>This option is useful in determining the relationship of the data transferred to throughput. E.g., if data compression is used on any of the intermediate links comprising the TCP connection, preloading the buffer with a text file will produce greater throughput than with a file that has already been compressed.</p> </dd> 
<dt><b>-d</b><i> delay</i></dt> 
<dd>Sets the time in microseconds to wait between successive buffer transmissions. The default is no delay.    </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-ping/">ping</a></b>(8), <b>spray</b>(8)</p> <h2>AUTHOR</h2>
<p>Greg Christy (gmc@quotron.com)</p>
