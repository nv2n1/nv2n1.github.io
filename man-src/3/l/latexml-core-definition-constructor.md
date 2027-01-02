---
title: "LaTeXML::Core::Definition::Constructor(3)"
name: "latexml-core-definition-constructor"
section: "3"
letter: "l"
url: "/docs/linux/man/3-latexml-core-definition-constructor/"
description: "\"LaTeXML::Core::Definition::Constructor\" – Control sequence definitions."
---

<p>&quot;LaTeXML::Core::Definition::Constructor&quot; – Control sequence definitions.</p> <h2>DESCRIPTION</h2>
<p>This class represents control sequences that contribute arbitrary XML fragments to the document tree. During digestion, a &quot;LaTeXML::Core::Definition::Constuctor&quot; records the arguments used in the invocation to produce a LaTeXML::Core::Whatsit. The resulting LaTeXML::Core::Whatsit (usually) generates an XML document fragment when absorbed by an instance of LaTeXML::Core::Document. Additionally, a &quot;LaTeXML::Core::Definition::Constructor&quot; may have beforeDigest and afterDigest daemons defined which are executed for side effect, or for adding additional boxes to the output.</p>
<p>It extends LaTeXML::Core::Definition.</p>
<p>More documentation needed, but see LaTeXML::Package for the main user access to these.</p> <h3>More about Constructors</h3>
<p>A constructor has as it's &quot;replacement&quot; a subroutine or a string pattern representing the XML fragment it should generate. In the case of a string pattern, the pattern is compiled into a subroutine on first usage by the internal class &quot;LaTeXML::Core::Definition::ConstructorCompiler&quot;. Like primitives, constructors may have &quot;beforeDigest&quot; and &quot;afterDigest&quot;.</p> <h2>AUTHOR</h2>
<p>Bruce Miller &lt;bruce.miller@nist.gov&gt;</p> <h2>COPYRIGHT</h2>
<p>Public domain software, produced as part of work done by the United States Government &amp; not subject to copyright in the US.</p>
