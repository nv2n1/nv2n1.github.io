---
title: "CQL::ModifierSet(3)"
name: "cql-modifierset"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cql-modifierset/"
description: "CQL::ModifierSet – represents a base string and modifier strings"
---

<p>CQL::ModifierSet – represents a base string and modifier strings</p>  <h2>DESCRIPTION</h2>
<p>This class is used as a delegate by both CQLRelation and CQLProxNode - two functionally very separate classes that happen to require similar data structures and functionality.</p>
<p>A ModifierSet consists of a ``base'' string together with a set of zero or more type=value pairs, where both type and value are strings. Types may be null, values may not.</p> <h2>METHODS</h2> <h3><b>new()</b></h3>
<p>Creates a new modifier set with the specified base.</p> <h3><b>getBase()</b></h3>
<p>Returns the base string with which the modifier set was created.</p> <h3><b>addModifier()</b></h3>
<p>Adds a modifier of the specified type and value to a modifier set.</p> <h3><b>modifier()</b></h3>
<p>Returns a modifier with a given type, or null if a modifier of that type isn't present.</p> <h3><b>getModifiers()</b></h3>
<p>Returns a list of modifiers each represented by a 2 element array ref.</p> <h3><b>toCQL()</b></h3> <h3><b>toSwish()</b></h3> <h3><b>toXCQL()</b></h3>
