---
title: "zmq_atomic_counter_value(3)"
name: "zmq_atomic_counter_value"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zmq_atomic_counter_value/"
description: "zmq_atomic_counter_value – return value of atomic counter"
---

<p>zmq_atomic_counter_value – return value of atomic counter</p> <h2>SYNOPSIS</h2>
<pre><code>int zmq_atomic_counter_value (void *counter);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>zmq_atomic_counter_value</i> function returns the value of an atomic counter created by <i>zmq_atomic_counter_new()</i>. This function uses platform specific atomic operations.</p> <h2>RETURN VALUE</h2>
<p>The <i>zmq_atomic_counter_value()</i> function returns the value of the atomic counter. If <i>counter</i> does not point to an atomic counter created by <i>zmq_atomic_counter_new()</i>, the behaviour is undefined.</p> <h2>EXAMPLE</h2>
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
<p><b>zmq_atomic_counter_new</b>(3) <b>zmq_atomic_counter_set</b>(3) <b>zmq_atomic_counter_inc</b>(3) <b>zmq_atomic_counter_dec</b>(3) <b>zmq_atomic_counter_destroy</b>(3)</p> <h2>AUTHORS</h2>
<p>This page was written by the 0MQ community. To make a change please read the 0MQ Contribution Policy at <b>http://www.zeromq.org/docs:contributing</b>.</p>
