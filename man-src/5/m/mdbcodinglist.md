---
title: "mdbCodingList(5)"
name: "mdbcodinglist"
section: "5"
letter: "m"
url: "/docs/linux/man/5-mdbcodinglist/"
description: "mdbCodingList – List of coding system definitions"
---

<p>mdbCodingList – List of coding system definitions</p>
 <h2>DESCRIPTION</h2>
<p>The m17n library loads a list of coding system definitions from the m17n database by the tags &lt;coding-list&gt; at initialization time. The data is loaded as a plist of this format.</p>

<pre>CODING-LIST ::= DEFINITION *
DEFINITION ::= '(' NAME ( KEY VALUE ) * ')'
NAME ::= SYMBOL
KEY ::= SYMBOL
VALUE ::= SYMBOL | INTEGER | MTEXT | PLIST</pre>
<p>NAME is a name of a coding system to define.</p>
<p>KEY and VALUE pair is a property given to the function mconv_define_coding() as the second argument.</p> <h2>SEE ALSO</h2>
<p><b>mdbGeneral(5)</b>, mconv_define_coding()</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
