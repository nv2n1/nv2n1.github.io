---
title: "CQL::Relation(3)"
name: "cql-relation"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cql-relation/"
description: "CQL::Relation – object for CQL Relations"
---

<p>CQL::Relation – object for CQL Relations</p>  <h2>DESCRIPTION</h2>
<p>CQL::Relation represents the common CQL relation operations ( =, &gt;, &lt;, any, all and exact. In addition modifiers may be applied (stem, relevant, fuzzy, phonetic). The operators are passed into the constructor as the base relation.</p> <h2>METHODS</h2> <h3><b>new()</b></h3>
<p>Creates a new CQL::Relation object with the specified base relation.</p> <h3><b>getBase()</b></h3>
<p>Returns the base relation with which the CQL::Relation object was originally created.</p> <h3><b>addModifier()</b></h3>
<p>Adds a new relation modifier to the specified CQLRelation. Typical relation modifiers include relevant, fuzzy stem and phonetic. On the whole, these modifiers have a meaningful interpretation only for the text relations.</p> <h3><b>getModifiers()</b></h3>
<p>Returns a list of modifiers associated with a CQL relation.</p> <h3><b>toCQL()</b></h3> <h3><b>toSwish()</b></h3> <h3><b>toXCQL()</b></h3> <h3><b>toLucene()</b></h3>
