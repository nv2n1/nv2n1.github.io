---
title: "function::qs_wait(3)"
name: "function-qs_wait"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-qs_wait/"
description: "function::qs_wait – Function to record enqueue requests"
---

<p>function::qs_wait – Function to record enqueue requests</p> <h2>SYNOPSIS</h2>
<pre><code>    qs_wait(qname:string)</code></pre><h2>ARGUMENTS</h2>
<p><i>qname</i></p>
<p>the name of the queue requesting enqueue</p> <h2>DESCRIPTION</h2>
<p>This function records that a new request was enqueued for the given queue name.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::queue_stats</i>(3stap)</p>
