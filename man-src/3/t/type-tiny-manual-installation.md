---
title: "Type::Tiny::Manual::Installation(3)"
name: "type-tiny-manual-installation"
section: "3"
letter: "t"
url: "/docs/linux/man/3-type-tiny-manual-installation/"
description: "Type::Tiny::Manual::Installation – how to install Type::Tiny"
---

<p>Type::Tiny::Manual::Installation – how to install Type::Tiny</p> <h2>MANUAL</h2>
<p>Installing Type-Tiny should be straightforward.</p> <h3>Installation with cpanminus</h3>
<p>If you have cpanm, you only need one line:</p>

<pre>  % cpanm Type::Tiny
</pre>
<p>If you are installing into a system-wide directory, you may need to pass the &quot;-S&quot; flag to cpanm, which uses sudo to install the module:</p>

<pre>  % cpanm -S Type::Tiny
</pre> <h3>Installation with the CPAN Shell</h3>
<p>Alternatively, if your CPAN shell is set up, you should just be able to do:</p>

<pre>  % cpan Type::Tiny
</pre> <h3>Manual Installation</h3>
<p>As a last resort, you can manually install it. Download the tarball and unpack it.</p>
<p>Consult the file META.json for a list of pre-requisites. Install these first.</p>
<p>To build Type-Tiny:</p>

<pre>  % perl Makefile.PL
  % make &amp;&amp; make test
</pre>
<p>Then install it:</p>

<pre>  % make install
</pre>
<p>If you are installing into a system-wide directory, you may need to run:</p>

<pre>  % sudo make install
</pre> <h3>Dependencies</h3>
<p>Type::Tiny requires at least Perl 5.8.1, though certain Unicode-related features (e.g. non-ASCII type constraint names) may work better in newer versions of Perl.</p>
<p>Type::Tiny requires Exporter::Tiny, a module that was previously bundled in this distribution, but has since been spun off as a separate distribution. Don't worry - it's quick and easy to install.</p>
<p>At run-time, Type::Tiny also requires the following Perl modules: B, B::Deparse, Carp, Data::Dumper, Scalar::Util, Text::Balanced, overload, strict, and warnings. All of these come bundled with Perl itself.</p>
<p>Certain features require additional modules. Stack traces on exceptions require Devel::StackTrace. The Reply::Plugin::TypeTiny plugin for Reply requires Reply (obviously).</p>
<p>Type::Tiny::XS is not required, but if available provides a speed boost for some type checks. (Setting the environment variable &quot;PERL_TYPE_TINY_XS&quot; to false, or setting &quot;PERL_ONLY&quot; to true will suppress the use of Type::Tiny::XS, even if it is available.)</p>
<p>The test suite additionally requires Test::More, Test::Fatal and Test::Requires. Test::More comes bundled with Perl, but if you are using a version of Perl older than 5.14, you will need to upgrade to at least Test::More version 0.96. Test::Requires and Test::Fatal (plus Try::Tiny which Test::Fatal depends on) are bundled with Type::Tiny in the &quot;inc&quot; directory, so you do not need to install them separately.</p>
<p>If using Type::Tiny in conjunction with Moo, then at least Moo 1.006000 is recommended. If using Type::Tiny with Moose, then at least Moose 2.0000 is recommended. If using Type::Tiny with Mouse, then at least Mouse 1.00 is recommended. Type::Tiny is mostly untested against older versions of these packages.</p>
<p><i>Type::Tiny and cperl</i></p>
<p>cperl &lt;http://perl11.org/cperl/&gt; is an extended version of Perl with various incompatible changes from the official Perl 5 releases.</p>
<p>As of Type::Tiny 1.010001, cperl is a supported platform for Type::Tiny with some caveats. At the time of writing, Moose will not install on the latest cperl releases, so using Type::Tiny with Moose on cperl is untested. Moo can be forced to install, and Type::Tiny is verified to work with Moo on cperl. cperl not only enables a new warnings category called &quot;shadow&quot; (which is good; they're potentially useful) but switches on shadow warnings by default (which is annoying). Type::Tiny does not (and likely will never) attempt to work around these warnings. If the warnings bother you, you should be able to catch them using $SIG{__WARN__}. Certain features of Eval::TypeTiny are broken under cperl, but they're not thought to have any practical effect on Type::Tiny or its other bundled modules.</p> <h2>NEXT STEPS</h2>
<p>Here's your next step:</p>
<dl> 
<dt>•</dt> 
<dd>Type::Tiny::Manual::UsingWithMoo <p>Basic use of Type::Tiny with Moo, including attribute type constraints, parameterized type constraints, coercions, and method parameter checking.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2013-2014, 2017-2025 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
