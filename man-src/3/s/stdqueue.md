---
title: "stdqueue(3)"
name: "stdqueue"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stdqueue/"
description: "std::queue<T,Container>::~queue - std::queue<T,Container>::~queue"
---

std::queue&lt;T,Container&gt;::~queue - std::queue&lt;T,Container&gt;::~queue

<h2>Synopsis</h2>

<pre><code>~queue();</code></pre> 
Destructs the container adaptor. The destructors of the elements are called and the used storage is deallocated. Note, that if the elements are pointers, the pointed-to objects are not destroyed. 

<h2>Complexity</h2>

Linear in the size of the container adaptor.
