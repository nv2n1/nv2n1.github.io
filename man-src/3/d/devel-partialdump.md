---
title: "Devel::PartialDump(3)"
name: "devel-partialdump"
section: "3"
letter: "d"
url: "/docs/linux/man/3-devel-partialdump/"
description: "Devel::PartialDump – Partial dumping of data structures, optimized for argument printing."
---

<p>Devel::PartialDump – Partial dumping of data structures, optimized for argument printing.</p> <h2>VERSION</h2>
<p>version 0.20</p> <h2>SYNOPSIS</h2>
<pre><code>    use Devel::PartialDump;
    sub foo {
        print "foo called with args: " . Devel::PartialDump-&gt;new-&gt;dump(@_);
    }
    use Devel::PartialDump qw(warn);
    # warn is overloaded to create a concise dump instead of stringifying $some_bad_data
    warn "this made a boo boo: ", $some_bad_data</code></pre><h2>DESCRIPTION</h2>
<p>This module is a data dumper optimized for logging of arbitrary parameters.</p>
<p>It attempts to truncate overly verbose data, in a way that is hopefully more useful for diagnostics warnings than</p>

<pre>    warn Dumper(@stuff);
</pre>
<p>Unlike other data dumping modules there are no attempts at correctness or cross referencing, this is only meant to provide a slightly deeper look into the data in question.</p>
<p>There is a default recursion limit, and a default truncation of long lists, and the dump is formatted on one line (new lines in strings are escaped), to aid in readability.</p>
<p>You can enable it temporarily by importing functions like &quot;warn&quot;, &quot;croak&quot; etc to get more informative errors during development, or even use it as:</p>

<pre>    BEGIN { local $@; eval &quot;use Devel::PartialDump qw(...)&quot; }
</pre>
<p>to get DWIM formatting only if it's installed, without introducing a dependency.</p> <h2>SAMPLE OUTPUT</h2>
<dl> 
<dt>&quot;foo&quot;</dt> 
<dd> <pre>    &quot;foo&quot;
    </pre> </dd> 
<dt>&quot;foo&quot; =&gt; &quot;bar&quot;</dt> 
<dd> <pre>    foo: &quot;bar&quot;
    </pre> </dd> 
<dt>&quot;foo =&gt; &quot;bar&quot;, gorch =&gt; [ 1, &quot;bah&quot; ]&quot;</dt> 
<dd> <pre>    foo: &quot;bar&quot;, gorch: [ 1, &quot;bah&quot; ]
    </pre> </dd> 
<dt>&quot;[ { foo =&gt; [&quot;bar&quot;] } ]&quot;</dt> 
<dd> <pre>    [ { foo: ARRAY(0x9b265d0) } ]
    </pre> </dd> 
<dt>&quot;[ 1 .. 10 ]&quot;</dt> 
<dd> <pre>    [ 1, 2, 3, 4, 5, 6, ... ]
    </pre> </dd> 
<dt>&quot;foo\nbar&quot;</dt> 
<dd> <pre>    &quot;foo\nbar&quot;
    </pre> </dd> 
<dt>&quot;&quot;foo&quot; . chr(1)&quot;</dt> 
<dd> <pre>    &quot;foo\x{1}&quot;
    </pre> </dd>
</dl> <h2>ATTRIBUTES</h2>
<dl> 
<dt>max_length</dt> 
<dd>The maximum character length of the dump. <p>Anything bigger than this will be truncated.</p> <p>Not defined by default.</p> </dd> 
<dt>max_elements</dt> 
<dd>The maximum number of elements (array elements or pairs in a hash) to print. <p>Defaults to 6.</p> </dd> 
<dt>max_depth</dt> 
<dd>The maximum level of recursion. <p>Defaults to 2.</p> </dd> 
<dt>stringify</dt> 
<dd>Whether or not to let objects stringify themselves, instead of using &quot;StrVal&quot; in overload to avoid side effects. <p>Defaults to false (no overloading).</p> </dd> 
<dt>pairs</dt> 
<dd>Whether or not to autodetect named args as pairs in the main &quot;dump&quot; function. If this attribute is true, and the top level value list is even sized, and every odd element is not a reference, then it will dumped as pairs instead of a list.</dd>
</dl> <h2>EXPORTS</h2>
<p>All exports are optional, nothing is exported by default.</p>
<p>This module uses Sub::Exporter, so exports can be renamed, curried, etc.</p>
<dl> 
<dt>warn</dt> 
 
<dt>show</dt> 
 
