---
title: "Test::Prereq(3)"
name: "test-prereq"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-prereq/"
description: "Test::Prereq – check if Makefile.PL has the right pre-requisites"
---

<p>Test::Prereq – check if Makefile.PL has the right pre-requisites</p> <h2>SYNOPSIS</h2>
<pre><code>        # if you use Makefile.PL
        use Test::More;
        eval "use Test::Prereq";
        plan skip_all =&gt; "Test::Prereq required to test dependencies" if $@;
        prereq_ok();
        # if you use Module::Build
        use Test::More;
        eval "use Test::Prereq::Build";
        plan skip_all =&gt; "Test::Prereq::Build required to test dependencies" if $@;
        prereq_ok();
        # or from the command line for a one-off check
        perl -MTest::Prereq -eprereq_ok
    #The prerequisites test take quite some time so the following construct is
    #recommended for non-author testers
        use Test::More;
        eval "use Test::Prereq::Build";
        my $msg;
        if ($@) {
            $msg = 'Test::Prereq::Build required to test dependencies';
        } elsif (not $ENV{TEST_AUTHOR}) {
            $msg = 'Author test.  Set $ENV{TEST_AUTHOR} to a true value to run.';
        }
        plan skip_all =&gt; $msg if $msg;
        prereq_ok();</code></pre><h2>DESCRIPTION</h2>
<p>The prereq_ok() function examines the modules it finds in <i>blib/lib/</i>, <i>blib/script</i>, and the test files it finds in <i>t/</i> (and <i>test.pl</i>). It figures out which modules they use and compares that list of modules to those in the &quot;PREREQ_PM&quot; section of <i>Makefile.PL</i>.</p>
<p>If you use &quot;Module::Build&quot; instead, see Test::Prereq::Build instead.</p> <h3>Warning about redefining ExtUtils::MakeMaker::WriteMakefile</h3>
<p>&quot;Test::Prereq&quot; has its own version of &quot;ExtUtils::MakeMaker::WriteMakefile&quot; so it can run the <i>Makefile.PL</i> and get the argument list of that function. You may see warnings about this.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>prereq_ok( [ NAME [, SKIP_ARRAY] ] )</dt> 
<dd>Tests <i>Makefile.PL</i> to ensure all non-core module dependencies are in &quot;PREREQ_PM&quot;. If you haven't set a testing plan already, prereq_ok() creates a plan of one test. <p>Valid versions come from &quot;Module::CoreList&quot; (which uses $]).</p>  <pre>        #!/usr/bin/perl
        use Module::CoreList;
        print map &quot;$_\n&quot;, sort keys %Module::CoreList::version;
    </pre> <p>&quot;prereq_ok&quot; attempts to remove modules found in <i>lib/</i> and libraries found in <i>t/</i> from the reported prerequisites.</p> <p>The optional third argument is an array reference to a list of names that &quot;prereq_ok&quot; should ignore. You might want to use this if your tests do funny things with &quot;require&quot;.</p> <p>Versions prior to 1.038 would use CPAN.pm to virtually include prerequisites in distributions that you declared explicitly. This isn't really a good idea. Some modules have moved to different distributions, so you should just specify all the modules that you use instead of relying on a particular distribution to provide them. Not only that, expanding distributions with CPAN.pm takes forever.</p> <p>If you want the old behavior, set the &quot;TEST_PREREQ_EXPAND_WITH_CPAN&quot; environment variable to a true value.</p> </dd>
</dl> <h2>TO DO</h2>
<ul> <li>set up a couple fake module distributions to test</li> <li>warn about things that show up in &quot;PREREQ_PM&quot; unnecessarily</li>
</ul> <h2>SOURCE AVAILABILITY</h2>
<p>This source is in Github:</p>

<pre>        http://github.com/briandfoy/test-prereq
</pre> <h2>CONTRIBUTORS</h2>
<p>Many thanks to:</p>
<p>Andy Lester, Slavin Rezić, Randal Schwartz, Iain Truskett, Dylan Martin</p> <h2>AUTHOR</h2>
<p>brian d foy, &quot;&lt;briandfoy@pobox.com&gt;&quot;</p> <h2>COPYRIGHT and LICENSE</h2>
<p>Copyright © 2002-2025, brian d foy &lt;briandfoy@pobox.com&gt;. All rights reserved. This software is available under the Artistic License 2.</p>
