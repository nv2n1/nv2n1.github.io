---
title: "SoType(3)"
name: "sotype"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sotype/"
description: "SoType – stores runtime type information"
---

<p>SoType – stores runtime type information</p> <h2>INHERITS FROM</h2>
<p>SoType</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/SoType.h&gt;</code></pre><p>Methods from class SoType:</p><p>static SoType fromName(SbName name) SbName getName() const SoType getParent() const static SoType badType() SbBool isBad() const SbBool isDerivedFrom(SoType t) const static int getAllDerivedFrom(SoType type, SoTypeList &amp;list) SbBool canCreateInstance() const void * createInstance() const int operator ==(const SoType t) const int operator !=(const SoType t) const int operator &lt;(const SoType t) const</p><h2>DESCRIPTION</h2>
<p>The <b>SoType</b> class keeps track of runtime type information in Inventor. Each type is associated with a given name, so lookup is possible in either direction.</p>
<p>Many Inventor classes request a unique <b>SoType</b> when they are initialized. This type can then be used to find out the actual class of an instance when only its base class is known, or to obtain an instance of a particular class given its type or name.</p>
<p>Note that the names associated with types of Inventor classes do not contain the &quot;So&quot; prefix.</p> <h2>METHODS</h2><p><b>static SoType	</b><b></b><b>fromName</b><b>(SbName name)</b> <br/> <br/> Returns the type associated with the given name.</p>
<p> <br/> <br/> <b>SbName	</b><b></b><b>getName</b><b>() const</b> <br/> <br/> Returns the name associated with a type.</p>
<p> <br/> <br/> <b>SoType	</b><b></b><b>getParent</b><b>() const</b> <br/> <br/> Returns the type of the parent class.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>badType</b><b>()</b> <br/> <br/> Returns an always-illegal type. Useful for returning errors.</p>
<p> <br/> <br/> <b>SbBool	</b><b></b><b>isBad</b><b>() const</b> <br/> <br/> Returns TRUE if the type is a bad type.</p>
<p> <br/> <br/> <b>SbBool	</b><b></b><b>isDerivedFrom</b><b>(SoType t) const</b> <br/> <br/> Returns TRUE if the type is derived from type <b>t</b>.</p>
<p> <br/> <br/> <b>static int	</b><b></b><b>getAllDerivedFrom</b><b>(SoType type, SoTypeList &amp;list)</b> <br/> <br/> Adds all types derived from the given type to the given type list. Returns the number of types added.</p>
<p> <br/> <br/> <b>SbBool	</b><b></b><b>canCreateInstance</b><b>() const</b> <br/> <br/> Some types are able to create instances; for example, most nodes and engines (those which are not abstract classes) can be created this way. This method returns TRUE if the type supports such creation.</p>
<p> <br/> <br/> <b>void *	</b><b></b><b>createInstance</b><b>() const</b> <br/> <br/> Creates and returns a pointer to an instance of the type. Returns NULL if an instance could not be created for some reason. The pointer is returned as a generic pointer, but can be cast to the appropriate type. For example:</p>
<pre><b></b>
<b>SoCube *c = (SoCube *) SoCube::getClassTypeId().createInstance();</b>
<b></b></pre><p><br/>
<br/> is a convoluted way of creating a new instance of an <b>SoCube</b>.</p><p> <br/> <br/> <b>int	</b><b></b><b>operator ==</b><b>(const SoType t) const</b> <br/> <br/> <b>int	</b><b></b><b>operator !=</b><b>(const SoType t) const</b> <br/> <br/> Returns TRUE if this type is the same as or not the same as the given type.</p>
<p> <br/> <br/> <b>int	</b><b></b><b>operator &lt;</b><b>(const SoType t) const</b> <br/> <br/> Less-than comparison operator that can be used to sort types. This is pretty useless otherwise.</p>
 <h2>SEE ALSO</h2>
<p><b>SoAction, SoBase, SoDetail, SoError, SoEvent, SoField</b></p>
