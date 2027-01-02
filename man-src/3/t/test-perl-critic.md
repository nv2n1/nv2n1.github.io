---
title: "Test::Perl::Critic(3)"
name: "test-perl-critic"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-perl-critic/"
description: "Test::Perl::Critic – Use Perl::Critic in test programs"
---

<p>Test::Perl::Critic – Use Perl::Critic in test programs</p> <h2>SYNOPSIS</h2>
<p>Test one file:</p><pre><code>  use Test::Perl::Critic;
  use Test::More tests =&gt; 1;
  critic_ok($file);</code></pre><p>Or test all files in one or more directories:</p><pre><code>  use Test::Perl::Critic;
  all_critic_ok($dir_1, $dir_2, $dir_N );</code></pre><p>Or test all files in a distribution:</p><pre><code>  use Test::Perl::Critic;
  all_critic_ok();</code></pre><p>Recommended usage for CPAN distributions:</p><pre><code>  use strict;
  use warnings;
  use File::Spec;
  use Test::More;
  use English qw(-no_match_vars);
  if ( not $ENV{TEST_AUTHOR} ) {
      my $msg = 'Author test.  Set $ENV{TEST_AUTHOR} to a true value to run.';
      plan( skip_all =&gt; $msg );
  }
  eval { require Test::Perl::Critic; };
  if ( $EVAL_ERROR ) {
     my $msg = 'Test::Perl::Critic required to criticise code';
     plan( skip_all =&gt; $msg );
  }
  my $rcfile = File::Spec-&gt;catfile( 't', 'perlcriticrc' );
  Test::Perl::Critic-&gt;import( -profile =&gt; $rcfile );
  all_critic_ok();</code></pre><h2>DESCRIPTION</h2>
<p>Test::Perl::Critic wraps the Perl::Critic engine in a convenient subroutine suitable for test programs written using the Test::More framework. This makes it easy to integrate coding-standards enforcement into the build process. For ultimate convenience (at the expense of some flexibility), see the criticism pragma.</p>
<p>If you have an large existing code base, you might prefer to use Test::Perl::Critic::Progressive, which allows you to clean your code incrementally instead of all at once..</p>
<p>If you'd like to try Perl::Critic without installing anything, there is a web-service available at &lt;http://perlcritic.com&gt;. The web-service does not support all the configuration features that are available in the native Perl::Critic API, but it should give you a good idea of what Perl::Critic can do.</p> <h2>SUBROUTINES</h2>
<dl> 
<dt>all_critic_ok( [ @FILES ] )</dt> 
<dd>Runs critic_ok() for all Perl files in the list of @FILES. If a file is actually a directory, then all Perl files beneath that directory (recursively) will be run through critic_ok(). If @FILES is empty or not given, then the <i>blib/</i> is used if it exists, and if not, then <i>lib/</i> is used. Returns true if all files are okay, or false if any file fails. <p>This subroutine emits its own test plan, so you do not need to specify the expected number of tests or call done_testing(). Therefore, &quot;all_critic_ok&quot; generally cannot be used in a test script that includes other sorts of tests.</p> <p>all_critic_ok() is also optimized to run tests in parallel over multiple cores (if you have them) so it is usually better to call this function than calling critic_ok() directly.</p> </dd> 
<dt>critic_ok( $FILE [, $TEST_NAME ] )</dt> 
<dd>Okays the test if Perl::Critic does not find any violations in $FILE. If it does, the violations will be reported in the test diagnostics. The optional second argument is the name of test, which defaults to &quot;Perl::Critic test for $FILE&quot;. <p>If you use this form, you should load Test::More and emit your own test plan first or call done_testing() afterwards.</p> </dd>
</dl> <h2>CONFIGURATION</h2>
<p>Perl::Critic is highly configurable. By default, Test::Perl::Critic invokes Perl::Critic with its default configuration. But if you have developed your code against a custom Perl::Critic configuration, you will want to configure Test::Perl::Critic to do the same.</p>
<p>Any arguments passed through the &quot;use&quot; pragma (or via &quot;Test::Perl::Critic-&gt;import()&quot; )will be passed into the Perl::Critic constructor. So if you have developed your code using a custom <i>~/.perlcriticrc</i> file, you can direct Test::Perl::Critic to use your custom file too.</p>

<pre>  use Test::Perl::Critic (-profile =&gt; 't/perlcriticrc');
  all_critic_ok();
</pre>
<p>Now place a copy of your own <i>~/.perlcriticrc</i> file in the distribution as <i>t/perlcriticrc</i>. Then, critic_ok() will be run on all Perl files in this distribution using this same Perl::Critic configuration. See the Perl::Critic documentation for details on the <i>.perlcriticrc</i> file format.</p>
<p>Any argument that is supported by the Perl::Critic constructor can be passed through this interface. For example, you can also set the minimum severity level, or include &amp; exclude specific policies like this:</p>

<pre>  use Test::Perl::Critic (-severity =&gt; 2, -exclude =&gt; ['RequireRcsKeywords']);
  all_critic_ok();
