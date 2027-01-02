---
title: "SessionListElement(3)"
name: "sessionlistelement"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sessionlistelement/"
description: "SessionListElement – Class for tracking session status."
---

<p>SessionListElement – Class for tracking session status.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pool.h&gt;</code></pre><h3>Public Member Functions</h3><pre><code>SessionListElement (RTPSessionBaseRTPSessionBase *e)
void clear ()
bool isCleared ()
RTPSessionBaseRTPSessionBase * get ()</code></pre><h2>Detailed Description</h2>
<p>Class for tracking session status.</p>
<p>Session pools arrange sessions in lists of <b>SessionListElement</b> objects.</p>

<p><b>Author</b></p>
<p>Jorgen Terner</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>SessionListElement::SessionListElement (<b>RTPSessionBase</b><b>RTPSessionBase</b> * e) [inline]</h3> <h2>Member Function Documentation</h2> <h3>void SessionListElement::clear () [inline]</h3> <h3><b>RTPSessionBase</b><b>RTPSessionBase</b> * SessionListElement::get () [inline]</h3> <h3>bool SessionListElement::isCleared () [inline]</h3> <h2>Author</h2>
<p>Generated automatically by Doxygen for ccRTP from the source code.</p>
