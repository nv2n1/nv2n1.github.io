---
title: "Perlbal::Manual::HighPriority(3)"
name: "perlbal-manual-highpriority"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perlbal-manual-highpriority/"
description: "Perlbal::Manual::HighPriority – Perlbal's high/low priority queueing system."
---

<p>Perlbal::Manual::HighPriority – Perlbal's high/low priority queueing system.</p> <h3>VERSION</h3>
<p>Perlbal 1.78.</p> <h3>DESCRIPTION</h3>
<p>This document describes Perlbal's high/low priority queueing system.</p>
<p><i>Queuing system</i></p>
<p>Perlbal has three queues: normal, high priority and low priority.</p>
<p>As their names suggest, this means that usually requests get to the normal queue and are dispatched in FIFO order, with high priority requests going to a different queue that gets ahead of the normal one and a low priority queue that only gets done when the high and normal queues are empty.</p>
<p>In a nutshell, whenever Perlbal needs to select which request to take care of next, it first looks for requests in the high priority queue; if that one is empty, it then looks into the normal queue; and, if the normal queue is empty too, it finally looks in the low priority queue.</p>
<p><i>High priority with cookies</i></p>
<p>Perlbal can use cookies to determine if a request should go to the high priority queue (configurable).</p>
<p>The parameters to configure this are &quot;high_priority_cookie&quot; and &quot;high_priority_cookie_contents&quot;; the first defines the name of the field to check for on the cookie and the second one defines the content in that field that will trigger the request going to the fast queue:</p>

<pre>    SET myservice.high_priority_cookie = name_of_the_field
    SET myservice.high_priority_cookie_contents = required_content_on_that_field
</pre>
<p>Here's a clearer example:</p>

<pre>    SET myservice.high_priority_cookie = highpriority
    SET myservice.high_priority_cookie_contents = yes
</pre>
<p><i>High priority with plugins</i></p>
<p>The plugin Perlbal::Plugin::Highpri supports making requests high priority by URI or Host. Also check &quot;make_high_priority&quot; under Perlbal::Manual::Hooks.</p>
<p><i>Queue relief</i></p>
<p>Sometimes if the high priority queue is really busy, the standard queue will suffer from resource starvation. The queue relief system helps prevent this. When there are &quot;queue_relief_size&quot; or more connections in the standard queue, newly available backends have a &quot;queue_relief_chance&quot; percent chance of taking a request from the standard priority queue instead of the high priority queue.</p>

<pre>    SET web_proxy.queue_relief_size = 2000
    SET web_proxy.queue_relief_chance = 30 # 0-100, in percent
</pre>
<p><i>SEE ALSO</i></p>
<p>&quot;make_high_priority&quot; and &quot;make_low_priority&quot; in Perlbal::Manual::Hooks, Perlbal::Plugin::HighPriority.</p>
