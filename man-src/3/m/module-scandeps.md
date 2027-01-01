---
title: "Module::ScanDeps(3)"
name: "module-scandeps"
section: "3"
letter: "m"
url: "/docs/linux/man/3-module-scandeps/"
description: "Module::ScanDeps – Recursively scan Perl code for dependencies"
---

<p>Module::ScanDeps – Recursively scan Perl code for dependencies</p> <h2>SYNOPSIS</h2>
<p>Via the command-line program scandeps:</p><pre><code>    % scandeps *.pm          # Print PREREQ_PM section for *.pm
    % scandeps -e "use utf8" # Read script from command line
    % scandeps -B *.pm       # Include core modules
    % scandeps -V *.pm       # Show autoload/shared/data files
Used in a program;
    use Module::ScanDeps;
    # standard usage
    my $hash_ref = scan_deps(
        files   =&gt; [ 'a.pl', 'b.pl' ],
        recurse =&gt; 1,
    );
    # shorthand; assume recurse == 1
    my $hash_ref = scan_deps( 'a.pl', 'b.pl' );
    # App::Packer::Frontend compatible interface
    # see App::Packer::Frontend for the structure returned by get_files
    my $scan = Module::ScanDeps-&gt;new;
    $scan-&gt;set_file( 'a.pl' );
    $scan-&gt;set_options( add_modules =&gt; [ 'Test::More' ] );
    $scan-&gt;calculate_info;
    my $files = $scan-&gt;get_files;</code></pre><h2>DESCRIPTION</h2>
<p>This module scans potential modules used by perl programs, and returns a hash reference; its keys are the module names as appears in %INC (e.g. &quot;Test/More.pm&quot;); the values are hash references with this structure:</p>

<pre>    {
        file    =&gt; '/usr/local/lib/perl5/5.8.0/Test/More.pm',
        key     =&gt; 'Test/More.pm',
        type    =&gt; 'module',    # or 'autoload', 'data', 'shared'
        used_by =&gt; [ 'Test/Simple.pm', ... ],
        uses    =&gt; [ 'Test/Other.pm', ... ],
    }
</pre>
<p>One function, &quot;scan_deps&quot;, is exported by default. Other functions such as (&quot;scan_line&quot;, &quot;scan_chunk&quot;, &quot;add_deps&quot;, &quot;path_to_inc_name&quot;) are exported upon request.</p>
<p>Users of <b>App::Packer</b> may also use this module as the dependency-checking frontend, by tweaking their <i>p2e.pl</i> like below:</p>

<pre>    use Module::ScanDeps;
    ...
    my $packer = App::Packer-&gt;new( frontend =&gt; 'Module::ScanDeps' );
    ...
</pre>
<p>Please see App::Packer::Frontend for detailed explanation on the structure returned by &quot;get_files&quot;.</p> <h3><b>scan_deps</b></h3>
<pre>    $rv_ref = scan_deps(
        files      =&gt; \@files,     recurse =&gt; $recurse,
        rv         =&gt; \%rv,        skip    =&gt; \%skip,
        compile    =&gt; $compile,    execute =&gt; $execute,
    );
    $rv_ref = scan_deps(@files); # shorthand, with recurse =&gt; 1
</pre>
<p>This function scans each file in @files, registering their dependencies into %rv, and returns a reference to the updated %rv. The meaning of keys and values are explained above.</p>
<p>If $recurse is true, &quot;scan_deps&quot; will call itself recursively, to perform a breadth-first search on text files (as defined by the -T operator) found in %rv.</p>
<p>If the &quot;\%skip&quot; is specified, files that exists as its keys are skipped. This is used internally to avoid infinite recursion.</p>
<p>If $compile or $execute is true, runs &quot;files&quot; in either compile-only or normal mode, then inspects their %INC after termination to determine additional runtime dependencies.</p>
<p>If $execute is an array reference, passes @$execute as arguments to each file in @files when it is run.</p>
<p>If performance of the scanning process is a concern, &quot;cache_file&quot; can be set to a filename. The scanning results will be cached and written to the file. This will speed up the scanning process on subsequent runs.</p>
<p>Additionally, an option &quot;warn_missing&quot; is recognized. If set to true, &quot;scan_deps&quot; issues a warning to STDERR for every module file that the scanned code depends but that wasn't found. Please note that this may also report numerous false positives. That is why by default, the heuristic silently drops all dependencies it cannot find.</p> <h3><b>scan_deps_runtime</b></h3>
<p>Like <b>scan_deps</b>, but skips the static scanning part.</p> <h3><b>scan_line</b></h3>
<pre>    @modules = scan_line($line);
</pre>
<p>Splits a line into chunks (currently with the semicolon characters), and return the union of &quot;scan_chunk&quot; calls of them.</p>
<p>If the line is &quot;__END__&quot; or &quot;__DATA__&quot;, a single &quot;__END__&quot; element is returned to signify the end of the program.</p>
<p>Similarly, it returns a single &quot;__POD__&quot; if the line matches &quot;/^=\w/&quot;; the caller is responsible for skipping appropriate number of lines until &quot;=cut&quot;, before calling &quot;scan_line&quot; again.</p> <h3><b>scan_chunk</b></h3>
<pre>    $module = scan_chunk($chunk);
    @modules = scan_chunk($chunk);
