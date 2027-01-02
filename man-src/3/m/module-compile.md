---
title: "Module::Compile(3)"
name: "module-compile"
section: "3"
letter: "m"
url: "/docs/linux/man/3-module-compile/"
description: "Module::Compile – Perl Module Compilation"
---

<p>Module::Compile – Perl Module Compilation</p> <h2>VERSION</h2>
<p>This document describes Module::Compile version <b>0.38</b>.</p> <h2>SYNOPSIS</h2>
<pre><code>    package Foo;
    use Module::Compile -base;
    sub pmc_compile {
        my ($class, $source) = @_;
        # Convert $source into (most likely Perl 5) $compiled_output
        return $compiled_output;
    }</code></pre><p>In "Bar.pm":</p><pre><code>    package Bar;
    use Foo;
    ...
    no Foo</code></pre><p>or (implied "no Foo;"):</p><pre><code>    package Bar;
    {
        use Foo;
        ...
    }</code></pre><p>To compile "Bar.pm" into "Bar.pmc":</p><pre><code>    perl -c Bar.pm</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a system for writing modules that <i>compile</i> other Perl modules.</p>
<p>Modules that use these compilation modules get compiled into some altered form the first time they are run. The result is cached into &quot;.pmc&quot; files.</p>
<p>Perl has native support for &quot;.pmc&quot; files. It always checks for them, before loading a &quot;.pm&quot; file.</p> <h2>EXAMPLE</h2>
<p>You can declare a &quot;v6.pm&quot; compiler with:</p>

<pre>    package v6;
    use Module::Compile -base;
    sub pmc_compile {
        my ($class, $source) = @_;
        # ... some way to invoke pugs and give p5 code back ...
    }
</pre>
<p>and use it like:</p>

<pre>    # MyModule.pm
    use v6-pugs;
    module MyModule;
    # ...some p6 code here...
    no v6;
    # ...back to p5 land...
</pre>
<p>On the first time this module is loaded, it will compile Perl 6 blocks into Perl 5 (as soon as the &quot;no v6&quot; line is seen), and merge it with the Perl 5 blocks, saving the result into a &quot;MyModule.pmc&quot; file.</p>
<p>The next time around, Perl 5 will automatically load &quot;MyModule.pmc&quot; when someone says &quot;use MyModule&quot;. On the other hand, Perl 6 can run MyModule.pm s a Perl 6 module just fine, as &quot;use v6-pugs&quot; and &quot;no v6&quot; both works in a Perl 6 setting.</p>
<p>The <b>v6.pm</b> module will also check if &quot;MyModule.pmc&quot; is up to date. If it is, then it will touch its timestamp so the &quot;.pmc&quot; is loaded on the next time.</p> <h2>BENEFITS</h2>
<p>Module::Compile compilers gives you the following benefits:</p>
<ul> <li>Ability to mix many source filterish modules in a much more sane manner. Module::Compile controls the compilation process, calling each compiler at the right time with the right data.</li> <li>Ability to ship precompiled modules without shipping Module::Compile and the compiler modules themselves.</li> <li>Easier debugging of compiled/filtered code. The &quot;.pmc&quot; has the real code you want to see.</li> <li>Zero additional runtime penalty after compilation, because &quot;perl&quot; has already been doing the &quot;.pmc&quot; check on every module load since 1999!</li>
</ul> <h2>PARSING AND DISPATCH</h2>
<p>NOTE: *** NOT FULLY IMPLEMENTED YET ***</p>
<p>Module::Compile attempts to make source filtering a sane process, by parsing up your module's source code into various blocks; so that by the time a compiler is called it only gets the source code that it should be looking at.</p>
<p>This section describes the rather complex algorithm that Module::Compile uses.</p>
<p>First, the source module is preprocessed to hide heredocs, since the content inside heredocs can possibly confuse further parsing.</p>
<p>Next, the source module is divided into a shallow tree of blocks:</p>

