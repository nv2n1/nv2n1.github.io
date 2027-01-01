---
title: "Test::Perl::Critic::Policy(3)"
name: "test-perl-critic-policy"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-perl-critic-policy/"
description: "Test::Perl::Critic::Policy – A framework for testing your custom Policies"
---

<p>Test::Perl::Critic::Policy – A framework for testing your custom Policies</p> <h2>SYNOPSIS</h2>
<pre><code>    use Test::Perl::Critic::Policy qw&lt; all_policies_ok &gt;;
    # Assuming .run files are inside 't' directory...
    all_policies_ok()
    # Or if your .run files are in a different directory...
    all_policies_ok( '-test-directory' =&gt; 'run' );
    # And if you just want to run tests for some polices...
    all_policies_ok( -policies =&gt; ['Some::Policy', 'Another::Policy'] );
    # If you want your test program to accept short Policy names as
    # command-line parameters...
    #
    # You can then test a single policy by running
    # "perl -Ilib t/policy-test.t My::Policy".
    my %args = @ARGV ? ( -policies =&gt; [ @ARGV ] ) : ();
    all_policies_ok(%args);</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a framework for function-testing your custom Perl::Critic::Policy modules. Policy testing usually involves feeding it a string of Perl code and checking its behavior. In the old days, those strings of Perl code were mixed directly in the test script. That sucked.</p> <h2>IMPORTABLE SUBROUTINES</h2>
<dl> 
<dt>all_policies_ok('-test-directory' =&gt; $path, -policies =&gt; \@policy_names)</dt> 
<dd>Loads all the <i>*.run</i> files beneath the &quot;-test-directory&quot; and runs the tests. If &quot;-test-directory&quot; is not specified, it defaults to <i>t/</i>. &quot;-policies&quot; is an optional reference to an array of shortened Policy names. If &quot;-policies&quot; specified, only the tests for Policies that match one of the &quot;m/$POLICY_NAME/imx&quot; will be run.</dd>
</dl> <h2>CREATING THE *.run FILES</h2>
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
<p>Add <b>policy_ok()</b> method for running subtests in just a single TODO file.</p>
<p>Can users mark this entire test as TODO or SKIP, using the normal mechanisms?</p>
<p>Allow us to specify the nature of the failures, and which one. If there are 15 lines of code, and six of them fail, how do we know they're the right six?</p>
<p>Consolidate code from Perl::Critic::TestUtils and possibly deprecate some functions there.</p>
<p>Write unit tests for this module.</p>
<p>Test that we have a t/*/*.run for each lib/*/*.pm</p> <h2>AUTHOR</h2>
<p>Andy Lester, Jeffrey Ryan Thalhammer &lt;thaljef@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2009-2023 Andy Lester</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
