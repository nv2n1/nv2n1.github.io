---
title: "countperl(1)"
name: "countperl"
section: "1"
letter: "c"
url: "/docs/linux/man/1-countperl/"
description: "countperl – count lines, packages, subs, and complexity of Perl files."
---

<p>countperl – count lines, packages, subs, and complexity of Perl files.</p> <h2>USAGE</h2>
<p><b>countperl</b> <i>FILE_OR_DIRECTORY</i> [<i>FILE_OR_DIRECTORY</i> ...] [--html] [--help] [--method-modifiers=a,b,c]</p> <h2>REQUIRED ARGUMENTS</h2>
<p>At least one file or directory path must be supplied.</p> <h2>OPTIONS</h2>
<dl> 
<dt>--help</dt> 
<dd>Prints documentation to STDERR.</dd> 
<dt>--html</dt> 
<dd>Produces HTML output instead of the plain-text default.</dd> 
<dt>--json</dt> 
<dd>Produces JSON output instead of the plain-text default.</dd> 
<dt>--method-modifiers=a,b,c</dt> 
<dd>A comma-separated list of method modifiers to be recognised, see Moose::Manual::MethodModifiers for details. If unspecified, the default list is before,after,around.</dd>
</dl> <h2>CONFIGURATION</h2>
<p>N/A. Currently no support for any configuration files.</p> <h2>EXIT STATUS</h2>
<p>Exits zero on success, non-zero on failure.</p> <h2>DESCRIPTION</h2>
<p><i>countperl</i> uses <b>Perl::Metrics::Simple</b> to examines the named files and recursivesly searches named directories for Perl files.</p>
<p>Perl files are identified by <b>Perl::Metrics::Simple-&gt;is_perl_file</b>. Basically if the file ends in &quot;.pl&quot;, &quot;.pm&quot;, or &quot;.t&quot; or has what appears to be a perl <i>shebang</i> line.</p>
<p><i>countperl</i> produces a report on <i>STDOUT</i> of counts of total lines, packages, subroutines/methods, the minimum, maximum, mean, standard deviation, and median size and mccabe_complexity (cyclomatic complexity) of subroutines and the 'main' portion of each file (everything not in a subroutine.)</p> <h3>Output Format</h3>
<p>Line counts do not include comments nor pod.</p>
<p>The current output format is human-readable text:</p>

<pre>    Perl files found:                3
    Counts
    ------
    total code lines:       856
    lines of non-sub code:  450
    packages found:           3
    subs/methods:            42
    Subroutine/Method Size
    ----------------------
    min:                  3 lines
    max:                  32 lines
    mean:                 9.67 lines
    std. deviation:       7.03
    median:               7.50
    McCabe Complexity
    -----------------
    Code not in any subroutine::
    min:                  1
    max                   1
    mean:                 1.00
    std. deviation:       0.00
    median:               1.00
    Subroutines/Methods:
    min:                  1
    max:                  5
    avg:                  1.00
    std. deviation:       1.36
    median:               1.00
    Tab-delimited list of subroutines, with most complex at top
    -----------------------------------------------------------
    complexity      sub     path    size
    5       is_perl_file    lib/Perl/Metrics/Simple.pm      11
    5       _has_perl_shebang       lib/Perl/Metrics/Simple.pm      13
    5       _init   lib/Perl/Metrics/Simple/Analysis/File.pm        30
    4       find_files      lib/Perl/Metrics/Simple.pm      11
    4       new     lib/Perl/Metrics/Simple/Analysis.pm     10
    4       is_ref  lib/Perl/Metrics/Simple/Analysis.pm     8
</pre>
<p>With --html switch output format is HTML.</p> <h2>VERSION</h2>
<p>This is version 0.031 of <i>countperl</i>.</p> <h2>DIAGNOSTICS</h2>
<p>Prints usage message to STDERR if required arguments are not provided.</p> <h2>INCOMPATIBILITIES</h2>
<p>None known.</p> <h2>BUGS AND LIMITATIONS</h2> <h3>Bugs No bugs reported yet :-) See: http://rt.cpan.org/NoAuth/Bugs.html?Dist=Perl-Metrics-Simple</h3> <h3>Limitations</h3>
<dl> 
<dt>Does not accept input from STDIN.</dt> 
 
<dt>No machine-readable report format available (e.g. XML, tab-delimited)</dt> 

</dl> <h2>SUPPORT</h2>
<p>Via CPAN:</p> <h3>Disussion Forum</h3>
<p>http://www.cpanforum.com/dist/Perl-Metrics-Simple</p> <h3>Bug Reports</h3>
<p>http://rt.cpan.org/NoAuth/Bugs.html?Dist=Perl-Metrics-Simple</p> <h2>DEPENDENCIES</h2>
<dl> 
<dt>Perl::Metrics::Simple 0.13 (which depends upon PPI.)</dt> 
 
<dt>Pod::Usage</dt> 

</dl> <h2>SEE ALSO</h2>
<dl> 
<dt>PPI</dt> 
 
<dt>Perl::Critic</dt> 
 
<dt>Perl::Metrics</dt> 
 
<dt>http://en.wikipedia.org/wiki/Cyclomatic_complexity</dt> 

</dl> <h2>AUTHOR</h2>
<pre>    Matisse Enzer
    CPAN ID: MATISSE
    Eigenstate Consulting, LLC
    matisse@eigenstate.net
    http://www.eigenstate.net/
</pre> <h2>LICENSE AND COPYRIGHT</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