<pre>    PREAMBLE:
      (SUBROUTINE | BAREBLOCK | POD | PLAIN)S
    PACKAGES:
      PREFACE
      (SUBROUTINE | BAREBLOCK | POD | PLAIN)S
    DATA
</pre>
<p>All of these blocks begin and end on line boundaries. They are described as follows:</p>
<dl> 
<dt>PREAMBLE</dt> 
<dd>Lines before the first &quot;package&quot; statement.</dd> 
<dt>PACKAGES</dt> 
<dd>Lines beginning with a `package statement and continuing  <pre>    until the next `package` or `DATA` section.
    </pre> </dd> 
<dt>DATA</dt> 
<dd>The DATA section. Begins with the line &quot;__DATA__&quot; or <p>&quot;__END__&quot;.</p> </dd> 
<dt>SUBROUTINE</dt> 
<dd>A top level (not nested) subroutine. Ending '}' must be <p>on its own line in the first column.</p> </dd> 
<dt>BAREBLOCK</dt> 
<dd>A top level (not nested) code block. Ending '}' must be <p>on its own line in the first column.</p> </dd> 
<dt>POD</dt> 
<dd>Pod sections beginning with &quot;^=\w+&quot; and ending with &quot;=cut&quot;.</dd> 
<dt>PLAIN</dt> 
<dd>Lines not in SUBROUTINE, BAREBLOCK or POD.</dd> 
<dt>PREFACE</dt> 
<dd>Lines before the first block in a package.</dd>
</dl>
<p>Next, all the blocks are scanned for lines like:</p>

<pre>    use Foo qw'x y z';
    no Foo;
</pre>
<p>Where Foo is a Module::Compile subclass.</p>
<p>The lines within a given block between a &quot;use&quot; and &quot;no&quot; statement are marked to be passed to that compiler. The end of an inner block effectively acts as a &quot;no&quot; statement for any compile sections in that block. &quot;use&quot; statements in a PREFACE apply to all the code in a PACKAGE. &quot;use&quot; statements in a PREAMBLE apply to all the code in all PACKAGES.</p>
<p>After all the code has been parsed into blocks and the blocks have been marked for various compilers, Module::Compile dispatches the code blocks to the</p>

<pre>      compilers. It does so in a most specific to most general order.  So inner
      blocks get compiled first, then outer blocks.
</pre>
<p>A compiler may choose to declare that its result not be recompiled by some other containing parser. In this case the result of the compilation is replaced by a single line containing the hexadecimal digest of the result in double quotes followed by a semicolon. Like:</p>

<pre>    &quot;f1d2d2f924e986ac86fdf7b36c94bcdf32beec15&quot;;
</pre>
<p>The rationale of this is that random strings are usually left alone by compilers. After all the compilers have finished, the digest lines will be expanded again.</p>
<p>Every bit of the default process described above is overridable by various methods.</p> <h2>DISTRIBUTION SUPPORT</h2>
<p>Module::Install makes it terribly easy to prepare a module distribution with compiled .pmc files. See Module::Install::PMC. All you need to do is add this line to your Makefile.PL:</p>

<pre>    pmc_support;
</pre>
<p>Any of your distrbution's modules that use Module::Compile based modules will automatically be compiled into .pmc files and shipped with your distribtution precompiled. This means that people who install your module distribtution do not need to have the compilers installed themselves. So you don't need to make the compiler modules be prerequisites.</p> <h2>SEE ALSO</h2>
<ul> <li>Module::Install</li> <li>Module::Install::PMC</li>
</ul> <h2>AUTHORS</h2>
<ul> <li>Ingy döt Net &lt;ingy@cpan.org&gt;</li> <li>Audrey Tang &lt;audreyt@audreyt.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2006-2019. Ingy döt Net.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;http://www.perl.com/perl/misc/Artistic.html&gt;</p>
