---
title: "Perinci::CmdLine::Manual::Explanation::ArgumentValidation(3)"
name: "perinci-cmdline-manual-explanation-argumentvalidation"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perinci-cmdline-manual-explanation-argumentvalidation/"
description: "Perinci::CmdLine::Manual::Explanation::ArgumentValidation – Argument validation"
---

<p>Perinci::CmdLine::Manual::Explanation::ArgumentValidation – Argument validation</p> <h2>VERSION</h2>
<p>This document describes version 2.000.2 of Perinci::CmdLine::Manual::Explanation::ArgumentValidation (from Perl distribution Perinci-CmdLine), released on 2026-03-30.</p> <h2>DESCRIPTION</h2>
<p>Argument validation is performed before passing the arguments to the function. It includes: making sure required arguments (arguments with &quot;req&quot; property set to true) are specified, the values of specified arguments conforms to the argument schema (&quot;schema&quot; property, described in Sah format), and argument relation rules (in &quot;args_rels&quot; property in the &quot;args&quot; function metadata property) are followed.</p>
<p>Arguments will be checked against their schemas for all arguments that are specified by the user <i>or</i> have a default value/rules in their schema, e.g.:</p>

<pre> # argument specification
 # this argument has a default clause in its schema
 foo =&gt; {
     schema =&gt; ['str*', default=&gt;'on'],
     ...
 }
 # this argument has a default-value rule clause in its schema
 mod =&gt; {
     schema =&gt; ['perl::modname*', 'x.perl.default_value_rules'=&gt;['Perl::this_mod']],
     ...
 }
</pre> <h2>FAQ</h2> <h3>How to find out if an argument is set explicitly by the user or is getting a default value from the schema/argument specification?</h3>
<p>Use the special argument &quot;-set_ARGNAME&quot;.</p> <h3>How to get the original value on an argument sent by user before the argument is being coerced/filtered/given default value by the schema?</h3>
<p>Use the special argument &quot;-orig_ARGNAME&quot;.</p> <h3>How to get the default value of an argument from the schema/argument specifcation?</h3>
<p>Use the special argument &quot;-default_ARGNAME&quot;.</p> <h3>What's the difference between setting a default in the argument specification vs in the schema?</h3>
<p>There are two ways to set a default value. The first one is via the &quot;default&quot; property in argument specification:</p>

<pre> # in the function metadata property...
 args =&gt; {
     foo =&gt; {
         schema =&gt; 'str*',
         default =&gt; 'on',
     },
     ...
 }
</pre>
<p>This means, if user does not specify the argument:</p>

<pre> # via CLI
 % progname
 # via wrapped function call
 funcname()
</pre>
<p>then the function will get a &quot;foo&quot; key in its %args automatically. As well as &quot;-set_foo&quot; set to false, &quot;-default_foo&quot; set to &quot;on&quot;. We know (from &quot;-set_foo&quot;) that &quot;foo&quot; gets its value from the default and not from the user explicitly setting it.</p>
<p>Another way is by setting default value in the schema's &quot;default&quot; clause or &quot;x.perl.default_value_rules&quot; property (the latter allows dynamic default values):</p>

<pre> # in the function metadata property...
 args =&gt; {
     bar =&gt; {
         schema =&gt; ['str*', default=&gt;'on'],
         ...
     },
     baz =&gt; {
         schema =&gt; ['perl::modname*', 'x.perl.default_value_rules'=&gt;['Perl::this_mod']],
         ...
     },
     ...
 }
</pre>
<p>This means that if the argument value is set to undefined value (&quot;undef&quot;), it will get set the default from schema during argument validation:</p>

<pre> # via CLI
 % progname --baz-json 'null'
 # via wrapped function call
 funcname(baz=&gt;undef)
</pre>
<p>Function will receive &quot;bar&quot; key in its %args set to &quot;on&quot;, &quot;baz&quot; set to e.g. &quot;Some::Module&quot; instead of &quot;undef&quot;. %args will also contain &quot;-set_bar&quot; (false), &quot;-set_baz&quot; (true), &quot;-orig_baz&quot; (&quot;undef&quot;) as well as &quot;-default_bar&quot; (&quot;on&quot;) and &quot;-default_baz&quot; (&quot;Some::Module&quot;).</p>
<p>You can know from &quot;-set_bar&quot; that the argument is set by default value and not explicitly by user.</p> <h2>HOMEPAGE</h2>
<p>Please visit the project's homepage at &lt;https://metacpan.org/release/Perinci-CmdLine&gt;.</p> <h2>SOURCE</h2>
<p>Source repository is at &lt;https://github.com/perlancar/perl-Perinci-CmdLine&gt;.</p> <h2>AUTHOR</h2>
<p>perlancar &lt;perlancar@cpan.org&gt;</p> <h2>CONTRIBUTING</h2>
<p>To contribute, you can send patches by email/via RT, or send pull requests on GitHub.</p>
<p>Most of the time, you don't need to build the distribution yourself. You can simply modify the code, then test via:</p>

<pre> % prove -l
</pre>
<p>If you want to build the distribution (e.g. to try to install it locally on your system), you can install Dist::Zilla, Dist::Zilla::PluginBundle::Author::PERLANCAR, Pod::Weaver::PluginBundle::Author::PERLANCAR, and sometimes one or two other Dist::Zilla- and/or Pod::Weaver plugins. Any additional steps required beyond that are considered a bug and can be reported to me.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by perlancar &lt;perlancar@cpan.org&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Perinci-CmdLine&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p>
