---
title: "PPIx::DocumentName::Result(3)"
name: "ppix-documentname-result"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppix-documentname-result/"
description: "PPIx::DocumentName::Result – Full result set for PPIx::DocumentName"
---

<p>PPIx::DocumentName::Result – Full result set for PPIx::DocumentName</p> <h2>VERSION</h2>
<p>version 1.01</p> <h2>SYNOPSIS</h2>
<pre><code> use PPIx::DocumentName 1.00 -api =&gt; 1;
 my $result = PPIx::DocumentName-&gt;extract( $ppi_document );
 
 # say the "name" of the document
 say $result-&gt;name;
 
 # the result object can also be stringified into the name found:
 say "$result";
 
 # get the full PPI::Document object for the entire document
 my $ppi = $result-&gt;document;
 
 # get the node where we found the name
 # (usually a PPI::Statement::Package or PPI::Token::Comment)
 my $node = $result-&gt;node;
 
 # get the location where we found the name
 my $location = $result-&gt;node-&gt;location;</code></pre><h2>DESCRIPTION</h2>
<p>This class represents the results from PPIx::DocumentName when running under its new &quot;-api =&gt; 1&quot; API.</p> <h2>METHODS</h2> <h3>name</h3>
<pre> my $name = $result-&gt;name;
</pre>
<p>Returns the name that was found in the document.</p> <h3>to_string</h3>
<pre> my $str = $result-&gt;to_string;
 my $str = &quot;$result&quot;;
</pre>
<p>Convert this object to a string. This is the same as the &quot;name&quot; method. This method will also be invoked if stringified inside a double quoted string.</p> <h3>document</h3>
<pre> my $ppi = $result-&gt;document;
</pre>
<p>Returns the PPI::Document of the document.</p> <h3>node</h3>
<pre> my $node = $result-&gt;node;
</pre>
<p>Returns the PPI::Node where the name was found. This will usually be either PPI::Statement::Package or PPI::Token::Comment, although other types could be used in the future.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>PPIx::DocumentName</dt> 
<dd>Main module that generates objects of this class.</dd>
</dl> <h2>CAVEATS</h2>
<p>For &quot;node&quot; to be useful, the &quot;document&quot; object needs to remain in scope, this is the main reason the result object keeps it around, so if you want to use the &quot;node&quot; to get the location information, make sure that you do not throw away the result object.</p>
<p>Bad:</p>

<pre> my $node = PPIx::DocumentName-&gt;extract( $ppi_document )-&gt;node;
 my $location = $node-&gt;location;  # undef
</pre>
<p>Fine:</p>

<pre> my $result = PPIx::DocumentName-&gt;extract( $ppi_document );
 my $node = $result-&gt;node;
 my $location = $node-&gt;location;  # ok
</pre> <h2>AUTHORS</h2>
<ul> <li>Kent Fredric &lt;kentnl@cpan.org&gt;</li> <li>Graham Ollis &lt;plicease@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2015-2021 by Kent Fredric &lt;kentfredric@gmail.com&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
