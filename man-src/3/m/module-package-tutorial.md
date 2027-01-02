---
title: "Module::Package::Tutorial(3)"
name: "module-package-tutorial"
section: "3"
letter: "m"
url: "/docs/linux/man/3-module-package-tutorial/"
description: "Module::Package::Tutorial – A Hands on Guide"
---

<p>Module::Package::Tutorial – A Hands on Guide</p> <h2>INTRODUCTION</h2>
<p>Welcome to Module::Package. This tutorial is for people who want to package modules for CPAN, who want to make sure they are doing it the best they can, but who also want to spend more time working on their code than on becoming an expert packager. This tutorial is also for people who want to take their time and effort spent on packaging, and share new ideas and tricks with others.</p>
<p>I'll start by taking a typical Makefile.PL written with Module::Install and show you how to turn this into various Module::Package configurations, eventually ending up with a single line Makefile.PL. Then I'll show you the ins and outs of making your own Module::Install plugin module to handle your common needs.</p> <h2>Makefile.PL 2.0</h2>
<p>I won't start with 1.0. Those days are long past. Here's what a typical Makefile.PL looks like these days.</p>

<pre>    use strict;
    use inc::Module::Install;
    name            'Foo-Bar';
    all_from        'lib/Foo/Bar.pm';
    build_requires  'Test::More';
    auto_include_deps;
    sign;
    WriteAll;
</pre>
<p>... This doc is a work in progress. Stay tuned ...</p>
<p>Here's the the final version:</p>

<pre>    use Module::Package 'All:good';
</pre> <h2>AUTHOR</h2>
<p>Ingy döt Net &lt;ingy@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2011. Ingy döt Net.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See http://www.perl.com/perl/misc/Artistic.html</p>
