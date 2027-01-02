---
title: "MDOM::Token(3)"
name: "mdom-token"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mdom-token/"
description: "MDOM::Token – A single token of Makefile source code"
---

<p>MDOM::Token – A single token of Makefile source code</p> <h2>INHERITANCE</h2>
<pre>  MDOM::Token
  isa MDOM::Element
</pre> <h2>DESCRIPTION</h2>
<p>&quot;MDOM::Token&quot; is the abstract base class for all Tokens. In MDOM terms, a &quot;Token&quot; is a MDOM::Element that directly represents bytes of source code.</p>
<p>The implementation and POD are borrowed directly from PPI::Token.</p> <h2>METHODS</h2> <h3>set_class</h3>
<p>Set a specific class for a token.</p> <h3>set_content $string</h3>
<p>The &quot;set_content&quot; method allows one to set/change the string that the &quot;MDOM::Token&quot; object represents.</p>
<p>Returns the string you set the Token to</p> <h3>add_content $string</h3>
<p>The &quot;add_content&quot; method allows you to add additional bytes of code to the end of the Token.</p>
<p>Returns the new full string after the bytes have been added.</p> <h3>length</h3>
<p>The &quot;length&quot; method returns the length of the string in a Token.</p> <h3>source</h3>
<p>Returns the makefile source for the current token</p>
