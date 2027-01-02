---
title: "Perinci::Sub::Util::Args(3)"
name: "perinci-sub-util-args"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perinci-sub-util-args/"
description: "Perinci::Sub::Util::Args – Utility routines related to Rinci arguments"
---

<p>Perinci::Sub::Util::Args – Utility routines related to Rinci arguments</p> <h2>VERSION</h2>
<p>This document describes version 0.472 of Perinci::Sub::Util::Args (from Perl distribution Perinci-Sub-Util), released on 2023-10-28.</p> <h2>SYNOPSIS</h2>
<pre><code> package MyPackage;
 use Perinci::Sub::Util::Args qw(
     args_by_tag
     argnames_by_tag
     func_args_by_tag
     func_argnames_by_tag
     call_with_its_args
 );
 our %SPEC;
 my %func1_args;
 $SPEC{myfunc1} = {
     v =&gt; 1.1,
     summary =&gt; 'My function one',
     args =&gt; {
         %func1_args = (
             foo =&gt; {tags=&gt;['t1', 't2']},
             bar =&gt; {tags=&gt;['t2', 't3']},
             baz =&gt; {},
         ),
     },
 };
 sub myfunc1 {
     my %args = @_;
 }
 $SPEC{myfunc2} = {
     v =&gt; 1.1,
     summary =&gt; 'My function two',
     args =&gt; {
         %func1_args,
         qux =&gt; {tags=&gt;['t3']},
     },
 };
 sub myfunc2 {
     my %args = @_;
     my $res = call_with_its_args('myfunc1', \%args);
 }</code></pre> <h2>FUNCTIONS</h2> <h3>args_by_tag</h3>
<p>Usage:</p>

<pre> my %args = args_by_tag($meta, \%args0, $tag);
</pre>
<p>Will select only keypairs from %args0 arguments which have tag $tag. Examples:</p>

<pre> my %args = args_by_tag($SPEC{myfunc1}, {foo=&gt;1, bar=&gt;2, baz=&gt;3, qux=&gt;4}, 't2'); # (foo=&gt;1, bar=&gt;2)
</pre> <h3>argnames_by_tag</h3>
<p>Usage:</p>

<pre> my @arg_names = argnames_by_tag($meta, $tag);
</pre>
<p>Will select only argument names which have tag $tag.</p> <h3>func_args_by_tag</h3>
<p>Usage:</p>

<pre> my %args = func_args_by_tag($func_name, \%args0, $tag);
</pre>
<p>Like &quot;args_by_tag&quot; except that instead of supplying Rinci function metadata, you supply a function name. Rinci metadata will be searched in %SPEC variable.</p> <h3>func_argnames_by_tag</h3>
<p>Usage:</p>

<pre> my @argnames = func_argnames_by_tag($func_name, $tag);
</pre>
<p>Like &quot;argnames_by_tag&quot; except that instead of supplying Rinci function metadata, you supply a function name. Rinci metadata will be searched in %SPEC variable.</p> <h3>call_with_its_args</h3>
<p>Usage:</p>

<pre> my $res = call_with_its_args($func_name, \%args);
</pre>
<p>Call function with arguments taken from %args. Only arguments which the function declares it accepts will be passed.</p> <h2>HOMEPAGE</h2>
<p>Please visit the project's homepage at &lt;https://metacpan.org/release/Perinci-Sub-Util&gt;.</p> <h2>SOURCE</h2>
<p>Source repository is at &lt;https://github.com/perlancar/perl-Perinci-Sub-Util&gt;.</p> <h2>AUTHOR</h2>
<p>perlancar &lt;perlancar@cpan.org&gt;</p> <h2>CONTRIBUTING</h2>
<p>To contribute, you can send patches by email/via RT, or send pull requests on GitHub.</p>
<p>Most of the time, you don't need to build the distribution yourself. You can simply modify the code, then test via:</p>

<pre> % prove -l
</pre>
<p>If you want to build the distribution (e.g. to try to install it locally on your system), you can install Dist::Zilla, Dist::Zilla::PluginBundle::Author::PERLANCAR, Pod::Weaver::PluginBundle::Author::PERLANCAR, and sometimes one or two other Dist::Zilla- and/or Pod::Weaver plugins. Any additional steps required beyond that are considered a bug and can be reported to me.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2023, 2020, 2017, 2016, 2015, 2014 by perlancar &lt;perlancar@cpan.org&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Perinci-Sub-Util&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p>
