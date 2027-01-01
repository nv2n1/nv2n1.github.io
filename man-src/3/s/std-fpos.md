---
title: "std::fpos(3)"
name: "std-fpos"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-fpos/"
description: "std::fpos< _StateT > – Class representing stream positions."
---

<p>std::fpos&lt; _StateT &gt; – Class representing stream positions.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;postypes.h&gt;</code></pre><h3>Public Member Functions</h3><p>fpos (const fpos &amp;)=default fpos (streamoff __off) Construct position from offset. operator streamoff () const Convert to streamoff. fpos operator+ (streamoff __off) const Add position and offset. fpos &amp; operator+= (streamoff __off) Add offset to this position. streamoff operator- (const fpos &amp;__other) const Subtract position to return offset. fpos operator- (streamoff __off) const Subtract offset from position. fpos &amp; operator-= (streamoff __off) Subtract offset from this position. fpos &amp; operator= (const fpos &amp;)=default _StateT state () const Return the last set value of st. void state (_StateT __st) Remember the value of st.</p><h2>Detailed Description</h2> <h3>template&lt;typename _StateT&gt;</h3>
<p>class std::fpos&lt; _StateT &gt;&quot;Class representing stream positions.</p>
<p>The standard places no requirements upon the template parameter StateT. In this implementation StateT must be DefaultConstructible, CopyConstructible and Assignable. The standard only requires that fpos should contain a member of type StateT. In this implementation it also contains an offset stored as a signed integer.</p>

<p><b>Parameters</b></p>
<p><i>StateT</i> Type passed to and returned from state().</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>template&lt;typename _StateT&gt; <b>std::fpos</b>&lt; _StateT &gt;::fpos (<b>streamoff</b> __off) [inline]</h3>
<p>Construct position from offset.</p> <h2>Member Function Documentation</h2> <h3>template&lt;typename _StateT&gt; <b>std::fpos</b>&lt; _StateT &gt;::operator <b>streamoff</b> () const [inline]</h3>
<p>Convert to streamoff.</p> <h3>template&lt;typename _StateT&gt; fpos <b>std::fpos</b>&lt; _StateT &gt;::operator+ (<b>streamoff</b> __off) const [inline]</h3>
<p>Add position and offset.</p> <h3>template&lt;typename _StateT&gt; fpos &amp; <b>std::fpos</b>&lt; _StateT &gt;::operator+= (<b>streamoff</b> __off) [inline]</h3>
<p>Add offset to this position.</p> <h3>template&lt;typename _StateT&gt; <b>streamoff</b> <b>std::fpos</b>&lt; _StateT &gt;::operator- (const fpos&lt; _StateT &gt; &amp; __other) const [inline]</h3>
<p>Subtract position to return offset.</p> <h3>template&lt;typename _StateT&gt; fpos <b>std::fpos</b>&lt; _StateT &gt;::operator- (<b>streamoff</b> __off) const [inline]</h3>
<p>Subtract offset from position.</p> <h3>template&lt;typename _StateT&gt; fpos &amp; <b>std::fpos</b>&lt; _StateT &gt;::operator-= (<b>streamoff</b> __off) [inline]</h3>
<p>Subtract offset from this position.</p> <h3>template&lt;typename _StateT&gt; _StateT <b>std::fpos</b>&lt; _StateT &gt;::state () const [inline]</h3>
<p>Return the last set value of <i>st</i>.</p> <h3>template&lt;typename _StateT&gt; void <b>std::fpos</b>&lt; _StateT &gt;::state (_StateT __st) [inline]</h3>
<p>Remember the value of <i>st</i>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
