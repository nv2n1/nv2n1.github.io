---
title: "nfq_nlmsg_parse(3)"
name: "nfq_nlmsg_parse"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nfq_nlmsg_parse/"
description: "nlmsg – Netlink message helper functions"
---

<p>nlmsg – Netlink message helper functions</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><pre><code>int nfq_nlmsg_parse (const struct nlmsghdr *nlh, struct nlattr **attr)
struct nlmsghdr * nfq_nlmsg_put (char *buf, int type, uint32_t queue_num)</code></pre> <h2>Function Documentation</h2> <h3>int nfq_nlmsg_parse (const struct nlmsghdr * nlh, struct nlattr ** attr)</h3>
<p>nfq_nlmsg_parse - set packet attributes from netlink message</p>
<p><b>Parameters</b></p>
<p><i>nlh</i> Pointer to netlink message
<br/>
<i>attr</i> Pointer to array of attributes to set</p>
<p><b>Returns</b></p>
<p>MNL_CB_OK on success or MNL_CB_ERROR if any error occurs</p>
<p>Definition at line <b>269</b> of file <b>nlmsg.c</b>.</p> <h3>struct nlmsghdr * nfq_nlmsg_put (char * buf, int type, uint32_t queue_num)</h3>
<p>nfq_nlmsg_put - Convert memory buffer into a Netlink buffer</p>
<p><b>Parameters</b></p>
<p><i>*buf</i> Pointer to memory buffer
<br/>
<i>type</i> Either NFQNL_MSG_CONFIG or NFQNL_MSG_VERDICT
<br/>
<i>queue_num</i> Queue number</p>
<p><b>Returns</b></p>
<p>Pointer to netlink message</p>
<p>Definition at line <b>283</b> of file <b>nlmsg.c</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for libnetfilter_queue from the source code.</p>
