---
title: "zmq_atomic_counter_destroy(3)"
name: "zmq_atomic_counter_destroy"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zmq_atomic_counter_destroy/"
description: "zmq_atomic_counter_destroy – destroy an atomic counter"
---

<p>zmq_atomic_counter_destroy – destroy an atomic counter</p> <h2>SYNOPSIS</h2>
<pre><code>void zmq_atomic_counter_destroy (void **counter_p);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>zmq_atomic_counter_destroy</i> function destroys an atomic counter and nullifies its reference. Pass the address of an atomic counter (void **) rather than the counter itself. You must destroy all counters that you create, to avoid memory leakage. This function uses platform specific atomic operations.</p> <h2>RETURN VALUE</h2>
<p>The <i>zmq_atomic_counter_destroy()</i> function has no return value.</p> <h2>EXAMPLE</h2>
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
<p><b>zmq_atomic_counter_new</b>(3) <b>zmq_atomic_counter_set</b>(3) <b>zmq_atomic_counter_inc</b>(3) <b>zmq_atomic_counter_dec</b>(3) <b>zmq_atomic_counter_value</b>(3)</p> <h2>AUTHORS</h2>
<p>This page was written by the 0MQ community. To make a change please read the 0MQ Contribution Policy at <b>http://www.zeromq.org/docs:contributing</b>.</p>
