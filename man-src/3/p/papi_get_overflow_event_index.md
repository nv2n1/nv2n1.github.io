---
title: "papi_get_overflow_event_index(3)"
name: "papi_get_overflow_event_index"
section: "3"
letter: "p"
url: "/docs/linux/man/3-papi_get_overflow_event_index/"
description: "PAPI_get_overflow_event_index – converts an overflow vector into an array of indexes to overflowing events"
---

<p>PAPI_get_overflow_event_index – converts an overflow vector into an array of indexes to overflowing events</p>
  <h2>Detailed Description</h2>
<p><b>Parameters</b></p>
<p><i>EventSet</i> an integer handle to a PAPI event set as created by <b>PAPI_create_eventset</b>
<br/>
<i>overflow_vector</i> a vector with bits set for each counter that overflowed. This vector is passed by the system to the overflow handler routine.
<br/>
<i>*array</i> an array of indexes for events in EventSet. No more than *number indexes will be stored into the array.
<br/>
<i>*number</i> On input the variable determines the size of the array. On output the variable contains the number of indexes in the array.</p>
<p><b>Return values</b></p>
<p><i>PAPI_EINVAL</i> One or more of the arguments is invalid. This could occur if the overflow_vector is empty (zero), if the array or number pointers are NULL, if the value of number is less than one, or if the EventSet is empty.
<br/>
<i>PAPI_ENOEVST</i> The EventSet specified does not exist.</p>
<p><b>Examples</b></p> 

<pre>void handler(int EventSet, void *address, long_long overflow_vector, void *context){
int Events[4], number, i;
int total = 0, retval;
printf(&quot;Overflow #%d\n  Handler(%d) Overflow at %p! vector=%#llx\n&quot;,
total, EventSet, address, overflow_vector);
total++;
number = 4;
retval = PAPI_get_overflow_event_index(EventSet,
overflow_vector, Events, &amp;number);
if(retval == PAPI_OK)
for(i=0; i&lt;number; i++) printf(&quot;Event index[%d] = %d&quot;, i, Events[i]);}
</pre> <p><b>See also</b></p>
<p><b>PAPI_overflow</b></p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for PAPI from the source code.</p>
