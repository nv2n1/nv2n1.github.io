---
title: "nflog_attr_put_cfg_mode(3)"
name: "nflog_attr_put_cfg_mode"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nflog_attr_put_cfg_mode/"
description: "nflog_nlmsg_put_header, nflog_attr_put_cfg_mode, nflog_attr_put_cfg_cmd, nflog_nlmsg_parse, nflog_nlmsg_snprintf – Netlink message helper functions"
---

<p>nflog_nlmsg_put_header, nflog_attr_put_cfg_mode, nflog_attr_put_cfg_cmd, nflog_nlmsg_parse, nflog_nlmsg_snprintf – Netlink message helper functions</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;netinet/in.h&gt;
#include &lt;libnetfilter_log/libnetfilter_log.h&gt;
struct nlmsghdr * nflog_nlmsg_put_header (char *buf, uint8_t type, uint8_t family, uint16_t gnum)
int nflog_attr_put_cfg_mode (struct nlmsghdr *nlh, uint8_t mode, uint32_t range)
int nflog_attr_put_cfg_cmd (struct nlmsghdr *nlh, uint8_t cmd)
int nflog_nlmsg_parse (const struct nlmsghdr *nlh, struct nlattr **attr)
int nflog_nlmsg_snprintf (char *buf, size_t bufsiz, const struct nlmsghdr *nlh, struct nlattr **attr, enum nflog_output_type type, uint32_t flags)</code></pre><h2>Function Documentation</h2> <h3>int nflog_attr_put_cfg_cmd (struct nlmsghdr * nlh, uint8_t cmd)</h3>
<p>nflog_attr_put_cfg_cmd - add a command attribute to nflog netlink message</p>
<p><b>Parameters</b></p>
<p><i>nlh</i> pointer to netlink message
<br/>
<i>cmd</i> one of the enum nfulnl_msg_config_cmds</p>
<p><b>Returns</b></p>
<p>0</p>
<p>Definition at line <b>84</b> of file <b>nlmsg.c</b>.</p> <h3>int nflog_attr_put_cfg_mode (struct nlmsghdr * nlh, uint8_t mode, uint32_t range)</h3>
<p>nflog_attr_put_cfg_mode - add a mode attribute to nflog netlink message</p>
<p><b>Parameters</b></p>
<p><i>nlh</i> pointer to netlink message
<br/>
<i>mode</i> copy mode: NFULNL_COPY_NONE, NFULNL_COPY_META or NFULNL_COPY_PACKET
<br/>
<i>range</i> copy range</p>
<p><b>Returns</b></p>
<p>0</p>
<p>Definition at line <b>64</b> of file <b>nlmsg.c</b>.</p> <h3>int nflog_nlmsg_parse (const struct nlmsghdr * nlh, struct nlattr ** attr)</h3>
<p>nflog_nlmsg_parse - set nlattrs from netlink message</p>
<p><b>Parameters</b></p>
<p><i>nlh</i> pointer to netlink message
<br/>
<i>attr</i> pointer to an array of nlattr of size NFULA_MAX + 1</p>
<p><b>Returns</b></p>
<p>0</p>
<p>Definition at line <b>162</b> of file <b>nlmsg.c</b>.</p> <h3>struct nlmsghdr * nflog_nlmsg_put_header (char * buf, uint8_t type, uint8_t family, uint16_t gnum)</h3>
<p>nflog_nlmsg_put_header - populate memory buffer with nflog Netlink headers</p>
<p><b>Parameters</b></p>
<p><i>buf</i> pointer to memory buffer
<br/>
<i>type</i> either NFULNL_MSG_PACKET or NFULNL_MSG_CONFIG (enum nfulnl_msg_types)
<br/>
<i>family</i> protocol family
<br/>
<i>gnum</i> group number</p>
<p>Initialises <i>buf</i> to start with a netlink header for the log subsystem followed by an nfnetlink header with the log group</p>
<p><b>Returns</b></p>
<p>pointer to created Netlink header structure</p>
<p>Definition at line <b>39</b> of file <b>nlmsg.c</b>.</p> <h3>int nflog_nlmsg_snprintf (char * buf, size_t bufsiz, const struct nlmsghdr * nlh, struct nlattr ** attr, enum nflog_output_type type, uint32_t flags)</h3>
<p>nflog_nlmsg_snprintf - print a nflog nlattrs to a buffer</p>
<p><b>Parameters</b></p>
<p><i>buf</i> buffer used to build the printable nflog
<br/>
<i>bufsiz</i> size of the buffer
<br/>
<i>nlh</i> pointer to netlink message (to get queue num in the future)
<br/>
<i>attr</i> pointer to an array of nlattr of size NFULA_MAX + 1
<br/>
<i>type</i> print message type in enum nflog_output_type
<br/>
<i>flags</i> The flag that tell what to print into the buffer</p>
<p>This function supports the following types / flags:</p>

<p>type: NFLOG_OUTPUT_XML</p>
<ul> <li>NFLOG_XML_PREFIX: include the string prefix</li> <li>NFLOG_XML_HW: include the hardware link layer address</li> <li>NFLOG_XML_MARK: include the packet mark</li> <li>NFLOG_XML_DEV: include the device information</li> <li>NFLOG_XML_PHYSDEV: include the physical device information</li> <li>NFLOG_XML_PAYLOAD: include the payload (in hexadecimal)</li> <li>NFLOG_XML_TIME: include the timestamp</li> <li>NFLOG_XML_ALL: include all the logging information (all flags set)</li>
</ul>
<p>You can combine these flags with a bitwise OR.</p>

<p><b>Returns</b></p>
<p>-1 on failure else same as snprintf</p>
<p><b>Errors</b></p>
<p><b>EOPNOTSUPP</b> <i>type</i> is unsupported (i.e. not <b>NFLOG_OUTPUT_XML</b>)</p>
<p><b>See also</b></p>
<p><b><a href="/docs/linux/man/3-snprintf/">snprintf</a></b>(3)</p>
<p>Definition at line <b>196</b> of file <b>nlmsg.c</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for libnetfilter_log from the source code.</p>
