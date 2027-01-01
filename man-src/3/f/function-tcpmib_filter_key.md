---
title: "function::tcpmib_filter_key(3)"
name: "function-tcpmib_filter_key"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-tcpmib_filter_key/"
description: "function::tcpmib_filter_key – Default filter function for tcpmib.* probes"
---

<p>function::tcpmib_filter_key – Default filter function for tcpmib.* probes</p> <h2>SYNOPSIS</h2>
<pre><code>    tcpmib_filter_key:long(sk:long,op:long)</code></pre><h2>ARGUMENTS</h2>
<p><i>sk</i></p>
<p>pointer to the struct sock being acted on</p>
<p><i>op</i></p>
<p>value to be counted if <i>sk</i> passes the filter</p> <h2>DESCRIPTION</h2>
<p>This function is a default filter function. The user can replace this function with their own. The user-supplied filter function returns an index key based on the values in <i>sk</i>. A return value of 0 means this particular <i>sk</i> should be not be counted.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::tcpmib-filter-default</i>(3stap)</p>
