---
title: "Test::Compile::Internal(3)"
name: "test-compile-internal"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-compile-internal/"
description: "Test::Compile::Internal – Assert that your Perl files compile OK."
---

<p>Test::Compile::Internal – Assert that your Perl files compile OK.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Test::Compile::Internal;
    my $test = Test::Compile::Internal-&gt;new();
    $test-&gt;all_files_ok();
    $test-&gt;done_testing();</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Test::Compile::Internal&quot; is an object oriented tool for testing whether your perl files compile.</p>
<p>It is primarily to provide the inner workings of &quot;Test::Compile&quot;, but it can also be used directly to test a CPAN distribution.</p> <h2>METHODS</h2>
<dl> 
<dt>new()</dt> 
<dd>A basic constructor, nothing special.</dd> 
<dt>all_files_ok(@search)</dt> 
<dd>Looks for perl files and tests them all for compilation errors. <p>If @search is defined then it is taken as an array of files or directories to be searched for perl files, otherwise it searches the default locations you'd expect to find perl files in a perl module - see &quot;all_pm_files&quot; and &quot;all_pl_files&quot; for details.</p> </dd> 
<dt>all_pm_files_ok(@search)</dt> 
<dd>Checks all the perl module files it can find for compilation errors. <p>If @search is defined then it is taken as an array of files or directories to be searched for perl files, otherwise it searches the default locations you'd expect to find perl files in a perl module - see &quot;all_pm_files&quot; for details.</p> </dd> 
<dt>all_pl_files_ok(@search)</dt> 
<dd>Checks all the perl program files it can find for compilation errors. <p>If @search is defined then it is taken as an array of directories to be searched for perl files, otherwise it searches some default locations - see &quot;all_pl_files&quot;.</p> </dd> 
<dt>verbose($verbose)</dt> 
<dd>An accessor to get/set the verbosity. The default value (undef) will suppress output unless the compilation fails. This is probably what you want. <p>If &quot;verbose&quot; is set to true, you'll get the output from 'perl -c'. If it's set to false, all diagnostic output is suppressed.</p> </dd> 
<dt>all_pm_files(@search)</dt> 
<dd>Searches for and returns a list of perl module files - that is, files with a <i>.pm</i> extension. <p>If you provide @search, it'll use that as a list of files to process, or directories to search for perl modules.</p> <p>If you don't provide &quot;search&quot;, it'll search for perl modules in the <i>blib/lib</i> directory (if that directory exists). Otherwise it'll search the <i>lib</i> directory.</p> <p>Skips any files in <i>CVS</i>, <i>.svn</i>, or <i>.git</i> directories.</p> </dd> 
<dt>all_pl_files(@search)</dt> 
<dd>Searches for and returns a list of perl script files - that is, any files that either have a case insensitive <i>.pl</i>, <i>.psgi</i> extension, or have no extension but have a perl shebang line. <p>If you provide @search, it'll use that as a list of files to process, or directories to search for perl scripts.</p> <p>If you don't provide &quot;search&quot;, it'll search for perl scripts in the <i>blib/script/</i> and <i>blib/bin/</i> directories if <i>blib</i> exists, otherwise it'll search the <i>script/</i> and <i>bin/</i> directories</p> <p>Skips any files in <i>CVS</i>, <i>.svn</i>, or <i>.git</i> directories.</p> </dd> 
<dt>pl_file_compiles($file)</dt> 
<dd>Returns true if $file compiles as a perl script.</dd> 
<dt>pm_file_compiles($file)</dt> 
<dd>Returns true if $file compiles as a perl module.</dd>
</dl> <h2>TEST METHODS</h2>
<p>&quot;Test::Compile::Internal&quot; encapsulates a &quot;Test::Builder&quot; object, and provides access to some of its methods.</p>
<dl> 
<dt>&quot;ok($test, $name)&quot;</dt> 
<dd>Your basic test. Pass if $test is true, fail if $test is false. Just like &quot;Test::Simple&quot;'s ok().</dd> 
<dt>done_testing()</dt> 
<dd>Declares that you got to the end of your test plan, no more tests will be run after this point.</dd> 
<dt>&quot;plan(tests =&gt; $count)&quot;</dt> 
<dd>Defines how many tests you plan to run.</dd> 
<dt>diag(@msgs)</dt> 
<dd>Prints out the given @msgs. Like print, arguments are simply appended together. <p>Output will be indented and marked with a # so as not to interfere with test output. A newline will be put on the end if there isn't one already.</p> <p>We encourage using this rather than calling print directly.</p> </dd> 
<dt>skip($reason)</dt> 
<dd>Skips the current test, reporting the $reason.</dd> 
<dt>skip_all($reason)</dt> 
<dd>Skips all the tests, using the given $reason. Exits immediately with 0.</dd>
</dl> <h2>AUTHORS</h2>
<p>Sagar R. Shah &quot;&lt;srshah@cpan.org&gt;&quot;, Marcel Grünauer, &quot;&lt;marcel@cpan.org&gt;&quot;, Evan Giles, &quot;&lt;egiles@cpan.org&gt;&quot;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2007-2023 by the authors.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Test::Strict provides functions to ensure your perl files compile, with the added bonus that it will check you have used strict in all your files.</p>
<p>Test::LoadAllModules just handles modules, not script files, but has more fine-grained control.</p>
