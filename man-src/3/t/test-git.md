---
title: "Test::Git(3)"
name: "test-git"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-git/"
description: "Test::Git – Helper functions for test scripts using Git"
---

<p>Test::Git – Helper functions for test scripts using Git</p> <h2>SYNOPSIS</h2>
<pre><code>    use Test::More;
    use Test::Git;
    
    # check there is a git binary available, or skip all
    has_git();
    
    # check there is a minimum version of git available, or skip all
    has_git( '1.6.5' );
    
    # check the git we want to test has a minimum version, or skip all
    has_git( '1.6.5', { git =&gt; '/path/to/alternative/git' } );
    
    # normal plan
    plan tests =&gt; 2;
    
    # create a new, empty repository in a temporary location
    # and return a Git::Repository object
    my $r = test_repository();
    
    # clone an existing repository in a temporary location
    # and return a Git::Repository object
    my $c = test_repository( clone =&gt; [ $url ] );
    # run some tests on the repository
    ...</code></pre><h2>DESCRIPTION</h2>
<p>Test::Git provides a number of helpful functions when running test scripts that require the creation and management of a Git repository.</p> <h2>EXPORTED FUNCTIONS</h2> <h3>has_git</h3>
<pre>    has_git( $version, \%options );
</pre>
<p>Checks if there is a git binary available, or skips all tests.</p>
<p>If the optional $version argument is provided, also checks if the available git binary has a version greater or equal to $version.</p>
<p>This function also accepts an option hash of the same kind as those accepted by Git::Repository and Git::Repository::Command.</p>
<p>This function must be called before plan(), as it performs a <b>skip_all</b> if requirements are not met.</p>
<p>&quot;has_git&quot; is now <b>obsolete</b> and will print a warning when used. The &quot;test_requires_git&quot; function provided by the Test::Requires::Git module is a much more flexible replacement.</p>
<p>&quot;has_git&quot; will be removed in a future release.</p> <h3>test_repository</h3>
<pre>    test_repository( %options );
</pre>
<p>Creates a new empty git repository in a temporary location, and returns a Git::Repository object pointing to it.</p>
<p>This function takes options as a hash. Each key will influence a different part of the creation process.</p>
<p>The keys are:</p>
<dl> 
<dt>temp</dt> 
<dd>Array reference containing parameters to File::Temp &quot;tempdir&quot; function. <p>Default: &quot;&lt;[ CLEANUP =&quot; 1 ]&gt;&gt;</p> </dd> 
<dt>init</dt> 
<dd>Array reference containing parameters to &quot;git init&quot;. Must not contain the target directory parameter, which is provided by test_repository() (via File::Temp). <p>Default: &quot;[]&quot;</p> <p>The &quot;init&quot; option is only supported with Git versions higher or equal to 1.6.2.rc0.</p> </dd> 
<dt>clone</dt> 
<dd>Array reference containing parameters to &quot;git clone&quot;. Must not contain the target directory parameter, which is provided by test_repository() (via File::Temp). <p>Note that &quot;clone&quot; and &quot;init&quot; are mutually exclusive and that test_repository() will croak if both are provided. This option has no default value, since at least a Git URL must be provided to the &quot;clone&quot; option.</p> <p>The &quot;clone&quot; option is only supported with Git versions higher or equal to 1.6.2.rc0.</p> </dd> 
<dt>git</dt> 
<dd>Hash reference containing options for Git::Repository. <p>Default: &quot;{}&quot;</p> </dd>
</dl>
<p>This call is the equivalent of the default call with no options:</p>

<pre>    test_repository(
        temp =&gt; [ CLEANUP =&gt; 1 ],    # File::Temp::tempdir options
        init =&gt; [],                  # git init options
        git  =&gt; {},                  # Git::Repository options
    );
</pre>
<p>To create a <i>bare</i> repository:</p>

<pre>    test_repository( init =&gt; [ '--bare' ] );
</pre>
<p>To leave the repository in its location after the end of the test:</p>

<pre>    test_repository( temp =&gt; [ CLEANUP =&gt; 0 ] );
</pre>
<p>Note that since test_repository() uses &quot;git init&quot; to create the test repository, it requires at least Git version &quot;1.5.0.rc1&quot;.</p> <h2>AUTHOR</h2>
<p>Philippe Bruhat (BooK) &lt;book@cpan.org&gt;</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>The &quot;clone&quot; option and capability of test_repository() owes a lot to Nathan Nutter (NNUTTER), who wanted to be able to clone into a test repository.</p> <h2>SEE ALSO</h2>
<p>Test::Requires::Git.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2010-2016 Philippe Bruhat (BooK), all rights reserved.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
