---
title: "MooseX::Declare::Syntax::Keyword::Role(3)"
name: "moosex-declare-syntax-keyword-role"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-declare-syntax-keyword-role/"
description: "MooseX::Declare::Syntax::Keyword::Role – Role declarations"
---

<p>MooseX::Declare::Syntax::Keyword::Role – Role declarations</p> <h2>VERSION</h2>
<p>version 0.43</p> <h2>METHODS</h2> <h3>generate_export</h3>
<pre>  CodeRef Object-&gt;generate_export ()
</pre>
<p>Returns a closure with a call to &quot;make_anon_metaclass&quot;.</p> <h2>CONSUMES</h2>
<ul> <li>MooseX::Declare::Syntax::MooseSetup</li> <li>MooseX::Declare::Syntax::RoleApplication</li>
</ul> <h2>MODIFIED METHODS</h2> <h3>imported_moose_symbols</h3>
<pre>  List Object-&gt;imported_moose_symbols ()
</pre>
<p>Extends the existing &quot;imported_moose_symbols&quot; in MooseX::Declare::Syntax::MooseSetup with &quot;requires&quot;, &quot;extends&quot;, &quot;has&quot;, &quot;inner&quot; and &quot;super&quot;.</p> <h3>import_symbols_from</h3>
<pre>  Str Object-&gt;import_symbols_from ()
</pre>
<p>Will return Moose::Role instead of the default Moose.</p> <h3>make_anon_metaclass</h3>
<pre>  Object Object-&gt;make_anon_metaclass ()
</pre>
<p>This will return an anonymous instance of Moose::Meta::Role.</p> <h2>SEE ALSO</h2>
<ul> <li>MooseX::Declare</li> <li>MooseX::Declare::Syntax::Keyword::Class</li> <li>MooseX::Declare::Syntax::RoleApplication</li> <li>MooseX::Declare::Syntax::MooseSetup</li>
</ul> <h2>AUTHOR</h2>
<p>Florian Ragwitz &lt;rafl@debian.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2008 by Florian Ragwitz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
