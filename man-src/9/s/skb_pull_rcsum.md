---
title: "skb_pull_rcsum(9)"
name: "skb_pull_rcsum"
section: "9"
letter: "s"
url: "/docs/linux/man/9-skb_pull_rcsum/"
description: "skb_pull_rcsum - pull skb and update receive checksum"
---

skb_pull_rcsum - pull skb and update receive checksum

<h2>Synopsis</h2>

<pre><code>unsigned char *skb_pull_rcsum(struct sk_buff *skb, unsigned int len);</code></pre>

<h2>Arguments</h2>

<i>skb</i>
<dl><dd>buffer to update</dd></dl>
 

 <i>len</i>
<dl><dd>length of data pulled</dd></dl>

<h2>Description</h2>

This function performs an skb_pull on the packet and updates the CHECKSUM_COMPLETE checksum. It should be used on receive path processing instead of skb_pull unless you know that the checksum difference is zero (e.g., a valid IP header) or you are setting ip_summed to CHECKSUM_NONE.

<h2>Copyright</h2>


