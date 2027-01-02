---
title: "mnl_nlmsg_get_payload_offset(3)"
name: "mnl_nlmsg_get_payload_offset"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mnl_nlmsg_get_payload_offset/"
description: "nlmsg – Netlink message helpers"
---

<p>nlmsg – Netlink message helpers</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><pre><code>size_t mnl_nlmsg_size (size_t len)
size_t mnl_nlmsg_get_payload_len (const struct nlmsghdr *nlh)
struct nlmsghdr * mnl_nlmsg_put_header (void *buf)
void * mnl_nlmsg_put_extra_header (struct nlmsghdr *nlh, size_t size)
void * mnl_nlmsg_get_payload (const struct nlmsghdr *nlh)
void * mnl_nlmsg_get_payload_offset (const struct nlmsghdr *nlh, size_t offset)
bool mnl_nlmsg_ok (const struct nlmsghdr *nlh, int len)
struct nlmsghdr * mnl_nlmsg_next (const struct nlmsghdr *nlh, int *len)
void * mnl_nlmsg_get_payload_tail (const struct nlmsghdr *nlh)
bool mnl_nlmsg_seq_ok (const struct nlmsghdr *nlh, unsigned int seq)
bool mnl_nlmsg_portid_ok (const struct nlmsghdr *nlh, unsigned int portid)
void mnl_nlmsg_fprintf (FILE *fd, const void *data, size_t datalen, size_t extra_header_size)</code></pre><h2>Detailed Description</h2>
<p>Netlink message:</p>

<pre>        |&lt;----------------- 4 bytes -------------------&gt;|
        |&lt;----- 2 bytes ------&gt;|&lt;------- 2 bytes ------&gt;|
        |-----------------------------------------------|
        |      Message length (including header)        |
        |-----------------------------------------------|
        |     Message type     |     Message flags      |
        |-----------------------------------------------|
        |           Message sequence number             |
        |-----------------------------------------------|
        |                 Netlink PortID                |
        |-----------------------------------------------|
        |                                               |
        .                   Payload                     .
        |_______________________________________________|
</pre>
<p>There is usually an extra header after the the Netlink header (at the beginning of the payload). This extra header is specific of the Netlink subsystem. After this extra header, it comes the sequence of attributes that are expressed in Type-Length-Value (TLV) format.</p> <h2>Function Documentation</h2> <h3>void mnl_nlmsg_fprintf (FILE * fd, const void * data, size_t datalen, size_t extra_header_size)</h3>
<p>mnl_nlmsg_fprintf - print netlink message to file</p>
<p><b>Parameters</b></p>
<p><i>fd</i> pointer to file type
<br/>
<i>data</i> pointer to the buffer that contains messages to be printed
<br/>
<i>datalen</i> length of data stored in the buffer
<br/>
<i>extra_header_size</i> size of the extra header (if any)</p>
<p>This function prints the netlink header to a file handle. It may be useful for debugging purposes. One example of the output is the following:</p>

<pre>----------------        ------------------
|  0000000040  |        | message length |
| 00016 | R-A- |        |  type | flags  |
|  1289148991  |        | sequence number|
|  0000000000  |        |     port ID    |
----------------        ------------------
| 00 00 00 00  |        |  extra header  |
| 00 00 00 00  |        |  extra header  |
| 01 00 00 00  |        |  extra header  |
| 01 00 00 00  |        |  extra header  |
|00008|--|00003|        |len |flags| type|
| 65 74 68 30  |        |      data      |       e t h 0
----------------        ------------------</pre>
<p>This example above shows the netlink message that is send to kernel-space to set up the link interface eth0. The netlink and attribute header data are displayed in base 10 whereas the extra header and the attribute payload are expressed in base 16. The possible flags in the netlink header are:</p>

<ul> <li>R, that indicates that NLM_F_REQUEST is set.</li> <li>M, that indicates that NLM_F_MULTI is set.</li> <li>A, that indicates that NLM_F_ACK is set.</li> <li>E, that indicates that NLM_F_ECHO is set.</li>
</ul>
<p>The lack of one flag is displayed with '-'. On the other hand, the possible attribute flags available are:</p>

<ul> <li>N, that indicates that NLA_F_NESTED is set.</li> <li>B, that indicates that NLA_F_NET_BYTEORDER is set.</li>
</ul>
<p>Definition at line <b>360</b> of file <b>nlmsg.c</b>.</p> <h3>void * mnl_nlmsg_get_payload (const struct nlmsghdr * nlh)</h3>
<p>mnl_nlmsg_get_payload - get a pointer to the payload of the netlink message</p>
<p><b>Parameters</b></p>
<p><i>nlh</i> pointer to a netlink header</p>
<p>This function returns a pointer to the payload of the netlink message.</p>
<p>Definition at line <b>117</b> of file <b>nlmsg.c</b>.</p> <h3>size_t mnl_nlmsg_get_payload_len (const struct nlmsghdr * nlh)</h3>
<p>mnl_nlmsg_get_payload_len - get the length of the Netlink payload</p>
<p><b>Parameters</b></p>
<p><i>nlh</i> pointer to the header of the Netlink message</p>
<p>This function returns the Length of the netlink payload, ie. the length of the full message minus the size of the Netlink header.</p>
<p>Definition at line <b>66</b> of file <b>nlmsg.c</b>.</p> <h3>void * mnl_nlmsg_get_payload_offset (const struct nlmsghdr * nlh, size_t offset)</h3>
<p>mnl_nlmsg_get_payload_offset - get a pointer to the payload of the message</p>
<p><b>Parameters</b></p>
<p><i>nlh</i> pointer to a netlink header
<br/>
<i>offset</i> offset to the payload of the attributes TLV set</p>
<p>This function returns a pointer to the payload of the netlink message plus a given offset.</p>
<p>Definition at line <b>130</b> of file <b>nlmsg.c</b>.</p> <h3>void * mnl_nlmsg_get_payload_tail (const struct nlmsghdr * nlh)</h3>
<p>mnl_nlmsg_get_payload_tail - get the ending of the netlink message</p>
<p><b>Parameters</b></p>
<p><i>nlh</i> pointer to netlink message</p>
<p>This function returns a pointer to the netlink message tail. This is useful to build a message since we continue adding attributes at the end of the message.</p>
<p>Definition at line <b>187</b> of file <b>nlmsg.c</b>.</p> <h3>struct nlmsghdr * mnl_nlmsg_next (const struct nlmsghdr * nlh, int * len)</h3>
<p>mnl_nlmsg_next - get the next netlink message in a multipart message</p>
<p><b>Parameters</b></p>
<p><i>nlh</i> current netlink message that we are handling
<br/>
<i>len</i> length of the remaining bytes in the buffer (passed by reference).</p>
<p>This function returns a pointer to the next netlink message that is part of a multi-part netlink message. Netlink can batch several messages into one buffer so that the receiver has to iterate over the whole set of Netlink messages.</p>

