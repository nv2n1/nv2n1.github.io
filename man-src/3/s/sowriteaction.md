---
title: "SoWriteAction(3)"
name: "sowriteaction"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sowriteaction/"
description: "SoWriteAction – Writes a scene graph to a file"
---

<p>SoWriteAction – Writes a scene graph to a file</p> <h2>INHERITS FROM</h2>
<p>SoAction &gt; SoWriteAction</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/actions/SoWriteAction.h&gt;</code></pre><p>Methods from class SoWriteAction:</p><p>SoWriteAction() SoWriteAction(SoOutput *out) SoOutput * getOutput() const</p><p>Methods from class SoAction:</p><pre><code>virtual void apply(SoNode *node)
virtual void apply(SoPath *path)
virtual void apply(const SoPathList &amp;pathList, SbBool obeysRules = FALSE)
static SoType getClassTypeId()
virtual SoType getTypeId()
virtual SbBool isOfType(SoType type)
virtual void invalidateState()</code></pre><h2>DESCRIPTION</h2>
<p>This class is used for writing scene graphs to files. It contains an <b>SoOutput</b> instance that by default writes to the standard output. Methods on the <b>SoOutput</b> can be called to specify what file or memory buffer to write to.</p> <h2>METHODS</h2><p><b>	</b><b></b><b>SoWriteAction</b><b>()</b> <br/> <br/> Constructor.</p>
<p> <br/> <br/> <b>	</b><b></b><b>SoWriteAction</b><b>(SoOutput *out)</b> <br/> <br/> Constructor that takes an <b>SoOutput</b> to use for output.</p>
<p> <br/> <br/> <b>SoOutput *	</b><b></b><b>getOutput</b><b>() const</b> <br/> <br/> Returns pointer to <b>SoOutput</b> instance in action.</p>
 <h2>SEE ALSO</h2>
<p><b>SoOutput</b></p>
