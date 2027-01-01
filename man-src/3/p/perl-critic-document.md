---
title: "Perl::Critic::Document(3)"
name: "perl-critic-document"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-document/"
description: "Perl::Critic::Document – Caching wrapper around a PPI::Document."
---

<p>Perl::Critic::Document – Caching wrapper around a PPI::Document.</p> <h2>SYNOPSIS</h2>
<pre><code>    use PPI::Document;
    use Perl::Critic::Document;
    my $doc = PPI::Document-&gt;new('Foo.pm');
    $doc = Perl::Critic::Document-&gt;new(-source =&gt; $doc);
    ## Then use the instance just like a PPI::Document</code></pre><h2>DESCRIPTION</h2>
<p>Perl::Critic does a lot of iterations over the PPI document tree via the PPI::Document::find() method. To save some time, this class pre-caches a lot of the common find() calls in a single traversal. Then, on subsequent requests we return the cached data.</p>
<p>This is implemented as a facade, where method calls are handed to the stored &quot;PPI::Document&quot; instance.</p> <h2>CAVEATS</h2>
<p>This facade does not implement the overloaded operators from PPI::Document (that is, the &quot;use overload ...&quot; work). Therefore, users of this facade must not rely on that syntactic sugar. So, for example, instead of &quot;my $source = &quot;$doc&quot;;&quot; you should write &quot;my $source = $doc-&gt;content();&quot;</p>
<p>Perhaps there is a CPAN module out there which implements a facade better than we do here?</p> <h2>INTERFACE SUPPORT</h2>
<p>This is considered to be a public class. Any changes to its interface will go through a deprecation cycle.</p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>&quot;new(-source =&gt; $source_code, '-filename-override' =&gt; $filename, '-program-extensions' =&gt; [program_extensions])&quot;</dt> 
<dd>Create a new instance referencing a PPI::Document instance. The $source_code can be the name of a file, a reference to a scalar containing actual source code, or a PPI::Document or PPI::Document::File. <p>In the event that $source_code is a reference to a scalar containing actual source code or a PPI::Document, the resulting Perl::Critic::Document will not have a filename. This may cause Perl::Critic::Document to incorrectly classify the source code as a module or script. To avoid this problem, you can optionally set the &quot;-filename-override&quot; to force the Perl::Critic::Document to have a particular $filename. Do not use this option if $source_code is already the name of a file, or is a reference to a PPI::Document::File.</p> <p>The '-program-extensions' argument is optional, and is a reference to a list of strings and/or regular expressions. The strings will be made into regular expressions matching the end of a file name, and any document whose file name matches one of the regular expressions will be considered a program.</p> <p>If -program-extensions is not specified, or if it does not determine the document type, the document will be considered to be a program if the source has a shebang line or its file name (if any) matches &quot;m/ [.] PL \z /smx&quot;.</p> </dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>ppi_document()</dt> 
<dd>Accessor for the wrapped PPI::Document instance. Note that altering this instance in any way can cause unpredictable failures in Perl::Critic's subsequent analysis because some caches may fall out of date.</dd> 
<dt>find($wanted)</dt> 
 
<dt>find_first($wanted)</dt> 
 
<dt>find_any($wanted)</dt> 
<dd>Caching wrappers around the PPI methods. If $wanted is a simple PPI class name, then the cache is employed. Otherwise we forward the call to the corresponding method of the &quot;PPI::Document&quot; instance.</dd> 
<dt>namespaces()</dt> 
<dd>Returns a list of the namespaces (package names) in the document.</dd> 
<dt>subdocuments_for_namespace($namespace)</dt> 
<dd>Returns a list of sub-documents containing the elements in the given namespace. For example, given that the current document is for the source  <pre>    foo();
    package Foo;
    package Bar;
    package Foo;
    </pre> <p>this method will return two Perl::Critic::Documents for a parameter of &quot;Foo&quot;. For more, see &quot;split_ppi_node_by_namespace&quot; in PPIx::Utils::Traversal.</p> </dd> 
<dt>ppix_regexp_from_element($element)</dt> 
<dd>Caching wrapper around &quot;PPIx::Regexp-&gt;new($element)&quot;. If $element is a &quot;PPI::Element&quot; the cache is employed, otherwise it just returns the results of &quot;PPIx::Regexp-&gt;new()&quot;. In either case, it returns &quot;undef&quot; unless the argument is something that PPIx::Regexp actually understands.</dd> 
<dt>&quot;element_is_in_lexical_scope_after_statement_containing( $inner, $outer )&quot;</dt> 
<dd>Is the $inner element in lexical scope after the statement containing the $outer element? <p>In the case where $outer is itself a scope-defining element, returns true if $outer contains $inner. In any other case, $inner must be after the last element of the statement containing $outer, and the innermost scope for $outer also contains $inner.</p> <p>This is not the same as asking whether $inner is visible from $outer.</p> </dd> 
<dt>filename()</dt> 
<dd>Returns the filename for the source code if applicable (PPI::Document::File) or &quot;undef&quot; otherwise (PPI::Document).</dd> 
<dt>isa( $classname )</dt> 
<dd>To be compatible with other modules that expect to get a PPI::Document, the Perl::Critic::Document class masquerades as the PPI::Document class.</dd> 
<dt>highest_explicit_perl_version()</dt> 
<dd>Returns a version object for the highest Perl version requirement declared in the document via a &quot;use&quot; or &quot;require&quot; statement. Returns nothing if there is no version statement.</dd> 
<dt>uses_module($module_or_pragma_name)</dt> 
<dd>Answers whether there is a &quot;use&quot;, &quot;require&quot;, or &quot;no&quot; of the given name in this document. Note that there is no differentiation of modules vs. pragmata here.</dd> 
<dt>process_annotations()</dt> 
<dd>Causes this Document to scan itself and mark which lines &amp; policies are disabled by the &quot;## no critic&quot; annotations.</dd> 
<dt>&quot;line_is_disabled_for_policy($line, $policy_object)&quot;</dt> 
<dd>Returns true if the given $policy_object or $policy_name has been disabled for at $line in this Document. Otherwise, returns false.</dd> 
<dt>add_annotation( $annotation )</dt> 
<dd>Adds an $annotation object to this Document.</dd> 
<dt>annotations()</dt> 
<dd>Returns a list containing all the Perl::Critic::Annotations that were found in this Document.</dd> 
<dt>add_suppressed_violation($violation)</dt> 
<dd>Informs this Document that a $violation was found but not reported because it fell on a line that had been suppressed by a &quot;## no critic&quot; annotation. Returns $self.</dd> 
<dt>suppressed_violations()</dt> 
<dd>Returns a list of references to all the Perl::Critic::Violations that were found in this Document but were suppressed.</dd> 
<dt>is_program()</dt> 
<dd>Returns whether this document is considered to be a program.</dd> 
<dt>is_module()</dt> 
<dd>Returns whether this document is considered to be a Perl module.</dd>
</dl> <h2>AUTHOR</h2>
<p>Chris Dolan &lt;cdolan@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2006-2023 Chris Dolan.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