<dt>show_scalar</dt> 
 
<dt>croak</dt> 
 
<dt>carp</dt> 
 
<dt>confess</dt> 
 
<dt>cluck</dt> 
 
<dt>dump</dt> 
<dd>See the various methods for behavior documentation. <p>These methods will use $Devel::PartialDump::default_dumper as the invocant if the first argument is not blessed and &quot;isa&quot; Devel::PartialDump, so they can be used as functions too.</p> <p>Particularly &quot;warn&quot; can be used as a drop in replacement for the built in warn:</p>  <pre>    warn &quot;blah blah: &quot;, $some_data;
    </pre> <p>by importing</p>  <pre>    use Devel::PartialDump qw(warn);
    </pre> <p>$some_data will be have some of it's data dumped.</p> </dd> 
<dt>$default_dumper</dt> 
<dd>The default dumper object to use for export style calls. <p>Can be assigned to to alter behavior globally.</p> <p>This is generally useful when using the &quot;warn&quot; export as a drop in replacement for &quot;CORE::warn&quot;.</p> </dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>warn @blah</dt> 
<dd>A wrapper for &quot;dump&quot; that prints strings plainly.</dd> 
<dt>show @blah</dt> 
 
<dt>show_scalar $x</dt> 
<dd>Like &quot;warn&quot;, but instead of returning the value from &quot;warn&quot; it returns its arguments, so it can be used in the middle of an expression. <p>Note that</p>  <pre>    my $x = show foo();
    </pre> <p>will actually evaluate &quot;foo&quot; in list context, so if you only want to dump a single element and retain scalar context use</p>  <pre>    my $x = show_scalar foo();
    </pre> <p>which has a prototype of &quot;$&quot; (as opposed to taking a list).</p> <p>This is similar to the venerable Ingy's fabulous and amazing XXX module.</p> </dd> 
<dt>carp</dt> 
 
<dt>croak</dt> 
 
<dt>confess</dt> 
 
<dt>cluck</dt> 
<dd>Drop in replacements for Carp exports, that format their arguments like &quot;warn&quot;.</dd> 
<dt>dump @stuff</dt> 
<dd>Returns a one line, human readable, concise dump of @stuff. <p>If called in void context, will &quot;warn&quot; with the dump.</p> <p>Truncates the dump according to &quot;max_length&quot; if specified.</p> </dd> 
<dt>dump_as_list $depth, @stuff</dt> 
 
<dt>dump_as_pairs $depth, @stuff</dt> 
<dd>Dump @stuff using the various formatting functions. <p>Dump as pairs returns comma delimited pairs with &quot;=&gt;&quot; between the key and the value.</p> <p>Dump as list returns a comma delimited dump of the values.</p> </dd> 
<dt>format $depth, $value</dt> 
 
<dt>format_key $depth, $key</dt> 
 
<dt>format_object $depth, $object</dt> 
 
<dt>format_ref $depth, $Ref</dt> 
 
<dt>format_array $depth, $array_ref</dt> 
 
<dt>format_hash $depth, $hash_ref</dt> 
 
<dt>format_undef $depth, undef</dt> 
 
<dt>format_string $depth, $string</dt> 
 
<dt>format_number $depth, $number</dt> 
 
<dt>quote $string</dt> 
<dd>The various formatting methods. <p>You can override these to provide a custom format.</p> <p>&quot;format_array&quot; and &quot;format_hash&quot; recurse with &quot;$depth + 1&quot; into &quot;dump_as_list&quot; and &quot;dump_as_pairs&quot; respectively.</p> <p>&quot;format_ref&quot; delegates to &quot;format_array&quot; and &quot;format_hash&quot; and does the &quot;max_depth&quot; tracking. It will simply stringify the ref if the recursion limit has been reached.</p> </dd>
</dl> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Devel-PartialDump&gt; (or bug-Devel-PartialDump@rt.cpan.org &lt;mailto:bug-Devel-PartialDump@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://lists.perl.org/list/moose.html&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#moose&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#moose&gt;.</p> <h2>AUTHOR</h2>
<p>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Steven Lee &lt;stevenwh.lee@gmail.com&gt;</li> <li>Leo Lapworth &lt;web@web-teams-computer.local&gt;</li> <li>Jesse Luehrs &lt;doy@tozt.net&gt;</li> <li>David Golden &lt;dagolden@cpan.org&gt;</li> <li>Paul Howarth &lt;paul@city-fan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2008 by יובל קוג'מן (Yuval Kogman).</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
