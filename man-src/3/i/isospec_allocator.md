---
title: "IsoSpec_Allocator(3)"
name: "isospec_allocator"
section: "3"
letter: "i"
url: "/docs/linux/man/3-isospec_allocator/"
description: "IsoSpec::Allocator< T >"
---

<p>IsoSpec::Allocator&lt; T &gt;</p> <h2>SYNOPSIS</h2>
<h3>Public Member Functions</h3><pre><code>Allocator (const int dim, const int tabSize=10000)
Allocator (const Allocator &amp;other)=delete
Allocator &amp; operator= (const Allocator &amp;other)=delete
void shiftTables ()
T * newConf ()
T * makeCopy (const T *conf)</code></pre><h2>Detailed Description</h2> <h3>template&lt;typename T&gt;</h3>
<p>class IsoSpec::Allocator&lt; T &gt;&quot;</p>
<p>Definition at line <b>33</b> of file <b>allocator.h</b>.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>template&lt;typename T&gt; <b>IsoSpec::Allocator</b>&lt; T &gt;::Allocator (const int dim, const int tabSize = 10000) [explicit]</h3>
<p>Definition at line <b>24</b> of file <b>allocator.cpp</b>.</p> <h3>template&lt;typename T&gt; <b>IsoSpec::Allocator</b>&lt; T &gt;::~Allocator ()</h3>
<p>Definition at line <b>28</b> of file <b>allocator.cpp</b>.</p> <h2>Member Function Documentation</h2> <h3>template&lt;typename T&gt; T * <b>IsoSpec::Allocator</b>&lt; T &gt;::makeCopy (const T * conf) [inline]</h3>
<p>Definition at line <b>60</b> of file <b>allocator.h</b>.</p> <h3>template&lt;typename T&gt; T * <b>IsoSpec::Allocator</b>&lt; T &gt;::newConf () [inline]</h3>
<p>Definition at line <b>50</b> of file <b>allocator.h</b>.</p> <h3>template&lt;typename T&gt; void <b>IsoSpec::Allocator</b>&lt; T &gt;::shiftTables ()</h3>
<p>Definition at line <b>42</b> of file <b>allocator.cpp</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for IsoSpec from the source code.</p>
