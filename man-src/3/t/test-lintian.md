---
title: "Test::Lintian(3)"
name: "test-lintian"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-lintian/"
description: "Test::Lintian – Check Lintian files for issues"
---

<p>Test::Lintian -- Check Lintian files for issues</p> <h2>SYNOPSIS</h2>
<pre><code> # file 1
 use Test::Lintian;
 use Test::More import =&gt; ['done_testing'];
 test_load_profiles('some/path');
 done_testing;
 # file 2
 use Test::Lintian;
 use Test::More import =&gt; ['done_testing'];
 load_profile_for_test('vendor/profile', 'some/path', '/usr/share/lintian');
 test_check_desc('some/path/checks');
 test_load_checks('some/path/checks');
 test_tags_implemented('some/path/checks');
 done_testing;</code></pre><h2>DESCRIPTION</h2>
<p>A testing framework for testing various Lintian files for common errors.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>test_check_desc(OPTS, CHECKS...)</dt> 
<dd>Test check desc files (and the tags in them) for common errors. <p>OPTS is a HASHREF containing key/value pairs, which are described below.</p> <p>CHECKS is a list of paths in which to check desc files. Any given element in CHECKS can be either a file or a dir. Files are assumed to be check desc file. Directories are searched and all <i>.desc</i> files in those dirs are processed.</p> <p>As the number of tests depends on the number of tags in desc, it is difficult to &quot;plan ahead&quot; when using this test. It is therefore recommended to not specify a plan and use <b>done_testing()</b>.</p> <p>This sub uses a Data file (see &quot;load_profile_for_test ([PROFNAME[, INC...]])&quot;).</p> <p>OPTS may contain the following key/value pairs:</p> </dd>
</dl> <dl> 
<dt>filter</dt> 
<dd>If defined, it is a filter function that examines $_ (or its first argument) and returns a truth value if $_ should be considered or false otherwise. $_ will be the path to the current file (or dir) in question; it may be relative or absolute. <p>NB: <i>all</i> elements in CHECKS are subject to the filter.</p> <p>CAVEAT: If the filter rejects a directory, none of the files in it will be considered either. Even if the filter accepts a file, that file will only be processed if it has the proper extension (i.e. with <i>.desc</i>).</p> </dd> 
<dt>translation</dt> 
<dd>If defined and a truth value, the desc files are expected to contain translations. Otherwise, they must be regular checks.</dd>
</dl> 
<dl> 
<dt>test_load_profiles(ROOT, INC...)</dt> 
<dd>Test that all profiles in <i>ROOT/profiles</i> are loadable. INC will be the INC path used as include path for the profile. <p>If INC is omitted, then the include path will consist of (ROOT, '/usr/share/lintian'). Otherwise, INC will be used as is (and should include ROOT).</p> <p>This sub will do one test per profile loaded.</p> </dd> 
<dt>test_load_checks(OPTS, DIR[, CHECKNAMES...])</dt> 
<dd>Test that the Perl module implementation of the checks can be loaded and has a run sub. <p>OPTS is a HASHREF containing key/value pairs, which are described below.</p> <p>DIR is the directory where the checks can be found.</p> <p>CHECKNAMES is a list of check names. If CHECKNAMES is given, only the checks in this list will be processed. Otherwise, all the checks in DIR will be processed.</p> <p>For planning purposes, every check processed counts for 2 tests and the call itself does on additional check. So if CHECKNAMES contains 10 elements, then 21 tests will be done (2 * 10 + 1). Filtered out checks will <i>not</i> be counted.</p> <p>All data files created at compile time or in the file scope will be loaded immediately (instead of lazily as done during the regular runs). This is done to spot missing data files or typos in their names. Therefore, this sub will load a profile if one hasn't been loaded already. (see &quot;load_profile_for_test ([PROFNAME[, INC...]])&quot;)</p> <p>OPTS may contain the following key/value pairs:</p> </dd>
</dl> <dl> 
<dt>filter</dt> 
<dd>If defined, it is a filter function that examines $_ (or its first argument) and returns a truth value if $_ should be considered or false otherwise. $_ will be the path to the current file (or dir) in question; it may be relative or absolute. <p>NB: filter is <i>not</i> used if CHECKNAMES is given.</p> <p>CAVEAT: If the filter rejects a directory, none of the files in it will be considered either. Even if the filter accepts a file, that file will only be processed if it has the proper extension (i.e. with <i>.desc</i>).</p> </dd>
</dl> 
<dl> 
<dt>load_profile_for_test ([PROFNAME[, INC...]])</dt> 
<dd>Load a Lintian::Profile and ensure Data files can be used. This is needed if the test needs to access a data file or if a special profile is needed for the test. It does <i>not</i> test the profile for issues. <p>PROFNAME is the name of the profile to load. It can be omitted, in which case the sub ensures that a profile has been loaded. If no profile has been loaded, 'debian/main' will be loaded.</p> <p>INC is a list of extra &quot;include dirs&quot; (or Lintian &quot;roots&quot;) to be used for finding the profile. If not specified, it defaults to <i>$ENV</i><i>{'LINTIAN_BASE'}</i> and <i>/usr/share/lintian</i> (in order). INC is ignored if a profile has already been loaded.</p> <p>CAVEAT: Only one profile can be loaded in a given test. Once a profile has been loaded, it is not possible to replace it with another one. So if this is invoked multiple times, PROFNAME must be omitted or must match the name of the loaded profile.</p> </dd> 
<dt>program_name_to_perl_paths(PROGNAME)</dt> 
<dd>Map the program name (e.g. $0) to a list of directories or/and files that should be processed. <p>This helper sub is mostly useful for splitting up slow tests run over all Perl scripts/modules in Lintian. This allows better use of multiple cores. Example:</p>  <pre>  t/scripts/my-test/
   runner.pl
   checks.t -&gt; runner.pl
   collection.t -&gt; runner.pl
   ...
    </pre> <p>And then in runner.pl:</p>  <pre>  use Test::Lintian;
  
  my @paths = program_name_to_perl_paths($0);
  # test all files/dirs listed in @paths
    </pre> <p>For a more concrete example, see t/scripts/01-critic/ and the files/symlinks beneath it.</p> </dd>
</dl>
