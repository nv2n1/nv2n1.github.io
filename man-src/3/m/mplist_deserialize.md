---
title: "mplist_deserialize(3)"
name: "mplist_deserialize"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mplist_deserialize/"
description: "mplist_deserialize –"
---

<p>mplist_deserialize –</p>

 <h2>SYNOPSIS</h2>
<pre><code>MPlist * mplist_deserialize (MText * mt)</code></pre><h2>DESCRIPTION</h2>
<p>Generate a property list by deserializing an M-text. The <b>mplist_deserialize()</b> function parses M-text <b>mt</b> and returns a property list.</p>
<p>The syntax of <b>mt</b> is as follows.</p>
<p>MT ::= '(' ELEMENT * ')'</p>
<p>ELEMENT ::= SYMBOL | INTEGER | M-TEXT | PLIST</p>
<p>SYMBOL ::= ascii-character-sequence</p>
<p>INTEGER ::= '-' ? [ '0' | .. | '9' ]+ | '0x' [ '0' | .. | '9' | 'A' | .. | 'F' | 'a' | .. | 'f' ]+</p>
<p>M-TEXT ::= ''' character-sequence '''</p>
<p>Each alternatives of ELEMENT is assigned one of these keys: Msymbol, Minteger, Mtext, Mplist</p>
<p>In an ascii-character-sequence, a backslash () is used as the escape character, which means that, for instance, abc\ def produces a symbol whose name is of length seven with the fourth character being a space.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
