---
title: "Devel::Cover(3)"
name: "devel-cover"
section: "3"
letter: "d"
url: "/docs/linux/man/3-devel-cover/"
description: "Devel::Cover – Code coverage metrics for Perl"
---

<p>Devel::Cover – Code coverage metrics for Perl</p> <h2>VERSION</h2>
<p>version 1.52</p> <h2>SYNOPSIS</h2>
<p>To get coverage for an uninstalled module:</p><pre><code>  cover -test</code></pre><p>or</p><pre><code>  cover -delete
  HARNESS_PERL_SWITCHES=-MDevel::Cover make test
  cover</code></pre><p>or if you are using dzil (Dist::Zilla) and have installed Dist::Zilla::App::Command::cover:</p><pre><code>  dzil cover</code></pre><p>To get coverage for an uninstalled module which uses Module::Build (0.26 or later):</p><pre><code>  ./Build testcover</code></pre><p>If the module does not use the t/*.t framework:</p><pre><code>  PERL5OPT=-MDevel::Cover make test</code></pre><p>If you want to get coverage for a program:</p><pre><code>  perl -MDevel::Cover yourprog args
  cover</code></pre><p>To alter default values:</p><pre><code>  perl -MDevel::Cover=-db,cover_db,-coverage,statement,time yourprog args</code></pre><h2>DESCRIPTION</h2>
<p>This module provides code coverage metrics for Perl. Code coverage metrics describe how thoroughly tests exercise code. By using Devel::Cover you can discover areas of code not exercised by your tests and determine which tests to create to increase coverage. Code coverage can be considered an indirect measure of quality.</p>
<p>Devel::Cover is now quite stable and provides many of the features to be expected in a useful coverage tool.</p>
<p>Statement, branch, condition, subroutine, and pod coverage information is reported. Statement and subroutine coverage data should be accurate. Branch and condition coverage data should be mostly accurate too, although not always what one might initially expect. Pod coverage comes from Pod::Coverage. If Pod::Coverage::CountParents is available it will be used instead.</p>
<p>The <i>cover</i> program can be used to generate coverage reports. Devel::Cover ships with a number of reports including various types of HTML output, textual reports, a report to display missing coverage in the same format as compilation errors and a report to display coverage information within the Vim editor.</p>
<p>It is possible to add annotations to reports, for example you can add a column to an HTML report showing who last changed a line, as determined by git blame. Some annotation modules are shipped with Devel::Cover and you can easily create your own.</p>
<p>The <i>gcov2perl</i> program can be used to convert gcov files to &quot;Devel::Cover&quot; databases. This allows you to display your C or XS code coverage together with your Perl coverage, or to use any of the Devel::Cover reports to display your C coverage data.</p>
<p>Code coverage data are collected by replacing perl ops with functions which count how many times the ops are executed. These data are then mapped back to reality using the B compiler modules. There is also a statement profiling facility which should not be relied on. For proper profiling use Devel::NYTProf. Previous versions of Devel::Cover collected coverage data by replacing perl's runops function. It is still possible to switch to that mode of operation, but this now gets little testing and will probably be removed soon. You probably don't care about any of this.</p>
<p>The most appropriate mailing list on which to discuss this module would be perl-qa. See &lt;https://lists.perl.org/list/perl-qa.html&gt;.</p>
<p>The Devel::Cover repository can be found at &lt;https://github.com/pjcj/Devel--Cover&gt;. This is also where problems should be reported.</p> <h2>REQUIREMENTS AND RECOMMENDED MODULES</h2> <h3>REQUIREMENTS</h3>
<ul> <li>Perl 5.20.0 or greater. <p>The latest version of Devel::Cover on which Perl 5.12 to 5.18 was supported was 1.51. The latest version of Devel::Cover on which Perl 5.10 was supported was 1.38. The latest version of Devel::Cover on which Perl 5.8 was supported was 1.23. Perl versions 5.6.1 and 5.6.2 were not supported after version 1.22. Perl versions 5.6.0 and earlier were never supported. Using Devel::Cover with Perl 5.8.7 was always problematic and frequently lead to crashes.</p> <p>Different versions of perl may give slightly different results due to changes in the op tree.</p> </li> <li>The ability to compile XS extensions. <p>This means a working C compiler and make program at least. If you built perl from source you will have these already and they will be used automatically. If your perl was built in some other way, for example you may have installed it using your Operating System's packaging mechanism, you will need to ensure that the appropriate tools are installed.</p> </li> <li>Storable and Digest::MD5 <p>Both are in the core in Perl 5.8.0 and above.</p> </li>
</ul> <h3>OPTIONAL MODULES</h3>
<ul> <li>Template, and either PPI::HTML or Perl::Tidy <p>Needed if you want syntax highlighted HTML reports.</p> </li> <li>Pod::Coverage (0.06 or above) or Pod::Coverage::CountParents <p>One is needed if you want Pod coverage. If Pod::Coverage::CountParents is installed, it is preferred.</p> </li> <li>Test::More <p>Required if you want to run Devel::Cover's own tests.</p> </li> <li>Test::Differences <p>Needed if the tests fail and you would like nice output telling you why.</p> </li> <li>Template and Parallel::Iterator <p>Needed if you want to run cpancover.</p> </li> <li>JSON::MaybeXS <p>JSON is used to store the coverage database if it is available. JSON::MaybeXS will select the best JSON backend installed.</p> </li>
</ul> <h3>Use with mod_perl</h3>
<p>By adding &quot;use Devel::Cover;&quot; to your mod_perl startup script, you should be able to collect coverage information when running under mod_perl. You can also add any options you need at this point. I would suggest adding this as early as possible in your startup script in order to collect as much coverage information as possible.</p>
<p>Alternatively, add -MDevel::Cover to the parameters for mod_perl. In this example, Devel::Cover will be operating in silent mode.</p>

<pre>  PerlSwitches -MDevel::Cover=-silent,1
</pre> <h2>OPTIONS</h2>
<pre>  -blib               - &quot;use blib&quot; and ignore files matching \bt/ (default true
                        if blib directory exists, false otherwise)
  -coverage criterion - Turn on coverage for the specified criterion.  Criteria
                        include statement, branch, condition, path, subroutine,
                        pod, time, all and none (default all available)
  -db cover_db        - Store results in coverage db (default ./cover_db)
  -dir path           - Directory in which coverage will be collected (default
                        cwd)
  -ignore RE          - Set regular expressions for files to ignore (default
                        &quot;/Devel/Cover\b&quot;)
  +ignore RE          - Append to regular expressions of files to ignore
  -inc path           - Set prefixes of files to include (default @INC)
  +inc path           - Append to prefixes of files to include
  -loose_perms val    - Use loose permissions on all files and directories in
                        the coverage db so that code changing EUID can still
                        write coverage information (default off)
  -merge val          - Merge databases, for multiple test benches (default on)
  -select RE          - Set regular expressions of files to select (default
                        none)
  +select RE          - Append to regular expressions of files to select
  -silent val         - Don't print informational messages (default off)
  -subs_only val      - Only cover code in subroutine bodies (default off)
  -replace_ops val    - Use op replacing rather than runops (default on)
  -summary val        - Print summary information if val is true (default on)
</pre> <h3>More on Coverage Options</h3>
<p>You can specify options to some coverage criteria. At the moment only pod coverage takes any options. These are the parameters which are passed into the Pod::Coverage constructor. The extra options are separated by dashes, and you may specify as many as you wish. For example, to specify that all subroutines containing xx are private, call Devel::Cover with the option -coverage,pod-also_private-xx.</p>
<p>Or, to ignore all files in &quot;t/lib&quot; as well as files ending in &quot;Foo.pm&quot;:</p>

<pre>  cover -test -silent -ignore ^t/lib/,Foo.pm$
</pre>
<p>Note that &quot;-ignore&quot; replaces any default ignore regexes. To preserve any ignore regexes which have already been set, use &quot;+ignore&quot;:</p>

<pre>  cover -test -silent +ignore ^t/lib/,Foo.pm$
</pre> <h2>SELECTING FILES TO COVER</h2>
<p>You may select the files for which you want to collect coverage data using the select, ignore and inc options. The system uses the following procedure to decide whether a file will be included in coverage reports:</p>
<ul> <li>If the file matches a RE given as a select option, it will be included</li> <li>Otherwise, if it matches a RE given as an ignore option, it won't be included</li> <li>Otherwise, if it is in one of the inc directories, it won't be included</li> <li>Otherwise, it will be included</li>
</ul>
<p>You may add to the REs to select by using +select, or you may reset the selections using -select. The same principle applies to the REs to ignore.</p>
<p>The inc directories are initially populated with the contents of perl's @INC array. You may reset these directories using -inc, or add to them using +inc.</p>
<p>Although these options take regular expressions, you should not enclose the RE within // or any other quoting characters.</p>
<p>The options -coverage, [+-]select, [+-]ignore and [+-]inc can be specified multiple times, but they can also take multiple comma separated arguments. In any case you should not add a space after the comma, unless you want the argument to start with that literal space.</p> <h2>UNCOVERABLE CRITERIA</h2>
<p>Sometimes you have code which is uncoverable for some reason. Perhaps it is an else clause that cannot be reached, or a check for an error condition that should never happen. You can tell Devel::Cover that certain criteria are uncoverable and then they are not counted as errors when they are not exercised. In fact, they are counted as errors if they are exercised.</p>
<p>This feature should only be used as something of a last resort. Ideally you would find some way of exercising all your code. But if you have analysed your code and determined that you are not going to be able to exercise it, it may be better to record that fact in some formal fashion and stop Devel::Cover complaining about it, so that real problems are not lost in the noise.</p>
<p>If you have uncoverable criteria I suggest not using the default HTML report (with uses html_minimal at the moment) because this sometimes shows uncoverable points as uncovered. Instead, you should use the html_basic report for HTML output which should behave correctly in this regard.</p>
<p>There are two ways to specify a construct as uncoverable, one invasive and one non-invasive.</p> <h3>Invasive specification</h3>
<p>You can use special comments in your code to specify uncoverable criteria. Comments are of the form:</p>

<pre>  # uncoverable &lt;criterion&gt; [details]
</pre>
<p>The keyword &quot;uncoverable&quot; must be the first text in the comment. It should be followed by the name of the coverage criterion which is uncoverable. There may then be further information depending on the nature of the uncoverable construct.</p>
<p>In all cases a class attribute may be included in details. At present a single class attribute is recognised: ignore_covered_err. Normally, an error is flagged if code marked as uncoverable is covered. When the ignore_covered_err attribute is specified then such errors will not be flagged. This is a more precise method to flag such exceptions than the global -ignore_covered_err flag to the cover program.</p>
<p>There is also a note attribute which can also be included in details. This should be the final attribute and will consume all the remaining text. Currently this attribute is not used, but it is intended as a form of documentation for the uncoverable data.</p>
<p>Example:</p>

<pre>  # uncoverable branch true count:1..3 class:ignore_covered_err note:error chk
</pre>
<p><i>Statements</i></p>
<p>The &quot;uncoverable&quot; comment should appear on either the same line as the statement, or on the line before it:</p>

<pre>  $impossible++;  # uncoverable statement
  # uncoverable statement
  it_has_all_gone_horribly_wrong();
</pre>
<p>If there are multiple statements (or any other criterion) on a line you can specify which statement is uncoverable by using the &quot;count&quot; attribute, count:n, which indicates that the uncoverable statement is the nth statement on the line.</p>

<pre>  # uncoverable statement count:1
  # uncoverable statement count:2
  cannot_run_this(); or_this();
</pre>
<p><i>Branches</i></p>
<p>The &quot;uncoverable&quot; comment should specify whether the &quot;true&quot; or &quot;false&quot; branch is uncoverable.</p>

<pre>  # uncoverable branch true
  if (pi == 3)
</pre>
<p>Both branches may be uncoverable:</p>

<pre>  # uncoverable branch true
  # uncoverable branch false
  if (impossible_thing_happened_one_way()) {
    handle_it_one_way();      # uncoverable statement
  } else {
    handle_it_another_way();  # uncoverable statement
  }
</pre>
<p>If there is an elsif in the branch then it can be addressed as the second branch on the line by using the &quot;count&quot; attribute. Further elsifs are the third and fourth &quot;count&quot; value, and so on:</p>

<pre>  # uncoverable branch false count:2
  if ($thing == 1) {
    handle_thing_being_one();
  } elsif ($thing == 2) {
    handle_thing_being_tow();
  } else {
    die &quot;thing can only be one or two, not $thing&quot;; # uncoverable statement
  }
</pre>
<p><i>Conditions</i></p>
<p>Because of the way in which Perl short-circuits boolean operations, there are three ways in which such conditionals can be uncoverable. In the case of &quot; $x &amp;&amp; $y&quot; for example, the left operator may never be true, the right operator may never be true, and the whole operation may never be false. These conditions may be modelled thus:</p>

<pre>  # uncoverable branch true
  # uncoverable condition left
  # uncoverable condition false
  if ($x &amp;&amp; !$y) {
    $x++;  # uncoverable statement
  }
  # uncoverable branch true
  # uncoverable condition right
  # uncoverable condition false
  if (!$x &amp;&amp; $y) {
  }
</pre>
<p>&quot;Or&quot; conditionals are handled in a similar fashion (TODO - provide some examples) but &quot;xor&quot; conditionals are not properly handled yet.</p>
<p>As for branches, the &quot;count&quot; value may be used for either conditions in elsif conditionals, or for complex conditions.</p>
<p><i>Subroutines</i></p>
<p>A subroutine should be marked as uncoverable at the point where the first statement is marked as uncoverable. Ideally all other criteria in the subroutine would be marked as uncoverable automatically, but that isn't the case at the moment.</p>

<pre>  sub z {
    # uncoverable subroutine
    $y++; # uncoverable statement
  }
</pre> <h3>Non-invasive specification</h3>
<p>If you can't, or don't want to add coverage comments to your code, you can specify the uncoverable information in a separate file. By default the files PWD/.uncoverable and HOME/.uncoverable are checked. If you use the -uncoverable_file parameter then the file you provide is checked as well as those two files.</p>
<p>The interface to managing this file is the cover program, and the options are:</p>

<pre>  -uncoverable_file
  -add_uncoverable_point
  -delete_uncoverable_point   **UNIMPLEMENTED**
  -clean_uncoverable_points   **UNIMPLEMENTED**
</pre>
<p>The parameter for -add_uncoverable_point is a string composed of up to seven space separated elements: &quot;$file $criterion $line $count $type $class $note&quot;.</p>
<p>The contents of the uncoverable file is the same, with one point per line.</p> <h2>ENVIRONMENT</h2> <h3>User variables</h3>
<p>The -silent option is turned on when Devel::Cover is invoked via $HARNESS_PERL_SWITCHES or $PERL5OPT. Devel::Cover tries to do the right thing when $MOD_PERL is set. $DEVEL_COVER_OPTIONS is appended to any options passed into Devel::Cover.</p>
<p>Note that when Devel::Cover is invoked via an environment variable, any modules specified on the command line, such as via the -Mmodule option, will not be covered. This is because the environment variables are processed after the command line and any code to be covered must appear after Devel::Cover has been loaded. To work around this, Devel::Cover can also be specified on the command line.</p> <h3>Developer variables</h3>
<p>When running Devel::Cover's own test suite, $DEVEL_COVER_DEBUG turns on debugging information, $DEVEL_COVER_GOLDEN_VERSION overrides Devel::Cover's own idea of which golden results it should test against, and $DEVEL_COVER_NO_COVERAGE runs the tests without collecting coverage. $DEVEL_COVER_DB_FORMAT may be set to &quot;Sereal&quot;, &quot;JSON&quot; or &quot;Storable&quot; to override the default choice of DB format (Sereal, then JSON if either are available, otherwise Storable). $DEVEL_COVER_IO_OPTIONS provides fine-grained control over the DB format. For example, setting it to &quot;pretty&quot; when the format is JSON will store the DB in a readable JSON format. $DEVEL_COVER_CPUS overrides the automated detection of the number of CPUs to use in parallel testing.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Some code and ideas cribbed from:</p>
<ul> <li>Devel::OpProf</li> <li>B::Concise</li> <li>B::Deparse</li>
</ul> <h2>SEE ALSO</h2>
<ul> <li>Devel::Cover::Tutorial</li> <li>B</li> <li>Pod::Coverage</li>
</ul> <h2>LIMITATIONS</h2>
<p>There are things that Devel::Cover can't cover.</p> <h3>Absence of shared dependencies</h3>
<p>Perl keeps track of which modules have been loaded (to avoid reloading them). Because of this, it isn't possible to get coverage for a path where a runtime import fails if the module being imported is one that Devel::Cover uses internally. For example, suppose your program has this function:</p>

<pre>  sub foo {
    eval { require Storable };
    if ($@) {
        carp &quot;Can't find Storable&quot;;
        return;
    }
    # ...
  }
</pre>
<p>You might write a test for the failure mode as</p>

<pre>  BEGIN { @INC = () }
  foo();
  # check for error message
</pre>
<p>Because Devel::Cover uses Storable internally, the import will succeed (and the test will fail) under a coverage run.</p>
<p>Modules used by Devel::Cover while gathering coverage:</p>
<ul> <li>B</li> <li>B::Deparse</li> <li>Carp</li> <li>Cwd</li> <li>Digest::MD5</li> <li>File::Path</li> <li>File::Spec</li> <li>Storable or JSON::MaybeXS (and its backend) or Sereal</li>
</ul> <h3>Redefined subroutines</h3>
<p>If you redefine a subroutine you may find that the original subroutine is not reported on. This is because I haven't yet found a way to locate the original CV. Hints, tips or patches to resolve this will be gladly accepted.</p>
<p>The module Test::TestCoverage uses this technique and so should not be used in conjunction with Devel::Cover.</p> <h2>BUGS</h2>
<p>Almost certainly.</p>
<p>See the BUGS file, the TODO file and the bug trackers at &lt;https://github.com/pjcj/Devel--Cover/issues?sort=created&amp;direction=desc&amp;state=open&gt; and &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Devel-Cover&gt;</p>
<p>Please report new bugs on GitHub.</p> <h2>LICENCE</h2>
<p>Copyright 2001-2026, Paul Johnson (paul@pjcj.net)</p>
<p>This software is free. It is licensed under the same terms as Perl itself.</p>
<p>The latest version of this software should be available on CPAN and from my homepage: https://pjcj.net/.</p>