</pre>
<p>See the Perl::Critic documentation for complete details on its options and arguments.</p> <h2>DIAGNOSTIC DETAILS</h2>
<p>By default, Test::Perl::Critic displays basic information about each Policy violation in the diagnostic output of the test. You can customize the format and content of this information by using the &quot;-verbose&quot; option. This behaves exactly like the &quot;-verbose&quot; switch on the <i>perlcritic</i> program. For example:</p>

<pre>  use Test::Perl::Critic (-verbose =&gt; 6);
  #or...
  use Test::Perl::Critic (-verbose =&gt; '%f: %m at %l');
</pre>
<p>If given a number, Test::Perl::Critic reports violations using one of the predefined formats described below. If given a string, it is interpreted to be an actual format specification. If the &quot;-verbose&quot; option is not specified, it defaults to 3.</p>

<pre>    Verbosity     Format Specification
    -----------   -------------------------------------------------------
     1            &quot;%f:%l:%c:%m\n&quot;,
     2            &quot;%f: (%l:%c) %m\n&quot;,
     3            &quot;%m at %f line %l\n&quot;,
     4            &quot;%m at line %l, column %c.  %e.  (Severity: %s)\n&quot;,
     5            &quot;%f: %m at line %l, column %c.  %e.  (Severity: %s)\n&quot;,
     6            &quot;%m at line %l, near '%r'.  (Severity: %s)\n&quot;,
     7            &quot;%f: %m at line %l near '%r'.  (Severity: %s)\n&quot;,
     8            &quot;[%p] %m at line %l, column %c.  (Severity: %s)\n&quot;,
     9            &quot;[%p] %m at line %l, near '%r'.  (Severity: %s)\n&quot;,
    10            &quot;%m at line %l, column %c.\n  %p (Severity: %s)\n%d\n&quot;,
    11            &quot;%m at line %l, near '%r'.\n  %p (Severity: %s)\n%d\n&quot;
</pre>
<p>Formats are a combination of literal and escape characters similar to the way &quot;sprintf&quot; works. See String::Format for a full explanation of the formatting capabilities. Valid escape characters are:</p>

<pre>    Escape    Meaning
    -------   ----------------------------------------------------------------
    %c        Column number where the violation occurred
    %d        Full diagnostic discussion of the violation (DESCRIPTION in POD)
    %e        Explanation of violation or page numbers in PBP
    %F        Just the name of the logical file where the violation occurred.
    %f        Path to the logical file where the violation occurred.
    %G        Just the name of the physical file where the violation occurred.
    %g        Path to the physical file where the violation occurred.
    %l        Logical line number where the violation occurred
    %L        Physical line number where the violation occurred
    %m        Brief description of the violation
    %P        Full name of the Policy module that created the violation
    %p        Name of the Policy without the Perl::Critic::Policy:: prefix
    %r        The string of source code that caused the violation
    %C        The class of the PPI::Element that caused the violation
    %s        The severity level of the violation
</pre> <h2>CAVEATS</h2>
<p>Despite the convenience of using a test script to enforce your coding standards, there are some inherent risks when distributing those tests to others. Since you don't know which version of Perl::Critic the end-user has and whether they have installed any additional Policy modules, you can't really be sure that your code will pass the Test::Perl::Critic tests on another machine.</p>
<p><b>For these reasons, we strongly advise you to make your perlcritic tests</b> <b>optional, or exclude them from the distribution entirely.</b></p>
<p>The recommended usage in the &quot;SYNOPSIS&quot; section illustrates one way to make your <i>perlcritic.t</i> test optional. Another option is to put <i>perlcritic.t</i> and other author-only tests in a separate directory (<i>xt/</i> seems to be common), and then use a custom build action when you want to run them. Also, you should <b>not</b> list Test::Perl::Critic as a requirement in your build script. These tests are only relevant to the author and should not be a prerequisite for end-use.</p>
<p>See &lt;http://chrisdolan.net/talk/2005/11/14/private-regression-tests/&gt; for an interesting discussion about Test::Perl::Critic and other types of author-only regression tests.</p> <h2>FOR Dist::Zilla USERS</h2>
<p>If you use Test::Perl::Critic with Dist::Zilla, beware that some DZ plugins may mutate your code in ways that are not compliant with your Perl::Critic rules. In particular, the standard Dist::Zilla::Plugin::PkgVersion will inject a $VERSION declaration at the top of the file, which will violate Perl::Critic::Policy::TestingAndDebugging::RequireUseStrict. One solution is to use the Dist::Zilla::Plugin::OurPkgVersion which allows you to control where the $VERSION declaration appears.</p> <h2>EXPORTS</h2>
<pre>  critic_ok()
  all_critic_ok()
</pre> <h2>BUGS</h2>
<p>If you find any bugs, please submit them to &lt;https://github.com/Perl-Critic/Test-Perl-Critic/issues&gt;. Thanks.</p> <h2>SEE ALSO</h2>
<p>Module::Starter::PBP</p>
<p>Perl::Critic</p>
<p>Test::More</p> <h2>CREDITS</h2>
<p>Andy Lester, whose Test::Pod module provided most of the code and documentation for Test::Perl::Critic. Thanks, Andy.</p> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@thaljef.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005-2018 Jeffrey Ryan Thalhammer.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
