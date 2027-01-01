---
title: "Test::Kwalitee(3)"
name: "test-kwalitee"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-kwalitee/"
description: "Test::Kwalitee – Test the Kwalitee of a distribution before you release it"
---

<p>Test::Kwalitee – Test the Kwalitee of a distribution before you release it</p> <h2>VERSION</h2>
<p>version 1.28</p> <h2>SYNOPSIS</h2>
<p>In a separate test file:</p><pre><code>  use Test::More;
  use strict;
  use warnings;
  BEGIN {
      plan skip_all =&gt; 'these tests are for release candidate testing'
          unless $ENV{RELEASE_TESTING};
  }
  use Test::Kwalitee 'kwalitee_ok';
  kwalitee_ok();
  done_testing;</code></pre><h2>DESCRIPTION</h2>
<p>Kwalitee is an automatically-measurable gauge of how good your software is. That's very different from quality, which a computer really can't measure in a general sense. (If you can, you've solved a hard problem in computer science.)</p>
<p>In the world of the CPAN, the CPANTS project (CPAN Testing Service; also a funny acronym on its own) measures Kwalitee with several metrics. If you plan to release a distribution to the CPAN -- or even within your own organization -- testing its Kwalitee before creating a release can help you improve your quality as well.</p>
<p>&quot;Test::Kwalitee&quot; and a short test file will do this for you automatically.</p> <h2>USAGE</h2>
<p>Create a test file as shown in the synopsis. Run it. It will run all of the potential Kwalitee tests on the current distribution, if possible. If any fail, it will report those as regular diagnostics.</p>
<p>If you ship this test, it will not run for anyone else, because of the &quot;RELEASE_TESTING&quot; guard. (You can omit this guard if you move the test to xt/release/, which is not run automatically by other users.)</p> <h2>FUNCTIONS</h2> <h3>kwalitee_ok</h3>
<p>With no arguments, runs all standard metrics.</p>
<p>To run only a handful of tests, pass their name(s) to the &quot;kwalitee_ok&quot; function:</p>

<pre>  kwalitee_ok(qw( use_strict has_tests ));
</pre>
<p>To disable a test, pass its name with a leading minus (&quot;-&quot;):</p>

<pre>  kwalitee_ok(qw( -use_strict has_readme ));
</pre> <h2>BACK-COMPATIBILITY MODE</h2>
<p>Previous versions of this module ran tests directly via the &quot;import&quot; sub, like so:</p>

<pre>    use Test::Kwalitee;
    # and that's it!
</pre>
<p>...but this is problematic if you need to perform some setup first, as you would need to do that in a &quot;BEGIN&quot; block, or manually call &quot;import&quot;. This is messy!</p>
<p>However, this calling path is still available, e.g.:</p>

<pre>  use Test::Kwalitee tests =&gt; [ qw( use_strict has_tests ) ];
</pre> <h2>METRICS</h2>
<p>The list of each available metric currently available on your system can be obtained with the &quot;kwalitee-metrics&quot; command (with descriptions, if you pass &quot;--verbose&quot; or &quot;-v&quot;, but as of Module::CPANTS::Analyse 0.97_03, the tests include:</p>
<ul> <li>has_abstract_in_pod <p>Does the main module have a &quot;=head1 NAME&quot; section with a short description of the distribution?</p> </li> <li>has_buildtool <p>Does the distribution have a build tool file?</p> </li> <li>has_changelog <p>Does the distribution have a changelog?</p> </li> <li>has_humanreadable_license <p>Is there a &quot;LICENSE&quot; section in documentation, and/or a <i>LICENSE</i> file present?</p> </li> <li>has_license_in_source_file <p>Is there license information in any of the source files?</p> </li> <li>has_manifest <p>Does the distribution have a <i>MANIFEST</i>?</p> </li> <li>has_meta_yml <p>Does the distribution have a <i>META.yml</i> file?</p> </li> <li>has_readme <p>Does the distribution have a <i>README</i> file?</p> </li> <li>has_tests <p>Does the distribution have tests?</p> </li> <li>manifest_matches_dist <p>Do the <i>MANIFEST</i> and distribution contents match?</p> </li> <li>meta_json_conforms_to_known_spec <p>Does META.json conform to the recognised META.json specification? (For specs see CPAN::Meta::Spec)</p> </li> <li>meta_json_is_parsable <p>Can the <i>META.json</i> be parsed?</p> </li> <li>meta_yml_conforms_to_known_spec <p>Does META.yml conform to any recognised META.yml specification? (For specs see &lt;http://module-build.sourceforge.net/META-spec-current.html&gt;)</p> </li> <li>meta_yml_is_parsable <p>Can the <i>META.yml</i> be parsed?</p> </li> <li>no_broken_auto_install <p>Is the distribution using an old version of Module::Install? Versions of Module::Install prior to 0.89 do not detect correctly that &quot;CPAN&quot;/&quot;CPANPLUS&quot; shell is used.</p> </li> <li>no_broken_module_install <p>Does the distribution use an obsolete version of Module::Install? Versions of Module::Install prior to 0.61 might not work on some systems at all. Additionally if the <i>Makefile.PL</i> uses the &quot;auto_install()&quot; feature, you need at least version 0.64. Also, 1.04 is known to be broken.</p> </li> <li>no_symlinks <p>Does the distribution have no symlinks?</p> </li> <li>use_strict <p>Does the distribution files all use strict?</p> </li>
</ul> <h2>ACKNOWLEDGEMENTS</h2>
<p>With thanks to CPANTS and Thomas Klausner, as well as test tester Chris Dolan.</p> <h2>SEE ALSO</h2>
<ul> <li>kwalitee-metrics (in this distribution)</li> <li>Module::CPANTS::Analyse</li> <li>App::CPANTS::Lint</li> <li>Test::Kwalitee::Extra</li> <li>Dist::Zilla::Plugin::Test::Kwalitee</li> <li>Dist::Zilla::Plugin::Test::Kwalitee::Extra</li> <li>Dist::Zilla::App::Command::kwalitee</li>
</ul> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Test-Kwalitee&gt; (or bug-Test-Kwalitee@rt.cpan.org &lt;mailto:bug-Test-Kwalitee@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://lists.perl.org/list/perl-qa.html&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#perl&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#perl-qa&gt;.</p> <h2>AUTHORS</h2>
<ul> <li>chromatic &lt;chromatic@wgz.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li>
</ul> <h2>CONTRIBUTORS</h2>
<ul> <li>David Steinbrunner &lt;dsteinbrunner@pobox.com&gt;</li> <li>Gavin Sherlock &lt;sherlock@cpan.org&gt;</li> <li>Kenichi Ishigaki &lt;ishigaki@cpan.org&gt;</li> <li>Nathan Haigh &lt;nathanhaigh@ukonline.co.uk&gt;</li> <li>Zoffix Znet &lt;cpan@zoffix.com&gt;</li> <li>Daniel Perrett &lt;perrettdl@googlemail.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2005 by chromatic.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
