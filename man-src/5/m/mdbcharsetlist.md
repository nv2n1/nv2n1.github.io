---
title: "mdbCharsetList(5)"
name: "mdbcharsetlist"
section: "5"
letter: "m"
url: "/docs/linux/man/5-mdbcharsetlist/"
description: "mdbCharsetList – List of character set definitions"
---

<p>mdbCharsetList – List of character set definitions</p>
 <h2>DESCRIPTION</h2>
<p>The m17n library loads a list of charset definitions from the data of tag &lt;charset-list&gt;. The data is loaded as a plist of this format.</p>

<pre>CHARSET-LIST ::= DEFINITION *
DEFINITION ::= '(' NAME ( KEY VALUE ) * ')'
NAME ::= SYMBOL
KEY ::= SYMBOL
VALUE ::= SYMBOL | INTEGER | MTEXT | PLIST</pre>
<p>NAME is a name of a charset to define.</p>
<p>KEY and VALUE pair is a property given to the function mchar_define_charset() as an element of the second argument <b>plist</b>.</p> <h2>SEE ALSO</h2>
<p><b>mdbGeneral(5)</b>, mchar_define_charset()</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
