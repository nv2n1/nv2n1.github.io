---
title: "stdunordered_set(3)"
name: "stdunordered_set"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stdunordered_set/"
description: "std::unordered_set<Key,Hash,KeyEqual,Allocator>::~unordered_set - std::unordered_set<Key,Hash,KeyEqual,Allocator>::~unordered_set"
---

std::unordered_set&lt;Key,Hash,KeyEqual,Allocator&gt;::~unordered_set - std::unordered_set&lt;Key,Hash,KeyEqual,Allocator&gt;::~unordered_set

<h2>Synopsis</h2>

~unordered_set(); <i>(since C++11)</i> 
Destructs the container. The destructors of the elements are called and the used storage is deallocated. Note, that if the elements are pointers, the pointed-to objects are not destroyed. 

<h2>Complexity</h2>

Linear in the size of the container.
