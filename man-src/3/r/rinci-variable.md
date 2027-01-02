---
title: "Rinci::variable(3)"
name: "rinci-variable"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rinci-variable/"
description: "Rinci::variable – Metadata for your variables"
---

<p>Rinci::variable – Metadata for your variables</p> <h2>SPECIFICATION VERSION</h2>
<pre> 1.1
</pre> <h2>VERSION</h2>
<p>This document describes version 1.1.104 of Rinci::variable (from Perl distribution Rinci), released on 2023-09-30.</p> <h2>INTRODUCTION</h2>
<p>This document describes metadata for variables. This specification is part of Rinci. Please do a read up on it first, if you have not already done so.</p> <h2>SPECIFICATION</h2>
<p>There is currently no metadata properties specific to variables.</p> <h3>Property: schema =&gt; SCHEMA</h3>
<p>Specify the Sah schema that the variable's value must validate to. This can be used by a variable wrapper (getter/setter generator) tool to make sure that variable always contains valid values.</p>
<p>Example:</p>

<pre> # metadata for variable $Meaning_Of_Life
 {
     ...
     summary =&gt; 'The meaning of life',
     schema =&gt; [int =&gt; {between =&gt; [1, 100]},
 }
</pre>  <h2>HOMEPAGE</h2>
<p>Please visit the project's homepage at &lt;https://metacpan.org/release/Rinci&gt;.</p> <h2>SOURCE</h2>
<p>Source repository is at &lt;https://github.com/perlancar/perl-Rinci&gt;.</p> <h2>SEE ALSO</h2>
<p>Rinci</p> <h2>AUTHOR</h2>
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
