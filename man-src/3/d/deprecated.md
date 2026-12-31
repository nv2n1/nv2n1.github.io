---

title: "deprecated(3)"
name: "deprecated"
section: "3"
letter: "d"
url: "/docs/linux/man/3-deprecated/"
description: "deprecated – Deprecated List"
---

<p>deprecated – Deprecated List</p>

<dl> 
<dt><b>Global </b><b>cbi</b><b> (port, bit)</b></dt> 
 
 
 
<dt><b>Global </b><b>enable_external_int</b><b> (mask)</b></dt> 
 
 
 
<dt><b>Global </b><b>inb</b><b> (port)</b></dt> 
 
 
 
<dt><b>Global </b><b>inp</b><b> (port)</b></dt> 
 
 
 
<dt><b>Global </b><b>INTERRUPT</b><b> (signame)</b></dt> 
 
 
 
<dt><b>Global </b><b>ISR_ALIAS</b><b> (vector, target_vector)</b></dt> 
 
 
<dd>For new code, the use of <b>ISR(..., ISR_ALIASOF(...))</b> is recommended.  </dd> 
<dt><b>Global </b><b>outb</b><b> (port, val)</b></dt> 
 
 
 
<dt><b>Global </b><b>outp</b><b> (val, port)</b></dt> 
 
 
 
<dt><b>Global </b><b>sbi</b><b> (port, bit)</b></dt> 
 
 
 
<dt><b>Global </b><b>SIGNAL</b><b> (vector)</b></dt> 
 
 
<dd>Do not use <b>SIGNAL()</b> in new code. Use <b>ISR()</b> instead.  </dd> 
<dt><b>Global </b><b>timer_enable_int</b><b> (unsigned char ints)</b></dt> 
 
 

</dl>
