---
title: "SoMFULong(3)"
name: "somfulong"
section: "3"
letter: "s"
url: "/docs/linux/man/3-somfulong/"
description: "SoMFULong – synonym for SoMFUInt32"
---

<p>SoMFULong – synonym for SoMFUInt32</p> <h2>INHERITS FROM</h2>
<p>SoField &gt; SoMField &gt; SoMFULong</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/fields/SoMFUInt32.h&gt;</code></pre><p>Methods from class SoMField:</p><pre><code>int getNum() const
void setNum(int num)
virtual void deleteValues(int start, int num = -1)
virtual void insertSpace(int start, int num)
SbBool set1(int index, const char *valueString)
void get1(int index, SbString &amp;valueString)
static SoType getClassTypeId()</code></pre><p>Methods from class SoField:</p><p>void setIgnored(SbBool ignore) SbBool isIgnored() const SbBool isDefault() const virtual SoType getTypeId() const virtual SbBool isOfType(SoType type) const SbBool set(const char *valueString) void get(SbString &amp;valueString) int operator ==(const SoField &amp;f) const int operator !=(const SoField &amp;f) const void touch() SbBool connectFrom(SoField *fromField) SbBool connectFrom(SoEngineOutput *fromEngine) void disconnect() SbBool isConnected() const SbBool isConnectedFromField() const SbBool getConnectedField(SoField *&amp;writingField) const SbBool isConnectedFromEngine() const SbBool getConnectedEngine(SoEngineOutput *&amp;engineOutput) const void enableConnection(SbBool flag) SbBool isConnectionEnabled() const int getForwardConnections(SoFieldList &amp;list) const SoFieldContainer * getContainer() const</p><h2>DESCRIPTION</h2>
<p>This class is obsolete, and is provided for backwards compatibility only. You should use the new SoMFUInt32 class instead. If you compile your code -DIV_STRICT, #including the SoMFULong.h header file will cause a compile-time error.</p>
