---
title: "nfq_snprintf_xml(3)"
name: "nfq_snprintf_xml"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nfq_snprintf_xml/"
description: "Printing – Printing [DEPRECATED]"
---

<p>Printing – Printing [DEPRECATED]</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><pre><code>int nfq_snprintf_xml (char *buf, size_t rem, struct nfq_data *tb, int flags)</code></pre> <h2>Function Documentation</h2> <h3>int nfq_snprintf_xml (char * buf, size_t rem, struct nfq_data * tb, int flags)</h3>
<p>nfq_snprintf_xml - print the enqueued packet in XML format into a buffer</p>
<p><b>Parameters</b></p>
<p><i>buf</i> The buffer that you want to use to print the logged packet
<br/>
<i>rem</i> The size of the buffer that you have passed
<br/>
<i>tb</i> Netlink packet data handle passed to callback function
<br/>
<i>flags</i> The flag that tell what to print into the buffer</p>
<p>This function supports the following flags:</p>

<pre> - NFQ_XML_HW: include the hardware link layer address
 - NFQ_XML_MARK: include the packet mark
 - NFQ_XML_DEV: include the device information
 - NFQ_XML_PHYSDEV: include the physical device information
 - NFQ_XML_PAYLOAD: include the payload (in hexadecimal)
 - NFQ_XML_TIME: include the timestamp
 - NFQ_XML_ALL: include all the logging information (all flags set)
</pre>
<p>You can combine this flags with an binary OR.</p>

<p><b>Returns</b></p>
<p>-1 in case of failure, otherwise the length of the string that would have been printed into the buffer (in case that there is enough room in it). See snprintf() return value for more information.</p>
<p>Definition at line <b>1378</b> of file <b>libnetfilter_queue.c</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for libnetfilter_queue from the source code.</p>
