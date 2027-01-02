---
title: "Run::Parts(3)"
name: "run-parts"
section: "3"
letter: "r"
url: "/docs/linux/man/3-run-parts/"
description: "Run::Parts – Offers functionality of Debian's run-parts tool in Perl"
---

<p>Run::Parts – Offers functionality of Debian's run-parts tool in Perl</p> <h2>VERSION</h2>
<p>version 0.09</p> <h2>SYNOPSIS</h2>
<p>Run::Parts offers functionality of Debian's <a href="/docs/linux/man/8-run-parts/">run-parts</a>(8) tool in Perl.</p><p>run-parts runs all the executable files named within constraints described in <a href="/docs/linux/man/8-run-parts/">run-parts</a>(8) and Run::Parts::Perl, found in the given directory. Other files and directories are silently ignored.</p><p>Additionally it can just print the names of the all matching files (not limited to executables, but ignores blacklisted files like e.g. backup files), but don't actually run them.</p><p>This is useful when functionality or configuration is split over multiple files in one directory. A typical convention is that the directory name ends in ".d". Common examples for such split configuration directories:</p><pre><code>    /etc/cron.d/
    /etc/apt/apt.conf.d/
    /etc/apt/sources.list.d/,
    /etc/aptitude-robot/pkglist.d/
    /etc/logrotate.d/
    /etc/rsyslog.d/</code></pre><p>Perhaps a little code snippet.</p><pre><code>    use Run::Parts;
    my $rp  = Run::Parts-&gt;new('directory'); # chooses backend automatically
    my $rpp = Run::Parts-&gt;new('directory', 'perl'); # pure perl backend
    my $rpd = Run::Parts-&gt;new('directory', 'debian'); # uses /bin/run-parts
    my @file_list        = $rp-&gt;list;
    my @executables_list = $rpp-&gt;test;
    my $commands_output  = $rpd-&gt;run;
    ...</code></pre><h2>BACKENDS</h2>
<p>Run::Parts contains two backend implementations. Run::Parts::Debian actually uses /bin/run-parts and Run::Parts::Perl is a pure Perl implementation of a basic set of <b><a href="/docs/linux/man/8-run-parts/">run-parts</a></b>(8)' functionality.</p>
<p>Run::Parts::Debian may or may not work with RedHat's simplified shell-script based reimplementation of Debian's <b><a href="/docs/linux/man/8-run-parts/">run-parts</a></b>(8).</p>
<p>By default Run::Parts uses Run::Parts::Debian if /bin/run-parts exists, Run::Parts::Perl otherwise. But you can also choose any of the backends explicitly.</p> <h2>METHODS</h2> <h3>new (Constructor)</h3>
<p>Creates a new Run::Parts object. Takes one parameter, the directory on which run-parts should work.</p> <h3>run_parts_command</h3>
<p>Returns the <b><a href="/docs/linux/man/8-run-parts/">run-parts</a></b>(8) command to run with the given command parameter.</p> <h3>list</h3>
<p>Lists all relevant files in the given directory. Equivalent to &quot;run-parts --list&quot;.</p> <h3>test</h3>
<p>Lists all relevant executables in the given directory. Equivalent to &quot;run-parts --test&quot;.</p> <h3>run</h3>
<p>Runs all relevant executables in the given directory. Equivalent to &quot;run-parts&quot;.</p> <h3>concat</h3>
<p>Returns the concatenated contents of all relevant files in the given directory. Equivalent to &quot;cat `run-parts --list`&quot;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-run-parts/">run-parts</a></b>(8), Run::Parts::Debian, Run::Parts::Perl</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-run-parts at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Run-Parts&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>CODE</h2>
<p>You can find a git repository of Run::Parts' code at &lt;https://github.com/xtaran/run-parts&gt;.</p> <h2>SUPPORT</h2>
<ul> <li>RT: CPAN's request tracker (report bugs here) <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=Run-Parts&gt;</p> </li> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/Run-Parts&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/Run-Parts&gt;</p> </li> <li>Search CPAN <p>&lt;http://search.cpan.org/dist/Run-Parts/&gt;</p> </li>
</ul> <h2>AUTHOR</h2>
<p>Axel Beckert &lt;abe@deuxchevaux.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2021 by Axel Beckert.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
