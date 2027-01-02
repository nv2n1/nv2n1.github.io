---
title: "SoSFEnum(3)"
name: "sosfenum"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sosfenum/"
description: "SoSFEnum – field containing an enumerated value"
---

<p>SoSFEnum – field containing an enumerated value</p> <h2>INHERITS FROM</h2>
<p>SoField &gt; SoSField &gt; SoSFEnum</p> <h2>SYNOPSIS</h2>
<p>Methods from class SoSFEnum:</p><p>void setValue(const SbName &amp;name) static SoType getClassTypeId() virtual void getTypeId() const int getValue() const int operator =(int newValue) void setValue(int newValue) int operator ==(const SoSFEnum &amp;f) const int operator !=(const SoSFEnum &amp;f) const</p><p>Methods from class SoField:</p><p>void setIgnored(SbBool ignore) SbBool isIgnored() const SbBool isDefault() const virtual SbBool isOfType(SoType type) const SbBool set(const char *valueString) void get(SbString &amp;valueString) void touch() SbBool connectFrom(SoField *fromField) SbBool connectFrom(SoEngineOutput *fromEngine) void disconnect() SbBool isConnected() const SbBool isConnectedFromField() const SbBool getConnectedField(SoField *&amp;writingField) const SbBool isConnectedFromEngine() const SbBool getConnectedEngine(SoEngineOutput *&amp;engineOutput) const void enableConnection(SbBool flag) SbBool isConnectionEnabled() const int getForwardConnections(SoFieldList &amp;list) const SoFieldContainer * getContainer() const</p><h2>DESCRIPTION</h2>
<p>A single-value field that contains an enumerated type value, stored as an integer. Nodes that use this field class define mnemonic names for the values. These names should be used when setting or testing the values of the field, even though the values are treated as integers in the methods.</p>
<p><b>SoSFEnums</b> are written to file as a mnemonic enumerated type name. The name differs among uses of this field in various node or engine classes. See the man pages for specific nodes or engines for the names (e.g. <b>SoDrawStyle</b>).</p> <h2>METHODS</h2><p><b>void	</b><b></b><b>setValue</b><b>(const SbName &amp;name)</b> <br/> <br/> Sets this field to contain the given mnemonic name, passed in as a name or string.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> <b>virtual void	</b><b></b><b>getTypeId</b><b>() const</b> <br/> <br/> Returns the type for this class or a particular object of this class.</p>
<p> <br/> <br/> <b>int	</b><b></b><b>getValue</b><b>() const</b> <br/> <br/> Returns this field's value.</p>
<p> <br/> <br/> <b>int	</b><b></b><b>operator =</b><b>(int newValue)</b> <br/> <br/> <b>void	</b><b></b><b>setValue</b><b>(int newValue)</b> <br/> <br/> Sets this field to <b>newValue</b>.</p>
<p> <br/> <br/> <b>int	</b><b></b><b>operator ==</b><b>(const SoSFEnum &amp;f) const</b> <br/> <br/> <b>int	</b><b></b><b>operator !=</b><b>(const SoSFEnum &amp;f) const</b> <br/> <br/> Returns TRUE if <b>f</b> is of the same type and has the same value as this field.</p>
 <h2>SEE ALSO</h2>
<p><b>SoField, SoSField, SoMFEnum</b></p>