<p>You have to use <b>mnl_nlmsg_ok()</b> to check if the next Netlink message is valid.</p>
<p>Definition at line <b>172</b> of file <b>nlmsg.c</b>.</p> <h3>bool mnl_nlmsg_ok (const struct nlmsghdr * nlh, int len)</h3>
<p>mnl_nlmsg_ok - check a there is room for netlink message</p>
<p><b>Parameters</b></p>
<p><i>nlh</i> netlink message that we want to check
<br/>
<i>len</i> remaining bytes in a buffer that contains the netlink message</p>
<p>This function is used to check that a buffer that contains a netlink message has enough room for the netlink message that it stores, ie. this function can be used to verify that a netlink message is not malformed nor truncated.</p>

<p>This function does not set errno in case of error since it is intended for iterations. Thus, it returns true on success and false on error.</p>

<p>The len parameter may become negative in malformed messages during message iteration, that is why we use a signed integer.</p>
<p>Definition at line <b>152</b> of file <b>nlmsg.c</b>.</p> <h3>bool mnl_nlmsg_portid_ok (const struct nlmsghdr * nlh, unsigned int portid)</h3>
<p>mnl_nlmsg_portid_ok - perform portID origin check</p>
<p><b>Parameters</b></p>
<p><i>nlh</i> current netlink message that we are handling
<br/>
<i>portid</i> netlink portid that we want to check</p>
<p>This functions returns true if the origin is fulfilled, otherwise false is returned. We skip the tracking for netlink message whose portID is zero since it is reserved for event-based kernel notifications. On the other hand, if portid is set but the message PortID is not (i.e. this is an event message coming from kernel-space), then we also skip the tracking. This approach is good if we use the same socket to send commands to kernel-space (that we want to track) and to listen to events (that we do not track).</p>
<p>Definition at line <b>226</b> of file <b>nlmsg.c</b>.</p> <h3>void * mnl_nlmsg_put_extra_header (struct nlmsghdr * nlh, size_t size)</h3>
<p>mnl_nlmsg_put_extra_header - reserve and prepare room for an extra header</p>
<p><b>Parameters</b></p>
<p><i>nlh</i> pointer to Netlink header
<br/>
<i>size</i> size of the extra header that we want to put</p>
<p>This function sets to zero the room that is required to put the extra header after the initial Netlink header. This function also increases the nlmsg_len field. You have to invoke <b>mnl_nlmsg_put_header()</b> before you call this function. This function returns a pointer to the extra header.</p>
<p>Definition at line <b>101</b> of file <b>nlmsg.c</b>.</p> <h3>struct nlmsghdr * mnl_nlmsg_put_header (void * buf)</h3>
<p>mnl_nlmsg_put_header - reserve and prepare room for Netlink header</p>
<p><b>Parameters</b></p>
<p><i>buf</i> memory already allocated to store the Netlink header</p>
<p>This function sets to zero the room that is required to put the Netlink header in the memory buffer passed as parameter. This function also initializes the nlmsg_len field to the size of the Netlink header. This function returns a pointer to the Netlink header structure.</p>
<p>Definition at line <b>80</b> of file <b>nlmsg.c</b>.</p> <h3>bool mnl_nlmsg_seq_ok (const struct nlmsghdr * nlh, unsigned int seq)</h3>
<p>mnl_nlmsg_seq_ok - perform sequence tracking</p>
<p><b>Parameters</b></p>
<p><i>nlh</i> current netlink message that we are handling
<br/>
<i>seq</i> last sequence number used to send a message</p>
<p>This functions returns true if the sequence tracking is fulfilled, otherwise false is returned. We skip the tracking for netlink messages whose sequence number is zero since it is usually reserved for event-based kernel notifications. On the other hand, if seq is set but the message sequence number is not set (i.e. this is an event message coming from kernel-space), then we also skip the tracking. This approach is good if we use the same socket to send commands to kernel-space (that we want to track) and to listen to events (that we do not track).</p>
<p>Definition at line <b>206</b> of file <b>nlmsg.c</b>.</p> <h3>size_t mnl_nlmsg_size (size_t len)</h3>
<p>mnl_nlmsg_size - calculate the size of Netlink message (without alignment)</p>
<p><b>Parameters</b></p>
<p><i>len</i> length of the Netlink payload</p>
<p>This function returns the size of a netlink message (header plus payload) without alignment.</p>
<p>Definition at line <b>54</b> of file <b>nlmsg.c</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for libmnl from the source code.</p>
