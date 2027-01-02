---
title: "nflog_snprintf_xml(3)"
name: "nflog_snprintf_xml"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nflog_snprintf_xml/"
description: "nflog_snprintf_xml – Printing"
---

<p>nflog_snprintf_xml – Printing</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libnetfilter_log/libnetfilter_log.h&gt;
int nflog_snprintf_xml (char *buf, size_t rem, struct nflog_data *tb, int flags)</code></pre><h2>Function Documentation</h2> <h3>int nflog_snprintf_xml (char * buf, size_t rem, struct nflog_data * tb, int flags)</h3>
<p>nflog_snprintf_xml - print the logged packet in XML format into a buffer</p>
<p><b>Parameters</b></p>
<p><i>buf</i> The buffer that you want to use to print the logged packet
<br/>
<i>rem</i> The size of the buffer that you have passed
<br/>
<i>tb</i> Netlink packet data handle passed to callback function
<br/>
<i>flags</i> The flag that tell what to print into the buffer</p>
<p>This function supports the following flags:</p>

<pre> - NFLOG_XML_PREFIX: include the string prefix
 - NFLOG_XML_HW: include the hardware link layer address
 - NFLOG_XML_MARK: include the packet mark
 - NFLOG_XML_DEV: include the device information
 - NFLOG_XML_PHYSDEV: include the physical device information
 - NFLOG_XML_PAYLOAD: include the payload (in hexadecimal)
 - NFLOG_XML_TIME: include the timestamp
 - NFLOG_XML_CTID: include conntrack id
 - NFLOG_XML_ALL: include all the logging information (all flags set)
</pre>
<p>You can combine these flags with a bitwise OR.</p>

<p><b>Returns</b></p>
<p>-1 in case of failure, otherwise the length of the string that would have been printed into the buffer (in case that there is enough room in it). See snprintf() return value for more information.</p>
<p><b>Errors</b></p>
<p>from underlying calls, in exceptional circumstances</p>
<p>Definition at line <b>1066</b> of file <b>libnetfilter_log.c</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for libnetfilter_log from the source code.</p>
