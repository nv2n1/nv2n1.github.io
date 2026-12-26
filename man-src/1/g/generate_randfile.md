---

title: "generate_randfile(1)"
name: "generate_randfile"
section: "1"
letter: "g"
url: "/docs/linux/man/1-generate_randfile/"
description: "generate_randfile – a program to generate a file of random data"
---

<p><b>generate_randfile</b> - a program to generate a file of random data</p> <h2>SYNOPSIS</h2>
<pre><code>generate_randfile [ -s seed] [ -f file]
    count</code></pre><h2>DESCRIPTION</h2>
<p>Produces a file comprised of random integers in network-byte-order from the <a href="/docs/linux/man/3-rand/">rand</a>(3) library call.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-s</b></dt> 
<dd>the seed to use to create the random numbers.</dd> 
<dt><b>-f</b></dt> 
<dd>the file to create for writing the output (default is to use standard output).</dd> 
<dt><b>count</b></dt> 
<dd>the number of integers to write.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-rand/">rand</a></b>(3)</p>
 <h2>AUTHOR</h2>
<p>These programs were written by Russell Coker &lt;russell@coker.com.au&gt;. May be freely used and distributed without restriction.</p>
 <h2>AVAILABILITY</h2>
<p>The source is available from http://www.coker.com.au/bonnie++ .</p>
<p>See http://etbe.coker.com.au/category/benchmark for further information.</p>
