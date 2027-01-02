---
title: "SoSFTrigger(3)"
name: "sosftrigger"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sosftrigger/"
description: "SoSFTrigger – field used to trigger engines or connection networks"
---

<p>SoSFTrigger – field used to trigger engines or connection networks</p> <h2>INHERITS FROM</h2>
<p>SoField &gt; SoSField &gt; SoSFTrigger</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/fields/SoSFTrigger.h&gt;</code></pre><p>Methods from class SoSFTrigger:</p><p>void setValue() void getValue() int operator ==(const SoSFTrigger &amp;t) const int operator !=(const SoSFTrigger &amp;t) const</p><p>Methods from class SoSField:</p><pre><code>static SoType getClassTypeId()</code></pre><p>Methods from class SoField:</p><p>void setIgnored(SbBool ignore) SbBool isIgnored() const SbBool isDefault() const virtual SoType getTypeId() const virtual SbBool isOfType(SoType type) const SbBool set(const char *valueString) void get(SbString &amp;valueString) void touch() SbBool connectFrom(SoField *fromField) SbBool connectFrom(SoEngineOutput *fromEngine) void disconnect() SbBool isConnected() const SbBool isConnectedFromField() const SbBool getConnectedField(SoField *&amp;writingField) const SbBool isConnectedFromEngine() const SbBool getConnectedEngine(SoEngineOutput *&amp;engineOutput) const void enableConnection(SbBool flag) SbBool isConnectionEnabled() const int getForwardConnections(SoFieldList &amp;list) const SoFieldContainer * getContainer() const</p><h2>DESCRIPTION</h2>
<p>This class can be used to start or to synchronize a network of field connections. It is the &quot;null&quot; field — a field with no values. It is typically used as the &quot;start button&quot; for engines that change over time.</p>
<p>Triggers can be connected from any other type of field, and will notify any engines or nodes they are part of (or any other triggers they are connected to) whenever the value of the field is set (even if it is set to its current value) or the field is <b>touch()</b>'ed.</p>
<p>Since they have no value, <b>SoSFTriggers</b> are not written to file. A node or engine containing an <b>SoSFTrigger</b> field will write only the field's name.</p> <h2>METHODS</h2><p><b>void	</b><b></b><b>setValue</b><b>()</b> <br/> <br/> Starts the notification process; this is equivalent to calling <b>touch()</b>.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>getValue</b><b>()</b> <br/> <br/> Forces any connected engines or fields to evaluate themselves.</p>
<p> <br/> <br/> <b>int	</b><b></b><b>operator ==</b><b>(const SoSFTrigger &amp;t) const</b> <br/> <br/> <b>int	</b><b></b><b>operator !=</b><b>(const SoSFTrigger &amp;t) const</b> <br/> <br/> All trigger fields are equal; these methods always return TRUE and FALSE, respectively.</p>
 <h2>SEE ALSO</h2>
<p><b>SoSFBool, SoMFBool</b></p>
