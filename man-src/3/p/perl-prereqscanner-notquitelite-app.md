---
title: "Perl::PrereqScanner::NotQuiteLite::App(3)"
name: "perl-prereqscanner-notquitelite-app"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-prereqscanner-notquitelite-app/"
description: "Perl::PrereqScanner::NotQuiteLite::App"
---

<p>Perl::PrereqScanner::NotQuiteLite::App</p> <h2>SYNOPSIS</h2>
<pre><code>  scan-perl-prereqs-nqlite [options] [DIRS|FILES]
  -or-
  use Perl::PrereqScanner::NotQuiteLite::App;
  my $app = Perl::PrereqScanner::NotQuiteLite::App-&gt;new(
    parsers =&gt; [qw/:bundled/],
    suggests =&gt; 1,
    perl_minimum_version =&gt; 1,
  );
  my $prereqs = $app-&gt;run;</code></pre><h2>DESCRIPTION</h2>
<p>Perl::PrereqScanner::NotQuiteLite::App walks down a directory and scans appropriate files to find prerequisites. You usually don't need to touch this module directly, but you might want to if you need finer control (to use a custom CPAN index etc).</p> <h2>METHODS</h2> <h3>new</h3>
<p>creates an object. Notable options are:</p>
<dl> 
<dt>parsers</dt> 
<dd>Perl::PrereqScanner::NotQuiteLite::App uses all the bundled parsers by default, but you can change if you need your own parsers. See Perl::PrereqScanner::NotQuiteLite for details.</dd> 
<dt>recommends, suggests, perl_minimum_version</dt> 
<dd>Perl::PrereqScanner::NotQuiteLite::App usually returns &quot;use&quot;d modules only, but you can change this behavior by setting these options. See Perl::PrereqScanner::NotQuiteLite for details.</dd> 
<dt>develop</dt> 
<dd>If set, Perl::PrereqScanner::NotQuiteLite::App also scans files under &quot;xt&quot; and &quot;author&quot; directories to find requirements for development.</dd> 
<dt>exclude_core</dt> 
<dd>If set, Perl::PrereqScanner::NotQuiteLite::App ignores prerequisites that are bundled with Perl (of 5.008001 by default, or of a &quot;use&quot;d perl version if any). This requires Module::CoreList version 2.99 or above.</dd> 
<dt>perl_version</dt> 
<dd>You can explicitly use this option to exclude core modules of a specific perl version.</dd> 
<dt>allow_test_pms</dt> 
<dd>Perl::PrereqScanner::NotQuiteLite::App usually ignores &quot;.pm&quot; files under &quot;t/&quot; directory if they are not used in &quot;.t&quot; files, considering they are some kind of sample files. However, this assumption may be wrong sometimes. If this option is set, it scans all the &quot;.pm&quot; files under &quot;t/&quot; directory, considering some of the test modules will use them. If Test::Class (or its equivalent) is used in a test file, this option is implicitly set.</dd> 
<dt>base_dir</dt> 
<dd>Perl::PrereqScanner::NotQuiteLite::App usually starts traversing from the current directory. If this option is set, it starts from there.</dd> 
<dt>scan_also</dt> 
<dd>Perl::PrereqScanner::NotQuiteLite::App usually scans &quot;.pm&quot; files in the base dir, &quot;Makefile.PL&quot;/&quot;Build.PL&quot;, files under &quot;lib&quot;, &quot;t&quot;, &quot;bin&quot;, script(s) directories (and &quot;xt&quot;, &quot;author&quot; if asked). If your distribution uses a different file layout, or uses extra directories to keep submodules, you can add (a reference to) a list of paths to scan.</dd> 
<dt>ignore, ignore_re</dt> 
<dd>Your distribution may have OS-specific modules whose prerequisites can not be installed in other platforms. You can specify (a reference to) a list of files that should not be scanned (with &quot;ignore&quot; option), or a regular expression that matches the files (with &quot;ignore_re&quot; option).</dd> 
<dt>features</dt> 
<dd> <pre>  my $app = Perl::PrereqScanner::NotQuiteLite::App-&gt;new(
    features =&gt; {
      'windows' =&gt; {
        description =&gt; 'Windows support',
        paths =&gt; ['lib/Foo/Win32.pm'],
      }
    },
  );
    </pre> <p>Instead of ignoring a set of files, you can use &quot;features&quot; option to let their prerequisites belong to a specific feature that will not be installed unless asked. However, you are advised to create a separate distribution for the specific feature.</p> </dd> 
<dt>optional, optional_re</dt> 
<dd>Instead of ignoring a set of files, you can also use &quot;optional&quot; option to mark all the prerequisites found in some of the files in your distribution optional (i.e. suggests). You can specify (a reference to) a list of files (with &quot;optional&quot; option), or a regular expression that matches the files (with &quot;optional_re&quot; option).</dd> 
<dt>private, private_re</dt> 
<dd>Your distribution may use private modules that are not uploaded to the CPAN and thus should not be included in &quot;cpanfile&quot;. You can specify (a reference to) a list of those private modules (with &quot;private&quot; option) or a regular expression that matches those modules (with &quot;private_re&quot; option).</dd> 
<dt>use_index, index</dt> 
<dd>Perl::PrereqScanner::NotQuiteLite::App usually lists all the &quot;use&quot;d modules as prerequisites, but some of them may belong to the same distribution. If an instance of CPAN::Common::Index backend is passed, it is used to dedupe those prerequisites (as long as they are not versioned).  <pre>  use CPAN::Common::Index::LocalPackage;
  my $index = CPAN::Common::Index::LocalPackage-&gt;new(
    { source =&gt; &quot;$ENV{HOME}/minicpan/modules/02packages.details.txt&quot; }
  );
  my $app = Perl::PrereqScanner::NotQuiteLite::App-&gt;new(
    index =&gt; $index,
  );
    </pre> </dd>
</dl> <h3>run</h3>
<p>traverses files and directories and returns a CPAN::Meta::Prereqs object that keeps all the requirements/suggestions, without printing anything unless you explicitly pass a &quot;print&quot; option to &quot;new&quot;.</p> <h3>index</h3>
<p>returns a CPAN::Common::Index backend object (if any).</p> <h2>AUTHOR</h2>
<p>Kenichi Ishigaki, &lt;ishigaki@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2015 by Kenichi Ishigaki.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
