---
title: "Rinci::Upgrading(3)"
name: "rinci-upgrading"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rinci-upgrading/"
description: "Rinci::Upgrading – Upgrading from previous version of specification"
---

<p>Rinci::Upgrading – Upgrading from previous version of specification</p> <h2>VERSION</h2>
<p>This document describes version 1.1.104 of Rinci::Upgrading (from Perl distribution Rinci), released on 2023-09-30.</p> <h2>DESCRIPTION</h2>
<p>This document gives guide on how to convert your metadata from older version.</p>
<p>Examples are written in Perl, but are not limited to this language.</p> <h2>UPGRADING FROM SUB::SPEC 1.0 TO RINCI 1.1</h2> <h3>Upgrading function metadata</h3>
<p>In Perl, you can use Perinci::Sub::Wrapper (which in turn is used by Perinci::Access) to automatically convert Sub::Spec 1.0 metadata to 1.1, so you can skip this document if you want.</p>
<p>Terminology change: <b>(sub) spec</b> is now called metadata: the reason is because there are now metadata for functions as well as other code entities like variables, packages, etc. <b>clause</b> is now called <b>property</b>: the reason is to avoid confusion with Data::Sah's clause.</p>
<p>The &quot;v&quot; (spec version) property is required, add</p>

<pre> v =&gt; 1.1
</pre>
<p>to your function metadata.</p>
<p>Each argument in the &quot;args&quot; property is now a hash, instead of a schema. Move the schema to the &quot;schema&quot; key of the hash. To specify required argument, add &quot;req&quot; set to 1 to hash key. Move &quot;arg_pos&quot; Sah clause to &quot;pos&quot; hash key. Move &quot;arg_greedy&quot; Sah clause to &quot;greedy&quot; hash key. Move &quot;arg_completion&quot; Sah clause to &quot;completion&quot; hash key.</p>
<p>Example, change this:</p>

<pre> args =&gt; {
     # a required argument
     arg1 =&gt; ['int*', {
         summary =&gt; 'Blah ...',
         min =&gt; 1, max =&gt; 100,
         arg_pos =&gt; 0,
     }],
     # an optional argument
     arg2 =&gt; ['bool', {
         summary =&gt; 'Blah ...',
         default =&gt; 0,
     }],
 }
</pre>
<p>Into this:</p>

<pre> args =&gt; {
     arg1 =&gt; {
         summary =&gt; 'Blah ...',
         schema =&gt; ['int*', {min=&gt;1, max=&gt;100}],
         req =&gt; 1,
         pos =&gt; 0,
     },
     arg2 =&gt; {
         summary =&gt; 'Blah ...',
         schema =&gt; [bool =&gt; {default=&gt;0}],
     },
 }
</pre>
<p>It is now possible to give summary and description to the schema as well as to the argument.</p>
<p>Accordingly, the &quot;result&quot; property is also now a hash, instead of schema. Move the schema into the &quot;schema&quot; hash key.</p> <h3>Sub::Spec::HTTP</h3>
<p>For the most part, you only need to upgrade client and server library. Client library is now Perinci::CmdLine and Perinci::Access. Server library is now &quot;Perinci::Access::HTTP::Server&quot;.</p>
<p>Specification is now Riap and Riap::HTTP. Terminology changes. <b>SS</b> <b>request</b> now becomes <b>Riap request</b>. Some key names changed (shortened). Special headers are now prefixed with <b>X-Riap-*</b> instead of <b>X-SS-Req-*</b>.</p>
<p>Log levels are now numeric only (1-6) instead of numeric/string.</p> <h2>HOMEPAGE</h2>
<p>Please visit the project's homepage at &lt;https://metacpan.org/release/Rinci&gt;.</p> <h2>SOURCE</h2>
<p>Source repository is at &lt;https://github.com/perlancar/perl-Rinci&gt;.</p> <h2>AUTHOR</h2>
<p>perlancar &lt;perlancar@cpan.org&gt;</p> <h2>CONTRIBUTING</h2>
<p>To contribute, you can send patches by email/via RT, or send pull requests on GitHub.</p>
<p>Most of the time, you don't need to build the distribution yourself. You can simply modify the code, then test via:</p>

<pre> % prove -l
</pre>
<p>If you want to build the distribution (e.g. to try to install it locally on your system), you can install Dist::Zilla, Dist::Zilla::PluginBundle::Author::PERLANCAR, Pod::Weaver::PluginBundle::Author::PERLANCAR, and sometimes one or two other Dist::Zilla- and/or Pod::Weaver plugins. Any additional steps required beyond that are considered a bug and can be reported to me.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2023, 2022, 2021, 2020, 2019, 2018, 2017, 2016, 2015, 2014, 2013, 2012 by perlancar &lt;perlancar@cpan.org&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Rinci&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p>
