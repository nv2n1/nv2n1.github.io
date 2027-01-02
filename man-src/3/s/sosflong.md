---
title: "SoSFLong(3)"
name: "sosflong"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sosflong/"
description: "SoSFLong – synonym for SoSFInt32"
---

<p>SoSFLong – synonym for SoSFInt32</p> <h2>INHERITS FROM</h2>
<p>SoField &gt; SoSField &gt; SoSFLong</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/fields/SoSFInt32.h&gt;</code></pre><p>Methods from class SoSField:</p><pre><code>static SoType getClassTypeId()</code></pre><p>Methods from class SoField:</p><p>void setIgnored(SbBool ignore) SbBool isIgnored() const SbBool isDefault() const virtual SoType getTypeId() const virtual SbBool isOfType(SoType type) const SbBool set(const char *valueString) void get(SbString &amp;valueString) int operator ==(const SoField &amp;f) const int operator !=(const SoField &amp;f) const void touch() SbBool connectFrom(SoField *fromField) SbBool connectFrom(SoEngineOutput *fromEngine) void disconnect() SbBool isConnected() const SbBool isConnectedFromField() const SbBool getConnectedField(SoField *&amp;writingField) const SbBool isConnectedFromEngine() const SbBool getConnectedEngine(SoEngineOutput *&amp;engineOutput) const void enableConnection(SbBool flag) SbBool isConnectionEnabled() const int getForwardConnections(SoFieldList &amp;list) const SoFieldContainer * getContainer() const</p><h2>DESCRIPTION</h2>
<p>This class is obsolete, and is provided for backwards compatibility only. You should use the new SoSFInt32 class instead. If you compile your code -DIV_STRICT, #including the SoSFLong.h header file will cause a compile-time error.</p>
