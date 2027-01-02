---
title: "Sah::Schema::rinci::function_meta(3)"
name: "sah-schema-rinci-function_meta"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sah-schema-rinci-function_meta/"
description: "Sah::Schema::rinci::function_meta – Rinci function metadata"
---

<p>Sah::Schema::rinci::function_meta – Rinci function metadata</p> <h2>VERSION</h2>
<p>This document describes version 1.1.98.0 of Sah::Schema::rinci::function_meta (from Perl distribution Sah-Schemas-Rinci), released on 2021-07-20.</p> <h2>SYNOPSIS</h2>
<p>To check data against this schema (requires Data::Sah):</p><pre><code> use Data::Sah qw(gen_validator);
 my $validator = gen_validator("rinci::function_meta*");
 say $validator-&gt;($data) ? "valid" : "INVALID!";
 # Data::Sah can also create validator that returns nice error message string
 # and/or coerced value. Data::Sah can even create validator that targets other
 # language, like JavaScript. All from the same schema. See its documentation
 # for more details.</code></pre><p>To validate function parameters against this schema (requires Params::Sah):</p><pre><code> use Params::Sah qw(gen_validator);
 sub myfunc {
     my @args = @_;
     state $validator = gen_validator("rinci::function_meta*");
     $validator-&gt;(\@args);
     ...
 }</code></pre><p>To specify schema in Rinci function metadata and use the metadata with Perinci::CmdLine to create a CLI:</p><pre><code> # in lib/MyApp.pm
 package
   MyApp;
 our %SPEC;
 $SPEC{myfunc} = {
     v =&gt; 1.1,
     summary =&gt; 'Routine to do blah ...',
     args =&gt; {
         arg1 =&gt; {
             summary =&gt; 'The blah blah argument',
             schema =&gt; ['rinci::function_meta*'],
         },
         ...
     },
 };
 sub myfunc {
     my %args = @_;
     ...
 }
 1;
 # in myapp.pl
 package
   main;
 use Perinci::CmdLine::Any;
 Perinci::CmdLine::Any-&gt;new(url=&gt;'MyApp::myfunc')-&gt;run;
 # in command-line
 % ./myapp.pl --help
 myapp - Routine to do blah ...
 ...
 % ./myapp.pl --version
 % ./myapp.pl --arg1 ...</code></pre><p>Sample data:</p><pre><code> {}  # valid
 {args=&gt;{a1=&gt;{},a2=&gt;{}},summary=&gt;"Some function",v=&gt;1.1}  # valid</code></pre><h2>HOMEPAGE</h2>
<p>Please visit the project's homepage at &lt;https://metacpan.org/release/Sah-Schemas-Rinci&gt;.</p> <h2>SOURCE</h2>
<p>Source repository is at &lt;https://github.com/perlancar/perl-Sah-Schemas-Rinci&gt;.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Sah-Schemas-Rinci&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>AUTHOR</h2>
<p>perlancar &lt;perlancar@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2021, 2020, 2019, 2018, 2016 by perlancar@cpan.org.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
