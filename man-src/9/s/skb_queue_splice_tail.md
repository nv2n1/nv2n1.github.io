---
title: "skb_queue_splice_tail(9)"
name: "skb_queue_splice_tail"
section: "9"
letter: "s"
url: "/docs/linux/man/9-skb_queue_splice_tail/"
description: "skb_queue_splice_tail - join two skb lists, each list being a queue"
---

skb_queue_splice_tail - join two skb lists, each list being a queue

<h2>Synopsis</h2>

<pre><code>void skb_queue_splice_tail(const struct sk_buff_head *list, struct sk_buff_head *head);</code></pre>

<h2>Arguments</h2>

<i>list</i>
<dl><dd>the new list to add</dd></dl>
 

 <i>head</i>
<dl><dd>the place to add it in the first list</dd></dl>

<h2>Copyright</h2>


