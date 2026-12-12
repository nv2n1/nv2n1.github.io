---
title: "stdshared_lockrelease(3)"
name: "stdshared_lockrelease"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stdshared_lockrelease/"
description: "std::shared_lock<Mutex>::release - std::shared_lock<Mutex>::release"
---

std::shared_lock&lt;Mutex&gt;::release - std::shared_lock&lt;Mutex&gt;::release

<h2>Synopsis</h2>

mutex_type* release() noexcept; <i>(since C++14)</i> 
Breaks the association of the associated mutex, if any, and *this. 
No locks are unlocked. If the *this held ownership of the associated mutex prior to the call, the caller is now responsible to unlock the mutex. 

<h2>Parameters</h2>

<i>(none)</i>

<h2>Return value</h2>

Pointer to the associated mutex or NULL if there was no associated mutex. 

<h2>Example</h2>

&nbsp;This section is incomplete 
&nbsp;Reason: no example 

<h2>See also</h2>

&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;unlocks the associated mutex 
unlock <i>(public member function)</i> 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;disassociates the associated mutex without unlocking it 
release <i>(public member function of std::unique_lock&lt;Mutex&gt;)</i> 
