---
title: "nfq_unbind_pf(3)"
name: "nfq_unbind_pf"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nfq_unbind_pf/"
description: "LibrarySetup – Library setup [DEPRECATED]"
---

<p>LibrarySetup – Library setup [DEPRECATED]</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><pre><code>struct nfq_handle * nfq_open (void)
int nfq_close (struct nfq_handle *h)
int nfq_bind_pf (struct nfq_handle *h, uint16_t pf)
int nfq_unbind_pf (struct nfq_handle *h, uint16_t pf)</code></pre><h2>Detailed Description</h2>
<p>Library initialisation is made in two steps.</p>

<p>First step is to call <b>nfq_open()</b> to open a NFQUEUE handler.</p>

<p>Second step is to tell the kernel that userspace queueing is handle by NFQUEUE for the selected protocol. This is made by calling <b>nfq_unbind_pf()</b> and <b>nfq_bind_pf()</b> with protocol information. The idea behind this is to enable simultaneously loaded modules to be used for queuing.</p>

<p>Here's a little code snippet that bind with AF_INET:</p>

<pre>        h = nfq_open();
        if (!h) {
                fprintf(stderr, &quot;error during nfq_open()\n&quot;);
                exit(1);
        }
        printf(&quot;unbinding existing nf_queue handler for AF_INET (if any)\n&quot;);
        if (nfq_unbind_pf(h, AF_INET) &lt; 0) {
                fprintf(stderr, &quot;error during nfq_unbind_pf()\n&quot;);
                exit(1);
        }
        printf(&quot;binding nfnetlink_queue as nf_queue handler for AF_INET\n&quot;);
        if (nfq_bind_pf(h, AF_INET) &lt; 0) {
                fprintf(stderr, &quot;error during nfq_bind_pf()\n&quot;);
                exit(1);
        }
</pre>
<p> <br/> Once this is done, you can setup and use a <b>Queue</b>.</p>

<p>When the program has finished with libnetfilter_queue, it has to call the <b>nfq_close()</b> function to free all associated resources.</p> <h2>Function Documentation</h2> <h3>int nfq_bind_pf (struct nfq_handle * h, uint16_t pf)</h3>
<p>nfq_bind_pf - bind a nfqueue handler to a given protocol family</p>
<p><b>Parameters</b></p>
<p><i>h</i> Netfilter queue connection handle obtained via call to <b>nfq_open()</b>
<br/>
<i>pf</i> protocol family to bind to nfqueue handler obtained from <b>nfq_open()</b></p>
<p>Binds the given queue connection handle to process packets belonging to the given protocol family (ie. PF_INET, PF_INET6, etc). This call is obsolete, Linux kernels from 3.8 onwards ignore it.</p>

<p><b>Returns</b></p>
<p>integer inferior to 0 in case of failure</p>
<p>Definition at line <b>474</b> of file <b>libnetfilter_queue.c</b>.</p> <h3>int nfq_close (struct nfq_handle * h)</h3>
<p>nfq_close - close a nfqueue handler</p>
<p><b>Parameters</b></p>
<p><i>h</i> Netfilter queue connection handle obtained via call to <b>nfq_open()</b></p>
<p>This function closes the nfqueue handler and free associated resources.</p>

<p><b>Returns</b></p>
<p>0 on success, non-zero on failure.</p>
<p>Definition at line <b>452</b> of file <b>libnetfilter_queue.c</b>.</p> <h3>struct nfq_handle * nfq_open (void )</h3>
<p>nfq_open - open a nfqueue handler</p>

<p>This function obtains a netfilter queue connection handle. When you are finished with the handle returned by this function, you should destroy it by calling <b>nfq_close()</b>. A new netlink connection is obtained internally and associated with the queue connection handle returned.</p>

<p><b>Returns</b></p>
<p>a pointer to a new queue handle or NULL on failure.</p>
<p>Definition at line <b>363</b> of file <b>libnetfilter_queue.c</b>.</p> <h3>int nfq_unbind_pf (struct nfq_handle * h, uint16_t pf)</h3>
<p>nfq_unbind_pf - unbind nfqueue handler from a protocol family</p>
<p><b>Parameters</b></p>
<p><i>h</i> Netfilter queue connection handle obtained via call to <b>nfq_open()</b>
<br/>
<i>pf</i> protocol family to unbind family from</p>
<p>Unbinds the given queue connection handle from processing packets belonging to the given protocol family.</p>

<p>This call is obsolete, Linux kernels from 3.8 onwards ignore it.</p>
<p>Definition at line <b>490</b> of file <b>libnetfilter_queue.c</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for libnetfilter_queue from the source code.</p>
