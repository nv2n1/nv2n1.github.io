---
title: "IsoSpec_DirtyAllocator(3)"
name: "isospec_dirtyallocator"
section: "3"
letter: "i"
url: "/docs/linux/man/3-isospec_dirtyallocator/"
description: "IsoSpec::DirtyAllocator"
---

<p>IsoSpec::DirtyAllocator</p> <h2>SYNOPSIS</h2>
<h3>Public Member Functions</h3><pre><code>DirtyAllocator (const int dim, const int tabSize=10000)
DirtyAllocator (const DirtyAllocator &amp;other)=delete
DirtyAllocator &amp; operator= (const DirtyAllocator &amp;other)=delete
void shiftTables ()
void * newConf ()</code></pre><h2>Detailed Description</h2>
<p>Definition at line <b>25</b> of file <b>dirtyAllocator.h</b>.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>IsoSpec::DirtyAllocator::DirtyAllocator (const int dim, const int tabSize = 10000) [explicit]</h3>
<p>Definition at line <b>24</b> of file <b>dirtyAllocator.cpp</b>.</p> <h3>IsoSpec::DirtyAllocator::~DirtyAllocator ()</h3>
<p>Definition at line <b>40</b> of file <b>dirtyAllocator.cpp</b>.</p> <h2>Member Function Documentation</h2> <h3>void * IsoSpec::DirtyAllocator::newConf () [inline]</h3>
<p>Definition at line <b>44</b> of file <b>dirtyAllocator.h</b>.</p> <h3>void IsoSpec::DirtyAllocator::shiftTables ()</h3>
<p>Definition at line <b>46</b> of file <b>dirtyAllocator.cpp</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for IsoSpec from the source code.</p>