</pre>
<p>Apply various heuristics to $chunk to find and return the module name(s) it contains. In scalar context, returns only the first module or &quot;undef&quot;.</p> <h3><b>add_deps</b></h3>
<pre>    $rv_ref = add_deps( rv =&gt; \%rv, modules =&gt; \@modules );
    $rv_ref = add_deps( @modules ); # shorthand, without rv
</pre>
<p>Resolves a list of module names to its actual on-disk location, by finding in @INC and @Module::ScanDeps::IncludeLibs; modules that cannot be found are skipped.</p>
<p>This function populates the %rv hash with module/filename pairs, and returns a reference to it.</p> <h3><b>path_to_inc_name</b></h3>
<pre>    $perl_name = path_to_inc_name($path, $warn)
</pre>
<p>Assumes $path refers to a perl file and does it's best to return the name as it would appear in %INC. Returns undef if no match was found and a prints a warning to STDERR if $warn is true.</p>
<p>E.g. if $path = perl/site/lib/Module/ScanDeps.pm then $perl_name will be Module/ScanDeps.pm.</p> <h2>NOTES</h2> <h3><b></b><b>@Module::ScanDeps::IncludeLibs</b><b></b></h3>
<p>You can set this global variable to specify additional directories in which to search modules without modifying @INC itself.</p> <h3><b></b><b>$Module::ScanDeps::ScanFileRE</b><b></b></h3>
<p>You can set this global variable to specify a regular expression to identify what files to scan. By default it includes all files of the following types: .pm, .pl, .t and .al. Additionally, all files without a suffix are considered.</p>
<p>For instance, if you want to scan all files then use the following:</p>
<p>&quot;$Module::ScanDeps::ScanFileRE = qr/./&quot;</p> <h2>CAVEATS</h2>
<p>This module intentionally ignores the <b>BSDPAN</b> hack on FreeBSD -- the additional directory is removed from @INC altogether.</p>
<p>The static-scanning heuristic is not likely to be 100% accurate, especially on modules that dynamically load other modules.</p>
<p>Chunks that span multiple lines are not handled correctly. For example, this one works:</p>

<pre>    use base 'Foo::Bar';
</pre>
<p>But this one does not:</p>

<pre>    use base
        'Foo::Bar';
</pre> <h2>SEE ALSO</h2>
<p>scandeps is a bundled utility that writes &quot;PREREQ_PM&quot; section for a number of files.</p>
<p>An application of <b>Module::ScanDeps</b> is to generate executables from scripts that contains prerequisite modules; this module supports two such projects, PAR and App::Packer. Please see their respective documentations on CPAN for further information.</p>
<p>Other modules which accomplish the same goal with different approach: Module::ExtractUse, Perl::PrereqScanner, Perl::PrereqScanner::Lite, Perl::PrereqScanner::NotQuiteLite.</p> <h2>AUTHORS</h2>
<p>Audrey Tang &lt;cpan@audreyt.org&gt;</p>
<p>To a lesser degree: Steffen Mueller &lt;smueller@cpan.org&gt;</p>
<p>Parts of heuristics were deduced from:</p>
<ul> <li><b>PerlApp</b> by ActiveState Tools Corp &lt;http://www.activestate.com/&gt;</li> <li><b>Perl2Exe</b> by IndigoStar, Inc &lt;http://www.indigostar.com/&gt;</li>
</ul>
<p>The <b>scan_deps_runtime</b> function is contributed by Edward S. Peschko.</p>
<p>You can write to the mailing list at &lt;par@perl.org&gt;, or send an empty mail to &lt;par-subscribe@perl.org&gt; to participate in the discussion. Archives of the mailing list are available at &lt;https://www.mail-archive.com/par@perl.org/&gt; or &lt;https://groups.google.com/g/perl.par&gt;.</p>
<p>Please submit bug reports to &lt;https://github.com/rschupp/Module-ScanDeps/issues&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2002-2008 by Audrey Tang &lt;cpan@audreyt.org&gt;; 2005-2010 by Steffen Mueller &lt;smueller@cpan.org&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;http://www.perl.com/perl/misc/Artistic.html&gt;</p>
