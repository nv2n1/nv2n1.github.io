---
title: "Perl::Critic::TestUtils(3)"
name: "perl-critic-testutils"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-testutils/"
description: "Perl::Critic::TestUtils – Utility functions for testing new Policies."
---

<p>Perl::Critic::TestUtils – Utility functions for testing new Policies.</p> <h2>INTERFACE SUPPORT</h2>
<p>This is considered to be a public module. Any changes to its interface will go through a deprecation cycle.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Perl::Critic::TestUtils qw(critique pcritique fcritique);
    my $code = '&lt;&lt;END_CODE';
    package Foo::Bar;
    $foo = frobulator();
    $baz = $foo ** 2;
    1;
    END_CODE
    # Critique code against all loaded policies...
    my $perl_critic_config = { -severity =&gt; 2 };
    my $violation_count = critique( \$code, $perl_critic_config);
    # Critique code against one policy...
    my $custom_policy = 'Miscellanea::ProhibitFrobulation'
    my $violation_count = pcritique( $custom_policy, \$code );
    # Critique code against one filename-related policy...
    my $custom_policy = 'Modules::RequireFilenameMatchesPackage'
    my $violation_count = fcritique( $custom_policy, \$code, 'Foo/Bar.pm' );</code></pre><h2>DESCRIPTION</h2>
