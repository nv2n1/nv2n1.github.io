---
title: "Template::Grammar(3)"
name: "template-grammar"
section: "3"
letter: "t"
url: "/docs/linux/man/3-template-grammar/"
description: "Template::Grammar – Parser state/rule tables for the TT grammar"
---

<p>Template::Grammar – Parser state/rule tables for the TT grammar</p> <h2>SYNOPSIS</h2>
<pre><code>    # no user serviceable parts inside</code></pre><h2>DESCRIPTION</h2>
<p>This module defines the state and rule tables that the Template::Parser module uses to parse templates. It is generated from a YACC-like grammar using the &quot;Parse::Yapp&quot; module. The <i>parser</i> sub-directory of the Template Toolkit source distribution contains the grammar and other files required to generate this module.</p>
<p>But you don't need to worry about any of that unless you're planning to modify the Template Toolkit language.</p> <h2>AUTHOR</h2>
<p>Andy Wardley &lt;abw@wardley.org&gt;</p>
<p>&lt;http://wardley.org/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1996-2022 Andy Wardley. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Template::Parser</p>
