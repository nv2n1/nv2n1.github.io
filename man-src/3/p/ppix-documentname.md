---
title: "PPIx::DocumentName(3)"
name: "ppix-documentname"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppix-documentname/"
description: "PPIx::DocumentName – Utility to extract a name from a PPI Document"
---

<p>PPIx::DocumentName – Utility to extract a name from a PPI Document</p> <h2>VERSION</h2>
<p>version 1.01</p> <h2>SYNOPSIS</h2>
<p>New API:</p><pre><code> use PPIx::DocumentName 1.00 -api =&gt; 1;
 my $result = PPIx::DocumentName-&gt;extract( $ppi_document );
 
 # say the "name" of the document
 say $result-&gt;name;
 
 # the result object can also be stringified into the name found:
 say "$result";
 
 # the line number, column, filename etc. where the name was found
 my $location = $result-&gt;node-&gt;location;</code></pre><p>Old API:</p><pre><code> use PPIx::DocumentName;  # assumes -api =&gt; 0
 my $name = PPIx::DocumentName-&gt;extract( $ppi_document );
 
 # say the "name" of the document
 say $name;</code></pre><h2>DESCRIPTION</h2>
<p>This module contains a few utilities for extracting a &quot;name&quot; out of an arbitrary Perl file.</p>
<p>Typically, this is the &quot;module&quot; name, in the form:</p>

<pre>  package Foo
</pre>
<p>However, it also supports extraction of an override statement in the form:</p>

