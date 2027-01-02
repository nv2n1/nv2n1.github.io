---
title: "nflog_unbind_pf(3)"
name: "nflog_unbind_pf"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nflog_unbind_pf/"
description: "nflog_open, nflog_close, nflog_bind_pf, nflog_unbind_pf – LibrarySetup"
---

<p>nflog_open, nflog_close, nflog_bind_pf, nflog_unbind_pf – LibrarySetup</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;netinet/in.h&gt;
#include &lt;libnetfilter_log/libnetfilter_log.h&gt;
struct nflog_handle * nflog_open (void)
int nflog_close (struct nflog_handle *h)
int nflog_bind_pf (struct nflog_handle *h, uint16_t pf)
int nflog_unbind_pf (struct nflog_handle *h, uint16_t pf)</code></pre><h2>Detailed Description</h2>
<p>When the program has finished with libnetfilter_log, it has to call the <b>nflog_close()</b> function to release all associated resources.</p>
 <h2>Function Documentation</h2> <h3>int nflog_bind_pf (struct nflog_handle * h, uint16_t pf)</h3>
<p>nflog_bind_pf - bind a nflog handler to a given protocol family</p>
<p><b>Parameters</b></p>
<p><i>h</i> Netfilter log handle obtained via call to <b>nflog_open()</b>
<br/>
<i>pf</i> protocol family to bind to nflog handler obtained from <b>nflog_open()</b></p>
<p>Binds the given log connection handle to process packets belonging to the given protocol family (ie. PF_INET, PF_INET6, etc).</p>

<p><b>Returns</b></p>
<p>0 on success, -1 on failure with <b>errno</b> set.</p>
<p><b>Errors</b></p>
<p><b>EOPNOTSUPP</b> Not running as root</p>
<p>Definition at line <b>420</b> of file <b>libnetfilter_log.c</b>.</p> <h3>int nflog_close (struct nflog_handle * h)</h3>
<p>nflog_close - close a nflog handler</p>
<p><b>Parameters</b></p>
<p><i>h</i> Netfilter log handle obtained via call to <b>nflog_open()</b></p>
<p>This function closes the nflog handler and free associated resources.</p>

<p><b>Returns</b></p>
<p>0 on success, -1 on failure with <b>errno</b> set.</p>
<p><b>Errors</b></p>
<p>as for <b><a href="/docs/linux/man/2-close/">close</a></b>(2)</p>
<p>Definition at line <b>401</b> of file <b>libnetfilter_log.c</b>.</p> <h3>struct nflog_handle * nflog_open (void )</h3>
<p>nflog_open - open a nflog handler</p>

<p>This function obtains a netfilter log connection handle. When you are finished with the handle returned by this function, you should destroy it by calling <b>nflog_close()</b>. A new netlink connection is obtained internally and associated with the log connection handle returned.</p>

<p><b>Returns</b></p>
<p>a pointer to a new log handle or NULL on failure with <b>errno</b> set.</p>
<p><b>Errors</b></p>
<p>from underlying calls, in exceptional circumstances</p>
<p>Definition at line <b>304</b> of file <b>libnetfilter_log.c</b>.</p> <h3>int nflog_unbind_pf (struct nflog_handle * h, uint16_t pf)</h3>
<p>nflog_unbind_pf - unbind nflog handler from a protocol family</p>
<p><b>Parameters</b></p>
<p><i>h</i> Netfilter log handle obtained via call to <b>nflog_open()</b>
<br/>
<i>pf</i> protocol family to unbind family from</p>
<p>Unbinds the given nflog handle from processing packets belonging to the given protocol family.</p>
<p><b>Returns</b></p>
<p>0 on success, -1 on failure with <b>errno</b> set.</p>
<p><b>Errors</b></p>
<p><b>EOPNOTSUPP</b> Not running as root</p>
<p>Definition at line <b>437</b> of file <b>libnetfilter_log.c</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for libnetfilter_log from the source code.</p>
