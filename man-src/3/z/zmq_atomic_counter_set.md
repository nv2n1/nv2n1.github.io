---
title: "zmq_atomic_counter_set(3)"
name: "zmq_atomic_counter_set"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zmq_atomic_counter_set/"
description: "zmq_atomic_counter_set – set atomic counter to new value"
---

<p>zmq_atomic_counter_set – set atomic counter to new value</p> <h2>SYNOPSIS</h2>
<pre><code>void zmq_atomic_counter_set (void *counter, int value);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>zmq_atomic_counter_set</i> function sets the counter to a new value, in a threadsafe fashion. The largest value that is guaranteed to work across all platforms is 2^31-1. This function uses platform specific atomic operations.</p> <h2>RETURN VALUE</h2>
<p>The <i>zmq_atomic_counter_set()</i> function has no return value.</p> <h2>EXAMPLE</h2>
<p><b>Test code for atomic counters</b>.</p>
 <pre>void *counter = zmq_atomic_counter_new ();
assert (zmq_atomic_counter_value (counter) == 0);
assert (zmq_atomic_counter_inc (counter) == 0);
assert (zmq_atomic_counter_inc (counter) == 1);
assert (zmq_atomic_counter_inc (counter) == 2);
assert (zmq_atomic_counter_value (counter) == 3);
assert (zmq_atomic_counter_dec (counter) == 1);
assert (zmq_atomic_counter_dec (counter) == 1);
assert (zmq_atomic_counter_dec (counter) == 0);
zmq_atomic_counter_set (counter, 2);
assert (zmq_atomic_counter_dec (counter) == 1);
assert (zmq_atomic_counter_dec (counter) == 0);
zmq_atomic_counter_destroy (&amp;counter);
return 0;</pre>  <h2>SEE ALSO</h2>
<p><b>zmq_atomic_counter_new</b>(3) <b>zmq_atomic_counter_inc</b>(3) <b>zmq_atomic_counter_dec</b>(3) <b>zmq_atomic_counter_value</b>(3) <b>zmq_atomic_counter_destroy</b>(3)</p> <h2>AUTHORS</h2>
<p>This page was written by the 0MQ community. To make a change please read the 0MQ Contribution Policy at <b>http://www.zeromq.org/docs:contributing</b>.</p>
