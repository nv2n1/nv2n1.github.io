---
title: "Data::Visitor(3)"
name: "data-visitor"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-visitor/"
description: "Data::Visitor – Visitor style traversal of Perl data structures"
---

<p>Data::Visitor – Visitor style traversal of Perl data structures</p> <h2>VERSION</h2>
<p>version 0.32</p> <h2>SYNOPSIS</h2>
<pre><code>        # NOTE
        # You probably want to use Data::Visitor::Callback for trivial things
        package FooCounter;
        use Moose;
        extends qw(Data::Visitor);
        has number_of_foos =&gt; (
                isa =&gt; "Int",
                is  =&gt; "rw",
                default =&gt; 0,
        );
        sub visit_value {
                my ( $self, $data ) = @_;
                if ( defined $data and $data eq "foo" ) {
                        $self-&gt;number_of_foos( $self-&gt;number_of_foos + 1 );
                }
                return $data;
        }
        my $counter = FooCounter-&gt;new;
        $counter-&gt;visit( {
                this =&gt; "that",
                some_foos =&gt; [ qw/foo foo bar foo/ ],
                the_other =&gt; "foo",
        });
        $counter-&gt;number_of_foos; # this is now 4</code></pre><h2>DESCRIPTION</h2>
<p>This module is a simple visitor implementation for Perl values.</p>
<p>It has a main dispatcher method, &quot;visit&quot;, which takes a single perl value and then calls the methods appropriate for that value.</p>
<p>It can recursively map (cloning as necessary) or just traverse most structures, with support for per object behavior, circular structures, visiting tied structures, and all ref types (hashes, arrays, scalars, code, globs).</p>
<p>Data::Visitor is meant to be subclassed, but also ships with a callback driven subclass, Data::Visitor::Callback.</p> <h2>METHODS</h2>
<dl> 
<dt>visit $data</dt> 
<dd>This method takes any Perl value as its only argument, and dispatches to the various other visiting methods using &quot;visit_no_rec_check&quot;, based on the data's type. <p>If the value is a reference and has already been seen then &quot;visit_seen&quot; is called.</p> </dd> 
<dt>visit_seen $data, $first_result</dt> 
<dd>When an already seen value is encountered again, it is typically replaced with the result of the first visitation of that value. The value and the result of the first visitation are passed as arguments. <p>Returns $first_result.</p> </dd> 
<dt>visit_no_rec_check $data</dt> 
<dd>Called for any value that has not yet been seen. Does the actual type based dispatch for &quot;visit&quot;. <p>Should not be called directly unless forcing a circular structure to be unfolded. Use with caution as this may cause infinite recursion.</p> </dd> 
<dt>visit_object $object</dt> 
<dd>If the value is a blessed object, &quot;visit&quot; calls this method. The base implementation will just forward to &quot;visit_value&quot;.</dd> 
<dt>visit_ref $value</dt> 
<dd>Generic recursive visitor. All non blessed values are given to this. <p>&quot;visit_object&quot; can delegate to this method in order to visit the object anyway.</p> <p>This will check if the visitor can handle &quot;visit_$reftype&quot; (lowercase), and if not delegate to &quot;visit_value&quot; instead.</p> </dd> 
<dt>visit_array $array_ref</dt> 
 
<dt>visit_hash $hash_ref</dt> 
 
<dt>visit_glob $glob_ref</dt> 
 
<dt>visit_code $code_ref</dt> 
 
<dt>visit_scalar $scalar_ref</dt> 
<dd>These methods are called for the corresponding container type.</dd> 
<dt>visit_value $value</dt> 
<dd>If the value is anything else, this method is called. The base implementation will return $value.</dd> 
<dt>visit_hash_entries $hash</dt> 
 
<dt>visit_hash_entry $key, $value, $hash</dt> 
<dd>Delegates to &quot;visit_hash_key&quot; and &quot;visit_hash_value&quot;. The value is passed as $_[2] so that it is aliased.</dd> 
<dt>visit_hash_key $key, $value, $hash</dt> 
<dd>Calls &quot;visit&quot; on the key and returns it.</dd> 
<dt>visit_hash_value $value, $key, $hash</dt> 
<dd>The value will be aliased (passed as $_[1]).</dd> 
<dt>visit_array_entries $array</dt> 
 
<dt>visit_array_entry $value, $index, $array</dt> 
<dd>Delegates to &quot;visit&quot; on value. The value is passed as $_[1] to retain aliasing.</dd> 
<dt>visit_tied $object, $var</dt> 
<dd>When &quot;tied_as_objects&quot; is enabled and a tied variable (hash, array, glob or scalar) is encountered this method will be called on the tied object. If a valid mapped value is returned, the newly constructed result container will be tied to the return value and no iteration of the contents of the data will be made (since all storage is delegated to the tied object). <p>If a non blessed value is returned from &quot;visit_tied&quot; then the structure will be iterated normally, and the result container will not be tied at all.</p> <p>This is because tying to the same class and performing the tie operations will not yield the same results in many cases.</p> </dd> 
<dt>retain_magic $orig, $copy</dt> 
<dd>Copies over magic from $orig to $copy. <p>Currently only handles &quot;bless&quot;. In the future this might be expanded using Variable::Magic but it isn't clear what the correct semantics for magic copying should be.</p> </dd> 
<dt>trace</dt> 
<dd>Called if the &quot;DEBUG&quot; constant is set with a trace message.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>This object can be used as an &quot;fmap&quot; of sorts - providing an ad-hoc functor interface for Perl data structures.</p>
<p>In void context this functionality is ignored, but in any other context the default methods will all try to return a value of similar structure, with its children also fmapped.</p> <h2>SUBCLASSING</h2>
<p>Data::Visitor is a Moose class, so it should be subclassed using Moose.</p>
<p>Then override the callback methods in any way you like. To retain visitor behavior, make sure to retain the functionality of &quot;visit_array&quot; and &quot;visit_hash&quot;.</p> <h2>TODO</h2>
<ul> <li>Add support for &quot;natural&quot; visiting of trees.</li> <li>Expand &quot;retain_magic&quot; to support tying at the very least, or even more with Variable::Magic if possible.</li>
</ul> <h2>SEE ALSO</h2>
<p>Data::Rmap, Tree::Simple::VisitorFactory, Data::Traverse</p>
<p>&lt;http://en.wikipedia.org/wiki/Visitor_pattern&gt;, &lt;http://www.ninebynine.org/Software/Learning-Haskell-Notes.html#functors&gt;, &lt;http://en.wikipedia.org/wiki/Functor&gt;</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Data-Visitor&gt; (or bug-Data-Visitor@rt.cpan.org &lt;mailto:bug-Data-Visitor@rt.cpan.org&gt;).</p> <h2>AUTHORS</h2>
<ul> <li>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</li> <li>Marcel Grünauer &lt;marcel@cpan.org&gt;</li>
</ul> <h2>CONTRIBUTORS</h2>
<ul> <li>Jesse Luehrs &lt;doy@tozt.net&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>David Steinbrunner &lt;dsteinbrunner@pobox.com&gt;</li> <li>Graham Knop &lt;haarg@haarg.org&gt;</li> <li>Robin Smidsrød &lt;robin@smidsrod.no&gt;</li>
</ul> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2023 by Yuval Kogman.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
