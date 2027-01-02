---
title: "SVG::Extension(3)"
name: "svg-extension"
section: "3"
letter: "s"
url: "/docs/linux/man/3-svg-extension/"
description: "SVG::Extension – additional methods"
---

<p>SVG::Extension – additional methods</p> <h3>extension</h3>
<p>return the element object</p> <h3>element_decl</h3>
<p>generate an element declaration in the DTD</p> <h3>attribute_decl</h3>
<p>return generate an attribute list for an element</p> <h3>attlist_decl</h3> <h3>notation_decl(%attrs)</h3>
<p>return an extension object of type NOTATION</p> <h3>entity_decl(%attrs)</h3>
<p>return an extension object of type 'ENTITY'</p> <h3>xmilfy</h3> <h3>render</h3>
<p>alias for xmlify</p> <h3>to_xml</h3>
<p>alias for xmlify</p> <h3>serialise</h3>
<p>alias for xmlify</p> <h3>serialise</h3>
<p>alias for xmlify</p> <h3>getDeclName</h3>
<p>Simply an alias for the general method for SVG::Extension objects</p> <h3>getExtensionName</h3>
<p>alias to getDeclName</p> <h3>getDeclNames</h3>
<p>return list of existing decl types by extracting it from the overall list of existing element types</p>
<p>sub getDeclNames {</p> <h3>getExtensionNames</h3>
<p>alias to getDeclNames</p>
