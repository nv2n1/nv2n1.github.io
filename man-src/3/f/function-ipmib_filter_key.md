---
title: "function::ipmib_filter_key(3)"
name: "function-ipmib_filter_key"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-ipmib_filter_key/"
description: "function::ipmib_filter_key – Default filter function for ipmib.* probes"
---

<p>function::ipmib_filter_key – Default filter function for ipmib.* probes</p> <h2>SYNOPSIS</h2>
<pre><code>    ipmib_filter_key:long(skb:long,op:long,SourceIsLocal:long)</code></pre><h2>ARGUMENTS</h2>
<p><i>skb</i></p>
<p>pointer to the struct sk_buff</p>
<p><i>op</i></p>
<p>value to be counted if <i>skb</i> passes the filter</p>
<p><i>SourceIsLocal</i></p>
<p>1 is local operation and 0 is non-local operation</p> <h2>DESCRIPTION</h2>
<p>This function is a default filter function. The user can replace this function with their own. The user-supplied filter function returns an index key based on the values in <i>skb</i>. A return value of 0 means this particular <i>skb</i> should be not be counted.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::ipmib-filter-default</i>(3stap)</p>
