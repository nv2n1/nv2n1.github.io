---
title: "Test::HasVersion(3)"
name: "test-hasversion"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-hasversion/"
description: "Test::HasVersion – Check Perl modules have version numbers"
---

<p>Test::HasVersion – Check Perl modules have version numbers</p> <h2>SYNOPSIS</h2>
<p>"Test::HasVersion" lets you check a Perl module has a version number in a "Test::Simple" fashion.</p><pre><code>  use Test::HasVersion tests =&gt; 1;
  pm_version_ok("M.pm", "Valid version");</code></pre><p>Module authors can include the following in a t/has_version.t file and let "Test::HasVersion" find and check all installable PM files in a distribution.</p><pre><code>  use Test::More;
  eval "use Test::HasVersion";
  plan skip_all =&gt; 
       'Test::HasVersion required for testing for version numbers' if $@;
  all_pm_version_ok();</code></pre><h2>DESCRIPTION</h2>
<p>Do you wanna check that every one of your Perl modules in a distribution has a version number? You wanna make sure you don't forget the brand new modules you just added? Well, that's the module you have been looking for. Use it!</p>
<p>Do you wanna check someone else's distribution to make sure the author have not committed the sin of leaving Perl modules without a version that can be used to tell if you have this or that feature? &quot;Test::HasVersion&quot; is also for you, nasty little fellow.</p>
<p>There's a script <i>test_version</i> which is installed with this distribution. You may invoke it from within the root directory of a distribution you just unpacked, and it will check every <i>.pm</i> file in the directory and under <i>lib/</i> (if any).</p>

<pre>  $ test_version
</pre>
<p>You may also provide directories and files as arguments.</p>

<pre>  $ test_version *.pm lib/ inc/
  $ test_version .
</pre>
<p>(Be warned that many Perl modules in a <i>t/</i> directory do not receive versions because they are not used outside the distribution.)</p>
<p>Ok. That's not a very useful module by now. But it will be. Wait for the upcoming releases.</p> <h3>FUNCTIONS</h3>
<dl> 
<dt>PRIVATE <b>_pm_version</b></dt> 
<dd> <pre>  $v = _pm_version($pm);
    </pre> <p>Parses a PM file and return what it thinks is $VERSION in this file. (Actually implemented with &quot;use ExtUtils::MakeMaker; MM-&gt;parse_version($file)&quot;.) $pm is the filename (eg., <i>lib/Data/Dumper.pm</i>).</p> </dd> 
<dt><b>pm_version_ok</b></dt> 
<dd> <pre>  pm_version_ok('Module.pm');
  pm_version_ok('M.pm', 'Has valid version');
    </pre> <p>Checks to see if the given file has a valid version. Actually a valid version number is defined and not equal to 'undef' (the string) which is return by &quot;_pm_version&quot; if a version cannot be determined.</p> </dd> 
<dt><b>all_pm_version_ok</b></dt> 
<dd> <pre>  all_pm_version_ok();
  all_pm_version_ok(@PM_FILES);
    </pre> <p>Checks every given file and <i>.pm</i> files found under given directories to see if they provide valid version numbers. If no argument is given, it defaults to check every file <i>*.pm</i> in the current directory and recurses under the <i>lib/</i> directory (if it exists).</p> <p>If no test plan was setted, &quot;Test::HasVersion&quot; will set one after computing the number of files to be tested. Otherwise, the plan is left untouched.</p> </dd> 
<dt>PRIVATE <b>_list_pm_files</b></dt> 
<dd> <pre>  @pm_files = _list_pm_files(@dirs);
    </pre> <p>Returns all PM files under the given directories.</p> </dd> 
<dt><b>all_pm_files</b></dt> 
<dd> <pre>  @files = all_pm_files()
  @files = all_pm_files(@files_and_dirs);
    </pre> <p>Implements finding the Perl modules according to the semantics of the previous function &quot;all_pm_version_ok&quot;.</p> </dd>
</dl> <h2>USAGE</h2>
<p>Other usage patterns besides the ones given in the synopsis.</p>

<pre>  use Test::More tests =&gt; $num_tests;
  use Test::HasVersion;
  pm_version_ok($file1);
  pm_version_ok($file2);
</pre>
<p>Obviously, you can't plan twice.</p>

<pre>  use Test::More;
  use Test::HasVersion;
  plan tests =&gt; $num_tests;
  pm_version_ok($file);
</pre>
<p>&quot;plan&quot; comes from &quot;Test::More&quot;.</p>

<pre>  use Test::More;
  use Test::HasVersion;
  plan 'no_plan';
  pm_version_ok($file);
</pre>
<p>&quot;no_plan&quot; is ok either.</p> <h2>SEE ALSO</h2>
<pre>  Test::Version
</pre>
<p>Please reports bugs via CPAN RT, http://rt.cpan.org/NoAuth/Bugs.html?Dist=Test-HasVersion</p> <h2>AUTHOR</h2>
<p>A. R. Ferreira, &lt;ferreira@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2006, 2016 by Adriano R. Ferreira</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
