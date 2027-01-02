---
title: "Devel::Declare::Parser::Method(3)"
name: "devel-declare-parser-method"
section: "3"
letter: "d"
url: "/docs/linux/man/3-devel-declare-parser-method/"
description: "Devel::Declare::Parser::Method – Parser that shifts $self automatically in codeblocks."
---

<p>Devel::Declare::Parser::Method – Parser that shifts $self automatically in codeblocks.</p> <h2>DESCRIPTION</h2>
<p>This parser can be used to define a function that takes a single name, and a single codeblock. This is just like the 'sub' keyword. The name can be either a bareword, or a quoted string.</p> <h2>EXTRAS WHEN USING THE KEYWORD</h2>
<p>Codeblocks defined when using the keyword will have '$self' shifted off automatically.</p> <h2>AUTHORS</h2>
<p>Chad Granum exodist7@gmail.com</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010 Chad Granum</p>
<p>Devel-Declare-Parser is free software; Standard perl licence.</p>
<p>Devel-Declare-Parser is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the license for more details.</p>
