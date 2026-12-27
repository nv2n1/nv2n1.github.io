---
title: "ExtUtils::MakeMaker::Tutorial(3)"
name: "extutils-makemaker-tutorial"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extutils-makemaker-tutorial/"
description: "ExtUtils::MakeMaker::Tutorial – Writing a module with MakeMaker"
---

<p>ExtUtils::MakeMaker::Tutorial – Writing a module with MakeMaker</p> <h2>SYNOPSIS</h2>
<pre><code>    use ExtUtils::MakeMaker;
    WriteMakefile(
        NAME            =&gt; 'Your::Module',
        VERSION_FROM    =&gt; 'lib/Your/Module.pm'
    );</code></pre><h2>DESCRIPTION</h2>
<p>This is a short tutorial on writing a simple module with MakeMaker. It's really not that hard.</p> <h3>The Mantra</h3>
<p>MakeMaker modules are installed using this simple mantra</p>

<pre>        perl Makefile.PL
        make
        make test
        make install
</pre>
<p>There are lots more commands and options, but the above will do it.</p> <h3>The Layout</h3>
<p>The basic files in a module look something like this.</p>

<pre>        Makefile.PL
        MANIFEST
        lib/Your/Module.pm
</pre>
<p>That's all that's strictly necessary. There's additional files you might want:</p>

<pre>        lib/Your/Other/Module.pm
        t/some_test.t
        t/some_other_test.t
        Changes
        README
        INSTALL
        MANIFEST.SKIP
        bin/some_program
</pre>
<dl> 
<dt>Makefile.PL</dt> 
<dd>When you run Makefile.PL, it makes a Makefile. That's the whole point of MakeMaker. The Makefile.PL is a simple program which loads ExtUtils::MakeMaker and runs the <b>WriteMakefile()</b> function to generate a Makefile. <p>Here's an example of what you need for a simple module:</p>  <pre>    use ExtUtils::MakeMaker;
    WriteMakefile(
        NAME            =&gt; 'Your::Module',
        VERSION_FROM    =&gt; 'lib/Your/Module.pm'
    );
    </pre> <p>NAME is the top-level namespace of your module. VERSION_FROM is the file which contains the $VERSION variable for the entire distribution. Typically this is the same as your top-level module.</p> </dd> 
<dt>MANIFEST</dt> 
<dd>A simple listing of all the files in your distribution.  <pre>        Makefile.PL
        MANIFEST
        lib/Your/Module.pm
    </pre> <p>File paths in a MANIFEST always use Unix conventions (ie. /) even if you're not on Unix.</p> <p>You can write this by hand or generate it with 'make manifest'.</p> <p>See ExtUtils::Manifest for more details.</p> </dd> 
<dt>lib/</dt> 
<dd>This is the directory where the .pm and .pod files you wish to have installed go. They are laid out according to namespace. So Foo::Bar is <i>lib/Foo/Bar.pm</i>.</dd> 
<dt>t/</dt> 
<dd>Tests for your modules go here. Each test filename ends with a .t. So <i>t/foo.t</i> 'make test' will run these tests. <p>Typically, the <i>t/</i> test directory is flat, with all test files located directly within it. However, you can nest tests within subdirectories, for example:</p>  <pre>    t/foo/subdir_test.t
    </pre> <p>To do this, you need to inform WriteMakefile() in your <i>Makefile.PL</i> file in the following fashion:</p>  <pre>    test =&gt; {TESTS =&gt; 't/*.t t/*/*.t'}
    </pre> <p>That will run all tests in <i>t/</i>, as well as all tests in all subdirectories that reside under <i>t/</i>. You can nest as deeply as makes sense for your project. Simply add another entry in the test location string. For example, to test:</p>  <pre>    t/foo/bar/subdir_test.t
    </pre> <p>You would use the following &quot;test&quot; directive:</p>  <pre>    test =&gt; {TESTS =&gt; 't/*.t t/*/*/*.t'}
    </pre> <p>Note that in the above example, tests in the first subdirectory will not be run. To run all tests in the intermediary subdirectory preceding the one the test files are in, you need to explicitly note it:</p>  <pre>    test =&gt; {TESTS =&gt; 't/*.t t/*/*.t t/*/*/*.t'}
    </pre> <p>You don't need to specify wildcards if you only want to test within specific subdirectories. The following example will only run tests in <i>t/foo</i>:</p>  <pre>    test =&gt; {TESTS =&gt; 't/foo/*.t'}
    </pre> <p>Tests are run from the top level of your distribution. So inside a test you would refer to ./lib to enter the lib directory, for example.</p> </dd> 
<dt>Changes</dt> 
<dd>A log of changes you've made to this module. The layout is free-form. Here's an example:  <pre>    1.01 Fri Apr 11 00:21:25 PDT 2003
        - thing() does some stuff now
        - fixed the wiggy bug in withit()
    1.00 Mon Apr  7 00:57:15 PDT 2003
        - &quot;Rain of Frogs&quot; now supported
    </pre> </dd> 
<dt>README</dt> 
<dd>A short description of your module, what it does, why someone would use it and its limitations. CPAN automatically pulls your README file out of the archive and makes it available to CPAN users, it is the first thing they will read to decide if your module is right for them.</dd> 
<dt>INSTALL</dt> 
<dd>Instructions on how to install your module along with any dependencies. Suggested information to include here:  <pre>    any extra modules required for use
    the minimum version of Perl required
    if only works on certain operating systems
    </pre> </dd> 
<dt>MANIFEST.SKIP</dt> 
<dd>A file full of regular expressions to exclude when using 'make manifest' to generate the MANIFEST. These regular expressions are checked against each file path found in the distribution (so you're matching against &quot;t/foo.t&quot; not &quot;foo.t&quot;). <p>Here's a sample:</p>  <pre>    ~$          # ignore emacs and vim backup files
    .bak$       # ignore manual backups
    \#          # ignore CVS old revision files and emacs temp files
    </pre> <p>Since # can be used for comments, # must be escaped.</p> <p>MakeMaker comes with a default MANIFEST.SKIP to avoid things like version control directories and backup files. Specifying your own will override this default.</p> </dd> 
<dt>bin/</dt> 

</dl> <h2>SEE ALSO</h2>
<p>perlmodstyle gives stylistic help writing a module.</p>
<p>perlnewmod gives more information about how to write a module.</p>
<p>There are modules to help you through the process of writing a module: ExtUtils::ModuleMaker, Module::Starter, Minilla::Tutorial, Dist::Milla::Tutorial, Dist::Zilla::Starter</p>
