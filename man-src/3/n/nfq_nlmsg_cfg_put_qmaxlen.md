---
title: "nfq_nlmsg_cfg_put_qmaxlen(3)"
name: "nfq_nlmsg_cfg_put_qmaxlen"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nfq_nlmsg_cfg_put_qmaxlen/"
description: "nfq_cfg – Config helpers"
---

<p>nfq_cfg – Config helpers</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><pre><code>void nfq_nlmsg_cfg_put_cmd (struct nlmsghdr *nlh, uint16_t pf, uint8_t cmd)
void nfq_nlmsg_cfg_put_params (struct nlmsghdr *nlh, uint8_t mode, int range)
void nfq_nlmsg_cfg_put_qmaxlen (struct nlmsghdr *nlh, uint32_t queue_maxlen)</code></pre> <h2>Function Documentation</h2> <h3>void nfq_nlmsg_cfg_put_cmd (struct nlmsghdr * nlh, uint16_t pf, uint8_t cmd)</h3>
<p>nfq_nlmsg_cfg_put_cmd Add netlink config command to netlink message</p>
<p><b>Parameters</b></p>
<p><i>nlh</i> Pointer to netlink message
<br/>
<i>pf</i> Packet family (e.g. AF_INET)
<br/>
<i>cmd</i> nfqueue nfnetlink command.</p>
<p>Possible commands are:</p>

<ul> <li>NFQNL_CFG_CMD_NONE: Do nothing. It can be useful to know if the queue subsystem is working.</li> <li>NFQNL_CFG_CMD_BIND: Binds the program to a specific queue.</li> <li>NFQNL_CFG_CMD_UNBIND: Unbinds the program to a specifiq queue.</li>
</ul>
<p>Obsolete commands:</p>
<ul> <li>NFQNL_CFG_CMD_PF_BIND: Binds to process packets belonging to the given protocol family (ie. PF_INET, PF_INET6, etc).</li> <li>NFQNL_CFG_CMD_PF_UNBIND: Unbinds from processing packets belonging to the given protocol family. Both commands are ignored by Linux kernel 3.8 and later versions.</li>
</ul>
<p>Definition at line <b>166</b> of file <b>nlmsg.c</b>.</p> <h3>void nfq_nlmsg_cfg_put_params (struct nlmsghdr * nlh, uint8_t mode, int range)</h3>
<p>nfq_nlmsg_cfg_put_params Add parameter to netlink message</p>
<p><b>Parameters</b></p>
<p><i>nlh</i> Pointer to netlink message
<br/>
<i>mode</i> one of NFQNL_COPY_NONE, NFQNL_COPY_META or NFQNL_COPY_PACKET
<br/>
<i>range</i> value of parameter</p>
<p>Definition at line <b>182</b> of file <b>nlmsg.c</b>.</p> <h3>void nfq_nlmsg_cfg_put_qmaxlen (struct nlmsghdr * nlh, uint32_t queue_maxlen)</h3>
<p>nfq_nlmsg_cfg_put_qmaxlen Add queue maximum length to netlink message</p>
<p><b>Parameters</b></p>
<p><i>nlh</i> Pointer to netlink message
<br/>
<i>queue_maxlen</i> Maximum queue length</p>
<p>Definition at line <b>197</b> of file <b>nlmsg.c</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for libnetfilter_queue from the source code.</p>
