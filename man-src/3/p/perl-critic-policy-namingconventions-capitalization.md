---
title: "Perl::Critic::Policy::NamingConventions::Capitalization(3)"
name: "perl-critic-policy-namingconventions-capitalization"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-namingconventions-capitalization/"
description: "Perl::Critic::Policy::NamingConventions::Capitalization – Distinguish different program components by case."
---

<p>Perl::Critic::Policy::NamingConventions::Capitalization – Distinguish different program components by case.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>Conway recommends to distinguish different program components by case.</p>
<p>Normal subroutines, methods and variables are all in lower case.</p>

<pre>    my $foo;            # ok
    my $foo_bar;        # ok
    sub foo {}          # ok
    sub foo_bar {}      # ok
    my $Foo;            # not ok
    my $foo_Bar;        # not ok
    sub Foo     {}      # not ok
    sub foo_Bar {}      # not ok
</pre>
<p>Package and class names are capitalized.</p>

<pre>    package IO::Thing;     # ok
    package Web::FooBar    # ok
    package foo;           # not ok
    package foo::Bar;      # not ok
</pre>
<p>Constants are in all-caps.</p>

<pre>    Readonly::Scalar my $FOO = 42;  # ok
    Readonly::Scalar my $foo = 42;  # not ok
</pre>
<p>There are other opinions on the specifics, for example, in perlstyle. This policy can be configured to match almost any style that you can think of.</p> <h2>CONFIGURATION</h2>
<p>You can specify capitalization rules for the following things: &quot;packages&quot;, &quot;subroutines&quot;, &quot;local_lexical_variables&quot;, &quot;scoped_lexical_variables&quot;, &quot;file_lexical_variables&quot;, &quot;global_variables&quot;, &quot;constants&quot;, and &quot;labels&quot;.</p>
<p>&quot;constants&quot; are things declared via constant or Readonly.</p>

<pre>    use constant FOO =&gt; 193;
    Readonly::Array my @BAR =&gt; qw&lt; a b c &gt;;
</pre>
<p>&quot;global_variables&quot; are anything declared using &quot;local&quot;, &quot;our&quot;, or vars. &quot;file_lexical_variables&quot; are variables declared at the file scope.</p>
<p>&quot;scoped_lexical_variables&quot; are variables declared inside bare blocks that are outside of any subroutines or other control structures; these are usually created to limit scope of variables to a given subset of subroutines. E.g.</p>

<pre>    sub foo { ... }
    {
        my $thingy;
        sub bar { ... $thingy ... }
        sub baz { ... $thingy ... }
    }
</pre>
<p>All other variable declarations are considered &quot;local_lexical_variables&quot;.</p>
<p>Each of the &quot;packages&quot;, &quot;subroutines&quot;, &quot;local_lexical_variables&quot;, &quot;scoped_lexical_variables&quot;, &quot;file_lexical_variables&quot;, &quot;global_variables&quot;, &quot;constants&quot;, and &quot;labels&quot; options can be specified as one of &quot;:single_case&quot;, &quot;:all_lower&quot;, &quot;:all_upper:&quot;, &quot;:starts_with_lower&quot;, &quot;:starts_with_upper&quot;, or &quot;:no_restriction&quot; or a regular expression; any value that does not start with a colon, &quot;:&quot;, is considered to be a regular expression. The &quot;:single_case&quot; tag means a name can be all lower case or all upper case. If a regular expression is specified, it is surrounded by &quot;\A&quot; and &quot;\z&quot;.</p>
<p>&quot;packages&quot; defaults to &quot;:starts_with_upper&quot;. &quot;subroutines&quot;, &quot;local_lexical_variables&quot;, &quot;scoped_lexical_variables&quot;, &quot;file_lexical_variables&quot;, and &quot;global_variables&quot; default to &quot;:single_case&quot;. And &quot;constants&quot; and &quot;labels&quot; default to &quot;:all_upper&quot;.</p>
<p>There are corresponding &quot;package_exemptions&quot;, &quot;subroutine_exemptions&quot;, &quot;local_lexical_variable_exemptions&quot;, &quot;scoped_lexical_variable_exemptions&quot;, &quot;file_lexical_variable_exemptions&quot;, &quot;global_variable_exemptions&quot;, &quot;constant_exemptions&quot;, and &quot;label_exemptions&quot; options that are lists of regular expressions to exempt from the corresponding capitalization rule. These values also end up being surrounded by &quot;\A&quot; and &quot;\z&quot;.</p>
<p>&quot;package_exemptions&quot; defaults to &quot;main&quot;. &quot;global_variable_exemptions&quot; defaults to &quot;\$VERSION @ISA @EXPORT(?:_OK)? %EXPORT_TAGS \$AUTOLOAD %ENV %SIG \$TODO&quot;. &quot;subroutine_exemptions&quot; defaults to &quot;AUTOLOAD BUILD BUILDARGS CLEAR CLOSE DELETE DEMOLISH DESTROY EXISTS EXTEND FETCH FETCHSIZE FIRSTKEY GETC NEXTKEY POP PRINT PRINTF PUSH READ READLINE SCALAR SHIFT SPLICE STORE STORESIZE TIEARRAY TIEHANDLE TIEHASH TIESCALAR UNSHIFT UNTIE WRITE&quot; which should cover all the standard Perl subroutines plus those from Moose.</p>
<p>Note that that &quot;package_exemptions&quot; does not check complete package names. For &quot;Foo::Bar::baz&quot;, it will check &quot;Foo&quot;, &quot;Bar&quot; and &quot;baz&quot; sequentially.</p>
<p>For example, if you want all local variables to be in all lower-case and global variables to start with &quot;G_&quot; and otherwise not contain underscores, but exempt any variable with a name that contains &quot;THINGY&quot;, you could put the following in your <i>.perlcriticrc</i>:</p>

<pre>    [NamingConventions::Capitalization]
    local_lexical_variables = :all_lower
    global_variables = G_(?:(?!_)\w)+
    global_variable_exemptions = .*THINGY.*
</pre> <h2>TODO</h2>
<p>Handle &quot;use vars&quot;. Treat constant subroutines like constant variables. Handle bareword file handles. There needs to be &quot;schemes&quot; or ways of specifying &quot;perlstyle&quot; or &quot;pbp&quot;. Differentiate lexical Readonly constants in scopes.</p> <h2>BUGS</h2>
<p>This policy won't catch problems with the declaration of $y below:</p>

<pre>    for (my $x = 3, my $y = 5; $x &lt; 57; $x += 3) {
        ...
    }
</pre> <h2>AUTHOR</h2>
<p>Multiple people</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2008-2023 Michael G Schwern.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
