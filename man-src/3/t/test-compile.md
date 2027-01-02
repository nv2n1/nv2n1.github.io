---
title: "Test::Compile(3)"
name: "test-compile"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-compile/"
description: "Test::Compile – Assert that your Perl files compile OK."
---

<p>Test::Compile – Assert that your Perl files compile OK.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Test::Compile qw();
    my $test = Test::Compile-&gt;new();
    $test-&gt;all_files_ok();
    $test-&gt;done_testing();</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Test::Compile&quot; lets you check the whether your perl modules and scripts compile properly, results are reported in standard &quot;Test::Simple&quot; fashion.</p>
<p>The basic usage - as shown above, will locate your perl files and test that they all compile.</p>
<p>Module authors can (and probably should) include the following in a <i>t/00-compile.t</i> file and have &quot;Test::Compile&quot; automatically find and check all Perl files in a module distribution:</p>

<pre>    #!perl
    use strict;
    use warnings;
    use Test::Compile qw();
    
    my $test = Test::Compile-&gt;new();
    $test-&gt;all_files_ok();
    $test-&gt;done_testing();
</pre> <h2>METHODS</h2>
<dl> 
<dt>new()</dt> 
<dd>The constructor, which actually returns a Test::Compile::Internal object. This gives you access to all the methods provided by &quot;Test::Compile::Internal&quot;, including those listed below.</dd> 
<dt>all_files_ok(@dirs)</dt> 
<dd>Looks for perl files and tests them all for compilation errors. <p>See &quot;all_files_ok(@dirs)&quot; in Test::Compile::Internal for the full documentation.</p> </dd> 
<dt>done_testing()</dt> 
<dd>Declares that you are done testing, no more tests will be run after this point.</dd> 
<dt>diag(@msgs)</dt> 
<dd>Prints out the given @msgs. Like print, arguments are simply appended together. <p>Output will be indented and marked with a # so as not to interfere with test output. A newline will be put on the end if there isn't one already.</p> <p>We encourage using this rather than calling print directly.</p> </dd> 
<dt>skip($reason)</dt> 
<dd>Skips the current test, reporting the $reason.</dd>
</dl> <h2>FUNCTIONS</h2>
<p>The use of the following functions is deprecated and strongly discouraged.</p>
<p>Instead, you should use the object oriented interface described in the &quot;SYNOPSIS&quot; and in Test::Compile::Internal.</p>
<p>They are automatically exported to your namespace, which is no longer considered best practise. At some stage in the future, this will stop and you'll have to import them explicitly to keep using them.</p>
<p>The object oriented methods also provide a more consistent interface. For example: all_pm_files_ok() calls the plan() function - so you can't call multiple test functions in the same test file.</p>
<dl> 
<dt>all_pm_files_ok(@files)</dt> 
<dd><b>This function is deprecated</b>. Please use &quot;all_pm_files_ok(@dirs)&quot; in Test::Compile::Internal instead. It's pretty much the same, except it doesn't call the plan() function. <p>Checks all the perl module files it can find for compilation errors.</p> <p>It uses all_pm_files(@files) to find the perl module files.</p> <p>It also calls the plan() function for you (one test for each module), so you can't have already called plan(). Unfortunately, this also means you can't use this function with all_pl_files_ok(). If this is a problem you should really be using the object oriented interface.</p> <p>Returns true if all Perl module files are ok, or false if any fail.</p> </dd> 
<dt>all_pl_files_ok(@files)</dt> 
<dd><b>This function is deprecated</b>. Please use &quot;all_pl_files_ok(@dirs)&quot; in Test::Compile::Internal instead. It's pretty much the same, except it doesn't call the plan() function. <p>Checks all the perl script files it can find for compilation errors.</p> <p>It uses all_pl_files(@files) to find the perl script files.</p> <p>It also calls the plan() function for you (one test for each script), so you can't have already called &quot;plan&quot;. Unfortunately, this also means you can't use this function with all_pm_files_ok(). If this is a problem you should really be using the object oriented interface.</p> <p>Returns true if all Perl script files are ok, or false if any fail.</p> </dd> 
<dt>&quot;pm_file_ok($filename, $testname)&quot;</dt> 
<dd><b>This function is deprecated</b>. Please use &quot;all_pm_files_ok(@dirs)&quot; in Test::Compile::Internal instead. It's pretty much the same, except it won't allow you to specify a test name, and it can handle more than one file at a time. <p>pm_file_ok() will okay the test if $filename compiles as a perl module.</p> <p>The optional second argument $testname is the name of the test. If it is omitted, pm_file_ok() chooses a default test name Compile test for $filename.</p> </dd> 
<dt>&quot;pl_file_ok($filename, $testname)&quot;</dt> 
<dd><b>This function is deprecated</b>. Please use &quot;all_pl_files_ok(@dirs)&quot; in Test::Compile::Internal instead. It's pretty much the same, except you can't specify a test name, and it can handle more than one file at a time. <p>pl_file_ok() will okay the test if $filename compiles as a perl script. You need to give the path to the script relative to this distribution's base directory. So if you put your scripts in a 'top-level' directory called script the argument would be &quot;script/filename&quot;.</p> <p>The optional second argument $testname is the name of the test. If it is omitted, pl_file_ok() chooses a default test name Compile test for $filename.</p> </dd> 
<dt>all_pm_files(@dirs)</dt> 
<dd><b>This function is deprecated</b>. Please use &quot;all_pm_files(@dirs)&quot; in Test::Compile::Internal instead. <p>Returns a list of all the perl module files - that is, files ending in <i>.pm</i> - in <i>@dirs</i><i></i> and in directories below. If no directories are passed, it defaults to <i>blib</i> if <i>blib</i> exists, or else <i>lib</i> if not. Skips any files in <i>CVS</i>, <i>.svn</i>, or <i>.git</i> directories.</p> </dd> 
<dt>all_pl_files(@dirs)</dt> 
<dd><b>This function is deprecated</b>. Please use &quot;all_pl_files(@dirs)&quot; in Test::Compile::Internal instead. <p>Returns a list of all the perl script files - that is, any files in @dirs that either have a <i>.pl</i> extension, or have no extension and have a perl shebang line.</p> <p>If @dirs is undefined, it searches <i>script</i> if <i>script</i> exists, or else <i>bin</i> if <i>bin</i> exists.</p> <p>Skips any files in <i>CVS</i>, <i>.svn</i>, or <i>.git</i> directories.</p> </dd> 
<dt>all_files_ok(@dirs)</dt> 
<dd><b>This function is deprecated</b>. Please use &quot;all_files_ok(@dirs)&quot; in Test::Compile::Internal instead. <p>Checks all the perl files it can find for compilation errors.</p> <p>If @dirs is defined then it is taken as an array of directories to be searched for perl files, otherwise it searches some default locations - see &quot;all_pm_files(@dirs)&quot; and &quot;all_pl_files(@dirs)&quot;.</p> </dd>
</dl> <h2>AUTHORS</h2>
<p>Sagar R. Shah &quot;&lt;srshah@cpan.org&gt;&quot;, Marcel Grünauer, &quot;&lt;marcel@cpan.org&gt;&quot;, Evan Giles, &quot;&lt;egiles@cpan.org&gt;&quot;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2007-2023 by the authors.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Test::Compile::Internal provides the object oriented interface to (and the inner workings for) the Test::Compile functionality.</p>
<p>Test::Strict provides functions to ensure your perl files compile, with the added bonus that it will check you have used strict in all your files.</p>
<p>Test::LoadAllModules just handles modules, not script files, but has more fine-grained control.</p>
