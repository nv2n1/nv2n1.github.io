---
title: "lat_pagefault(8)"
name: "lat_pagefault"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lat_pagefault/"
description: "lat_pagefault – measure the cost of pagefaulting pages from a file"
---

<p>lat_pagefault – measure the cost of pagefaulting pages from a file</p> <h2>SYNOPSIS</h2>
<pre><code>lat_pagefault [ -P &lt;parallelism&gt; ] [ -W &lt;warmups&gt; ] [ -N &lt;repetitions&gt; ] file [ file.... ]</code></pre><h2>DESCRIPTION</h2>
<p><b>lat_pagefault</b> times how fast a page of a file can be faulted in. The file is flushed from (local) memory by using the <b>msync()</b> interface with the invalidate flag set. (Note that NFS does not send this over the wire so this makes for a handy way to measure the cost of going across the wire.)</p>
<p>The benchmark maps in the entire file and the access pages backwards using a stride of 256K kilobytes.</p> <h2>OUTPUT</h2>
<p>Output format is below; it prints the average cost of page faulting a page.</p>
<p><b>Pagefaults on &lt;file&gt;: &lt;d&gt; usecs</b></p> <h2>BUGS</h2>
<p>Using a stride of 256K may be a bad idea because SCSI controllers may have caches bigger than that.</p> <h2>ACKNOWLEDGEMENT</h2>
<p>Funding for the development of this tool was provided by Sun Microsystems Computer Corporation.</p> <h2>SEE ALSO</h2>
<p>lmbench(8).</p> <h2>AUTHOR</h2>
<p>Carl Staelin and Larry McVoy</p>
<p>Comments, suggestions, and bug reports are always welcome.</p>
