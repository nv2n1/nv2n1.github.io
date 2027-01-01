---
title: "SoBase(3)"
name: "sobase"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sobase/"
description: "SoBase – base class for all nodes, paths, and engines"
---

<p>SoBase – base class for all nodes, paths, and engines</p> <h2>INHERITS FROM</h2>
<p>SoBase</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/misc/SoBase.h&gt;</code></pre><p>Methods from class SoBase:</p><p>void ref() void unref() const void unrefNoDelete() const void touch() static SoType getClassTypeId() virtual SoType getTypeId() const SbBool isOfType(SoType type) const virtual void setName(const SbName &amp;name) virtual SbName getName() const</p><h2>DESCRIPTION</h2>
<p>Abstract base class for Inventor node, path, and engine classes. This class handles reference counting, notification, and naming.</p> <h2>METHODS</h2><p><b>void	</b><b></b><b>ref</b><b>()</b> <br/> <br/> <b>void	</b><b></b><b>unref</b><b>() const</b> <br/> <br/> <b>void	</b><b></b><b>unrefNoDelete</b><b>() const</b> <br/> <br/> Adds and removes a reference to an instance. Instances should be referenced when they will be used outside of the routine in which they were initialized. (A typical example of this is maintaining a pointer to the root of a graph.) Whenever the reference count for an instance is decremented to 0, the instance is automatically destroyed by the database (unless <b>unrefNoDelete()</b> is used to unref it). The reference count of a node is automatically incremented when the node is added as a child of another node or when a path points to the node. Likewise, the reference count is automatically decremented when the node is removed as a child or when a path that points to the node is changed or destroyed.</p>
<p><b>unrefNoDelete()</b> should be called when it is desired to decrement the reference count, but not delete the instance if this brings the reference count to zero. This is most useful in returning an object to a zero-reference-count state, like it was when it was created by <b>new</b>.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>touch</b><b>()</b> <br/> <br/> Marks an instance as modified, simulating a change to it. This will notify auditors (parent nodes, connected engines, and so on) of a change to this object and cause attached sensors to be triggered.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
<p> <br/> <br/> <b>virtual SoType	</b><b></b><b>getTypeId</b><b>() const</b> <br/> <br/> Returns the type identifier for a specific instance.</p>
<p> <br/> <br/> <b>SbBool	</b><b></b><b>isOfType</b><b>(SoType type) const</b> <br/> <br/> Returns TRUE if this object is of the type specified in <b>type</b> or is derived from that type. Otherwise, it returns FALSE. For example,</p>
<pre>nodePtr-&gt;isOfType(SoGroup::getClassTypeId())
</pre><p><br/>
returns TRUE if <b>nodePtr</b> is an instance of <b>SoGroup</b> or one of its subclasses.</p><p> <br/> <br/> <b>virtual void	</b><b></b><b>setName</b><b>(const SbName &amp;name)</b> <br/> <br/> Sets the name of an instance. Object names are preserved when objects are written to or read from files. Object names must not begin with a digit, and must not contain spaces or control characters, single or double quote characters, backslashes, curly braces or the plus character. The <b>isBaseNameChar()</b> and <b>isBaseNameStartChar()</b> methods of <b>SbName</b> can be used to validate names input by users. This method will replace any bad charaters in the name with underscore characters, and will print out an error message if the application is using the Inventor debugging library.</p>
<p> <br/> <br/> <b>virtual SbName	</b><b></b><b>getName</b><b>() const</b> <br/> <br/> Returns the name of an instance. If the instance has not been named, an empty <b>SbName</b> is returned. Objects that are named can be looked up using the <b>getByName()</b> methods of <b>SoNode</b>, <b>SoEngine</b>, or <b>SoPath</b>.</p>
 <h2>SEE ALSO</h2>
<p><b>SoFieldContainer, SoNode, SoPath, SoEngine, SoDB</b></p>