<pre>  # PODNAME: OverrideName::Goes::Here
</pre>
<p>Which may be more applicable for documents that lack a &quot;package&quot; statement, or the &quot;package&quot; statement may be &quot;wrong&quot;, but they still need the document parsed under the guise of having a name ( for purposes such as POD )</p> <h2>METHODS</h2> <h3>extract</h3>
<pre> my $result = PPIx::Document-&gt;extract( $ppi_document);
</pre>
<p>This will first attempt to extract a name via the &quot;PODNAME: &quot; comment notation, and then fall back to using a &quot;package Package::Name&quot; statement.</p>
<p>$ppi_document is ideally a &quot;PPI::Document&quot;, but will be auto-up-cast if it is any of the parameters &quot;PPI::Document-&gt;new()&quot; understands.</p>
<p>The $result is the found name as a string under &quot;-api =&gt; 0&quot; and a PPIx::DocumentName::Result object under &quot;-api =&gt; 1&quot;. If the name is not found, then it will be &quot;undef&quot; (with either API). Note that PPIx::DocumentName::Result is stringified to the found name, so in many circumstances the new API can be used in the same way as the old.</p> <h3>extract_via_statement</h3>
<pre>  my $result = PPIx::DocumentName-&gt;extract_via_statement( $ppi_document );
</pre>
<p>This only extract &quot;package Package::Name&quot; statement based document names.</p>
<p>$ppi_document is ideally a &quot;PPI::Document&quot;, but will be auto-up-cast if it is any of the parameters &quot;PPI::Document-&gt;new()&quot; understands.</p>
<p>The $result is the found name as a string under &quot;-api =&gt; 0&quot; and a PPIx::DocumentName::Result object under &quot;-api =&gt; 1&quot;. If the name is not found, then it will be &quot;undef&quot; (with either API).</p> <h3>extract_via_comment</h3>
<pre>  my $result = PPIx::DocumentName-&gt;extract_via_comment( $ppi_document );
</pre>
<p>This will only extract &quot;PODNAME: &quot; comment based document names.</p>
<p>$ppi_document is ideally a &quot;PPI::Document&quot;, but will be auto-up-cast if it is any of the parameters &quot;PPI::Document-&gt;new()&quot; understands.</p>
<p>The $result is the found name as a string under &quot;-api =&gt; 0&quot; and a PPIx::DocumentName::Result object under &quot;-api =&gt; 1&quot;. If the name is not found, then it will be &quot;undef&quot; (with either API).</p> <h2>CAVEATS</h2>
<p>The newer API (&quot;-api =&gt; 1&quot;) is packaged scoped in Perl 5.6 and 5.8. In newer Perls the API is block scoped as it should be. Because this can cause bugs if you are using an older version of Perl this module will complain loudly if you are using an older Perl with the newer API. If you don't like the warning, then either use the old API or upgrade to Perl 5.10+.</p>
<p>Under the older API (&quot;-api =&gt; 0&quot;; the default), &quot;extract_via_statement&quot;, unlike the other methods in this module, returns empty list instead of undef when it does find a name. When using the newer API (&quot;-api =&gt; 1&quot;), calls are consistent in scalar and list context. New code should therefore use the newer API.</p> <h2>ALTERNATIVE NAMES</h2>
<p>Other things I could have called this</p>
<ul> <li>&quot;PPIx::PodName&quot; - But it isn't, because it doesn't extract from &quot;POD&quot;, only returns data that may be useful <b>FOR</b> &quot;POD&quot;</li> <li>&quot;PPIx::ModuleName&quot; - But it kinda isn't either, because its more generic than that and is tailored to extracting &quot;a name&quot; out of any PPI Document, and they're <i>NOT</i> all modules.</li>
</ul> <h2>SEE ALSO</h2>
<p>Modules that are perceptibly similar to this ones tasks ( but are subtly different in important ways ) are as follows:</p>
<ul> <li>&quot;Module::Metadata&quot; - Module::Metadata does a bunch of things this module explicitly doesn't want or need to do, and it lacks a bunch of features this module needs. <p>Module::Metadata is predominantly concerned with extracting <i>ALL</i> name spaces and <i>ALL</i> versions from a module for the purposes of indexing and indexing related tasks. This also means it has a notion of &quot;hideable&quot; name spaces with the purpose of hiding them from &quot;CPAN&quot;.</p> <p>Due to being core as well, it is not able to use &quot;PPI&quot; for its features, so the above concerns mean it is also mostly based on careful regex parsing, which can easily be false tripped on miscellaneous in document content.</p> <p>Whereas &quot;PPIx::DocumentName&quot; only cares about the <i>first</i> name of a given class, and it cares much more about nested strings being ignored intentionally. It also has a motive to show names <i>even</i> for documents that won't be indexed ( And &quot;Module::Metadata&quot; has no short term plans on exposing hidden document names ).</p> <p>&quot;PPIx::DocumentName&quot; also has special logic for the &quot;PODNAME: &quot; declaration, and may eventually support other mechanisms for extracting a name from &quot;a document&quot;, which will be not in &quot;Module::Metadata&quot;'s collection of desired use-cases.</p> </li> <li>&quot;Module::Extract::Namespaces&quot; - This is probably closer to &quot;PPIx::DocumentName&quot;'s requirements, using &quot;PPI&quot; to extract content. <p>Most of &quot;Module::Extract::Namespaces&quot;'s code seems to be glue for legacy versions of &quot;PPI&quot; and the remaining code is for loading modules from @INC ( Which we don't need ), or special casing IO ( Which is also not necessary, as this module assumes you're moderately acquainted with &quot;PPI&quot; and can do IO yourself )</p> <p>&quot;Module::Extract::Namespaces&quot; also obliterates document comments, which of course stands in the way of our auxiliary requirements re &quot;PODNAME: &quot; declarations.</p> <p>It will also not be flexible enough to support other name extraction features we may eventually add.</p> <p>And like &quot;Module::Metadata&quot;, it also focuses on extracting <i>many</i> &quot;package&quot; declarations where this module prefers to extract only the <i>first</i>.</p> </li> <li>&quot;PPIx::DocumentName::Result&quot; - comes with this module, and contains the results of this module, when using the newer &quot;-api =&gt; 1&quot; API.</li>
</ul> <h2>ACKNOWLEDGEMENTS</h2>
<p>The bulk of this logic was extrapolated from &quot;Pod::Weaver::Section::Name&quot; and a related role, &quot;Pod::Weaver::Role::StringFromComment&quot;.</p>
<p>Thanks to &quot;RJBS&quot; &lt;cpan:///author/RJBS&gt; for the initial implementation and &quot;DROLSKY&quot; &lt;cpan:///author/DROLSKY&gt; for some of the improvement patches.</p> <h2>AUTHORS</h2>
<ul> <li>Kent Fredric &lt;kentnl@cpan.org&gt;</li> <li>Graham Ollis &lt;plicease@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2015-2021 by Kent Fredric &lt;kentfredric@gmail.com&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
