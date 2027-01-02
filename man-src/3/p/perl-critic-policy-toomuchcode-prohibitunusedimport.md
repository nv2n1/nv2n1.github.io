---
title: "Perl::Critic::Policy::TooMuchCode::ProhibitUnusedImport(3)"
name: "perl-critic-policy-toomuchcode-prohibitunusedimport"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-toomuchcode-prohibitunusedimport/"
description: "TooMuchCode::ProhibitUnusedImport – Find unused imports"
---

<p>TooMuchCode::ProhibitUnusedImport -- Find unused imports</p> <h2>DESCRIPTION</h2>
<p>An &quot;import&quot; is a subroutine brought by a &quot;use&quot; statement.</p>
<p>From the documentation of use, there are several forms of calling `use`. This policy scans for the following two forms:</p>

<pre>    use Module VERSION LIST
    use Module LIST
</pre>
<p>... and only the one with LIST written in &quot;qw()&quot;.</p>
<p>Conventionally the LIST after c&lt;use Module&gt; is known as arguments and conventionally when it is written with &quot;qw()&quot;, the LIST is treated as a import list -- which is a list of symbols that becomes avaiable in the current namespace.</p>
<p>For example, the word &quot;baz&quot; in the following statement is one of such:</p>

<pre>    use Foo qw( baz );
</pre>
<p>Symbols in the import list are often subroutine names or variable names. If they are not used in the following program, they do not neet to be imported.</p>
<p>Although an experienced perl programmer would know that the description above is only true by convention, there are many modules on CPAN that already follows such convetion. Which is a good one to follow, and I recommend you to follow.</p>
<p>This policy checks only import lists written in &quot;qw()&quot;, other forms are ignored, or rather, too complicated to be correctly supported.</p>
<p>The syntax of &quot;Importer&quot; module is also supported, but only the ones with &quot;qw()&quot; at the end.</p>

<pre>    use Importer 'Foo' =&gt; qw( baz );
</pre>
<p>Modules with non-trivial form of arguments may have nothing to with symbol-importing. But it might be used with a &quot;qw()&quot; LIST at the end. Should you wish to do so, you may let chose to let perlcritic to ignore certain modules by setting the &quot;ignored_modules&quot; in &quot;.perlcriticrc&quot;. For example:</p>

<pre>    [TooMuchCode::ProhibitUnusedImport]
    ignored_modules = Git::Sub Regexp::Common
</pre>
<p>Alternatively, you may choose not to write the module arguments as a &quot;qw()&quot; list.</p> <h3>Moose Types</h3>
<p>Moose Types can also be imported, but their symbols may not be used as-is. Instead, some other helper functions are generated with names based on the Type. For example:</p>

<pre>    use My::Type::Library::Numeric qw( PositiveInt );
    use My::Type::Library::String qw( LowerCaseStr );
    my $foo = 'Bar';
    my $ok  = is_PositiveInt($foo);
    my $lower = to_LowerCaseStr($foo);
</pre>
<p>The module &quot;My::Type::Library::Numeric&quot; exports &quot;is_PositiveInt&quot; as well as &quot;PositiveInt&quot;. While &quot;PositiveInt&quot; is not directly used in the following code, is should be considered as being used. Similar for &quot;LowerCaseStr&quot;.</p>
<p>When importing from a Type library, subroutines named like &quot;is_*&quot; and &quot;to_*&quot; are not in the import list, but they are also imported.</p>
<p>By default, the following modules are treated as Type libraries</p>

<pre>    * MooseX::Types::Moose
    * MooseX::Types::Common::Numeric
    * MooseX::Types::Common::String
</pre>
<p>The list can be grown by including your module names to the &quot;moose_type_modules&quot; in the &quot;.perlcriticrc&quot;:</p>

<pre>    [TooMuchCode::ProhibitUnusedImport]
    moose_type_modules = My::Type::Library::Numeric My::Type::Library::String
</pre>