<p>This module is used by Perl::Critic only for self-testing. It provides a few handy subroutines for testing new Perl::Critic::Policy modules. Look at the test programs that ship with Perl::Critic for more examples of how to use these subroutines.</p> <h2>EXPORTS</h2>
<dl> 
<dt>assert_version( $version )</dt> 
<dd>Asserts that the $version passed matches the version of Perl::Critic.</dd> 
<dt><b>block_perlcriticrc()</b></dt> 
<dd>If a user has a <i>~/.perlcriticrc</i> file, this can interfere with testing. This handy method disables the search for that file -- simply call it at the top of your <i>.t</i> program. Note that this is not easily reversible, but that should not matter.</dd> 
<dt>critique_with_violations( $code_string_ref, $config_ref )</dt> 
<dd>Test a block of code against the specified Perl::Critic::Config instance (or &quot;undef&quot; for the default). Returns the violations that occurred.</dd> 
<dt>critique( $code_string_ref, $config_ref )</dt> 
<dd>Test a block of code against the specified Perl::Critic::Config instance (or &quot;undef&quot; for the default). Returns the number of violations that occurred.</dd> 
<dt>pcritique_with_violations( $policy_name, $code_string_ref, $config_ref )</dt> 
<dd>Like critique_with_violations(), but tests only a single policy instead of the whole bunch.</dd> 
<dt>pcritique( $policy_name, $code_string_ref, $config_ref )</dt> 
<dd>Like critique(), but tests only a single policy instead of the whole bunch.</dd> 
<dt>fcritique_with_violations( $policy_name, $code_string_ref, $filename, $config_ref )</dt> 
<dd>Like pcritique_with_violations(), but pretends that the code was loaded from the specified filename. This is handy for testing policies like &quot;Modules::RequireFilenameMatchesPackage&quot; which care about the filename that the source derived from. <p>The $filename parameter must be a relative path, not absolute. The file and all necessary subdirectories will be created via File::Temp and will be automatically deleted.</p> </dd> 
<dt>fcritique( $policy_name, $code_string_ref, $filename, $config_ref )</dt> 
<dd>Like pcritique(), but pretends that the code was loaded from the specified filename. This is handy for testing policies like &quot;Modules::RequireFilenameMatchesPackage&quot; which care about the filename that the source derived from. <p>The $filename parameter must be a relative path, not absolute. The file and all necessary subdirectories will be created via File::Temp and will be automatically deleted.</p> </dd> 
<dt>subtests_in_tree( $dir )</dt> 
<dd>Searches the specified directory recursively for <i>.run</i> files. Each one found is parsed and a hash-of-list-of-hashes is returned. The outer hash is keyed on policy short name, like &quot;Modules::RequireEndWithOne&quot;. The inner hash specifies a single test to be handed to pcritique() or fcritique(), including the code string, test name, etc. See below for the syntax of the <i>.run</i> files.</dd> 
<dt><b>should_skip_author_tests()</b></dt> 
<dd>Answers whether author tests should run.</dd> 
<dt><b>get_author_test_skip_message()</b></dt> 
<dd>Returns a string containing the message that should be emitted when a test is skipped due to it being an author test when author tests are not enabled.</dd> 
<dt><b>starting_points_including_examples()</b></dt> 
<dd>Returns a list of the directories contain code that needs to be tested when it is desired that the examples be included.</dd> 
<dt><b>bundled_policy_names()</b></dt> 
<dd>Returns a list of Policy packages that come bundled with this package. This functions by searching <i>MANIFEST</i> for <i>lib/Perl/Critic/Policy/*.pm</i> and converts the results to package names.</dd> 
<dt>names_of_policies_willing_to_work( %configuration )</dt> 
<dd>Returns a list of the packages of policies that are willing to function on the current system using the specified configuration.</dd>
</dl> <h2><i>.run</i> file information</h2>
<p>Testing a policy follows a very simple pattern:</p>

<pre>    * Policy name
        * Subtest name
        * Optional parameters
        * Number of failures expected
        * Optional exception expected
        * Optional filename for code
</pre>
<p>Each of the subtests for a policy is collected in a single <i>.run</i> file, with test properties as comments in front of each code block that describes how we expect Perl::Critic to react to the code. For example, say you have a policy called Variables::ProhibitVowels:</p>

<pre>    (In file t/Variables/ProhibitVowels.run)
    ## name Basics
    ## failures 1
    ## cut
    my $vrbl_nm = 'foo';    # Good, vowel-free name
    my $wango = 12;         # Bad, pronouncable name
    ## name Sometimes Y
    ## failures 1
    ## cut
    my $yllw = 0;       # &quot;y&quot; not a vowel here
    my $rhythm = 12;    # But here it is
</pre>
<p>These are called &quot;subtests&quot;, and two are shown above. The beauty of incorporating multiple subtests in a file is that the <i>.run</i> is itself a (mostly) valid Perl file, and not hidden in a HEREDOC, so your editor's color-coding still works, and it is much easier to work with the code and the POD.</p>
<p>If you need to pass any configuration parameters for your subtest, do so like this:</p>

<pre>    ## parms { allow_y =&gt; '0' }
</pre>
<p>Note that all the values in this hash must be strings because that's what Perl::Critic will hand you from a <i>.perlcriticrc</i>.</p>
<p>If it's a TODO subtest (probably because of some weird corner of PPI that we exercised that Adam is getting around to fixing, right?), then make a &quot;##TODO&quot; entry.</p>

<pre>    ## TODO Should pass when PPI 1.xxx comes out
</pre>
<p>If the code is expected to trigger an exception in the policy, indicate that like so:</p>

<pre>    ## error 1
</pre>
<p>If you want to test the error message, mark it with &quot;/.../&quot; to indicate a like() test:</p>

<pre>    ## error /Can't load Foo::Bar/
</pre>
<p>If the policy you are testing cares about the filename of the code, you can indicate that &quot;fcritique&quot; should be used like so (see &quot;fcritique&quot; for more details):</p>

<pre>    ## filename lib/Foo/Bar.pm
</pre>
<p>The value of &quot;parms&quot; will get &quot;eval&quot;ed and passed to pcritique(), so be careful.</p>
<p>In general, a subtest document runs from the &quot;## cut&quot; that starts it to either the next &quot;## name&quot; or the end of the file. In very rare circumstances you may need to end the test document earlier. A second &quot;## cut&quot; will do this. The only known need for this is in <i>t/Miscellanea/RequireRcsKeywords.run</i>, where it is used to prevent the RCS keywords in the file footer from producing false positives or negatives in the last test.</p>
<p>Note that nowhere within the <i>.run</i> file itself do you specify the policy that you're testing. That's implicit within the filename.</p> <h2>BUGS AND CAVEATS AND TODO ITEMS</h2>
<p>Test that we have a t/*/*.run for each lib/*/*.pm</p>
<p>Allow us to specify the nature of the failures, and which one. If there are 15 lines of code, and six of them fail, how do we know they're the right six?</p> <h2>AUTHOR</h2>
<p>Chris Dolan &lt;cdolan@cpan.org&gt; and the rest of the Perl::Critic team.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005-2023 Chris Dolan.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
