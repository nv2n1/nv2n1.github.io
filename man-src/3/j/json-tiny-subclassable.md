---
title: "JSON::Tiny::Subclassable(3)"
name: "json-tiny-subclassable"
section: "3"
letter: "j"
url: "/docs/linux/man/3-json-tiny-subclassable/"
description: "JSON::Tiny::Subclassable – subclass of JSON::Tiny which in practice is a fork"
---

<p>JSON::Tiny::Subclassable – subclass of JSON::Tiny which in practice is a fork</p> <h2>DESCRIPTION</h2>
<p>Although technically this is a subclass of JSON::Tiny, in practice it's a fork because it overrides every method, and never calls the supermethods. In fact, even though this is a subclass of JSON::Tiny, you don't need to have the latter installed to use this module.</p>
<p>The main difference between this module and its parent is that all the internal calls to private functions have been replaces with calls to private methods. This makes it easy to override particular parts of the JSON parsing/generation algorithm.</p>
<p>The other tiny added feature is to support pretty indented output.</p>
<p>This module was written to make developing JSON::MultiValueOrdered simpler, but it may be of some use for other purposes as well.</p>
<p>JSON::Tiny::Subclassable is a subclass of JSON::Tiny, which is itself a fork of Mojo::JSON. Except where noted, the methods listed below behave identically to the methods of the same names in the superclass.</p> <h3>Constructor</h3>
<dl> 
<dt>&quot;new(%attributes)&quot;</dt> 

</dl> <h3>Attributes</h3>
<dl> 
<dt>&quot;pretty&quot;</dt> 
<dd>If set to true, indents generated JSON in a pretty fashion.</dd> 
<dt>&quot;error&quot;</dt> 

</dl> <h3>Methods</h3>
<dl> 
<dt>&quot;decode($bytes)&quot;</dt> 
 
<dt>&quot;encode($ref)&quot;</dt> 
 
<dt>&quot;false&quot;</dt> 
 
<dt>&quot;true&quot;</dt> 
 
<dt>&quot;DOES($role)&quot;</dt> 
<dd>As per UNIVERSAL::&quot;DOES&quot;. Returns true for Mojo::DOM.</dd>
</dl> <h3>Functions</h3>
<dl> 
<dt>&quot;j(\@array)&quot; / &quot;j(\%hash)&quot; / &quot;j($bytes)&quot;</dt> 
<dd>Encode or decode JSON as applicable. <p>This function may be exported, but is not exported by default. You may request to import it with a different name:</p>  <pre>   use JSON::Tiny::Subclassable j =&gt; { -as =&gt; 'quick_json' };
    </pre> </dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs to &lt;http://rt.cpan.org/Dist/Display.html?Queue=JSON-MultiValueOrdered&gt;.</p> <h2>SEE ALSO</h2>
<p>JSON::Tiny, Mojo::JSON.</p> <h2>AUTHORS</h2>
<p>David J. Oswald.</p>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2012-2013 by Toby Inkster.</p>
<p>Portions copyright 2012-2013 David J. Oswald.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
