---
title: "stdatomic_flag_clearstdatomic_flag_clear_explicit(3)"
name: "stdatomic_flag_clearstdatomic_flag_clear_explicit"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stdatomic_flag_clearstdatomic_flag_clear_explicit/"
description: "std::atomic_flag_clear,std::atomic_flag_clear_explicit - std::atomic_flag_clear,std::atomic_flag_clear_explicit"
---

std::atomic_flag_clear,std::atomic_flag_clear_explicit - std::atomic_flag_clear,std::atomic_flag_clear_explicit

<h2>Synopsis</h2>

<pre><code>Defined in header&lt;atomic&gt;
    void atomic_flag_clear(volatile std::atomic_flag *p) noexcept;
void atomic_flag_clear(std::atomic_flag *p) noexcept;
void atomic_flag_clear_explicit(volatile std::atomic_flag *p, (1)(since C++ 11)
                                                                  std::memory_order order) noexcept;
(2)(since C++ 11)
    void atomic_flag_clear_explicit(std::atomic_flag *p,
                                    std::memory_order order) noexcept;</code></pre> 
Atomically changes the state of a std::atomic_flag pointed to by p to clear (false). 

<h2>Parameters</h2>

p - pointer to std::atomic_flag to access 
order - the memory synchronization ordering for this operation: only std::memory_order_relaxed, std::memory_order_release, or std::memory_order_seq_cst are permitted.

<h2>Return value</h2>

none. 

<h2>Possible implementation</h2>

<h2>First version</h2>

&nbsp;&nbsp;void atomic_flag_clear(volatile std::atomic_flag* p) 
&nbsp;&nbsp;{ 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;p-&gt;clear(); 
&nbsp;&nbsp;}

<h2>Second version</h2>

&nbsp;&nbsp;void atomic_flag_clear(std::atomic_flag* p) 
&nbsp;&nbsp;{ 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;p-&gt;clear(); 
&nbsp;&nbsp;} 

 
Third version 

 
&nbsp;&nbsp;void atomic_flag_clear_explicit(volatile std::atomic_flag* p, 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;std::memory_order order) 
&nbsp;&nbsp;{ 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;p-&gt;clear(order); 
&nbsp;&nbsp;} 

 
Fourth version 

 
&nbsp;&nbsp;void atomic_flag_clear_explicit(std::atomic_flag* p, 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;std::memory_order order) 
&nbsp;&nbsp;{ 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;p-&gt;clear(order); 
&nbsp;&nbsp;}

<h2>See also</h2>

atomic_flag the lock-free boolean atomic type 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<i>(class)</i> 
<i>(C++11)</i> 
atomic_flag_test_and_set 
atomic_flag_test_and_set_explicit atomically sets the flag to true and returns its previous value 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<i>(function)</i> 
<i>(C++11)</i> 
<i>(C++11)</i> 
memory_order defines memory ordering constraints for the given atomic operation 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<i>(enum)</i> 
<i>(C++11)</i> 
