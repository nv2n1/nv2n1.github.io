---
title: "Perl::Metrics::Simple::Analysis(3)"
name: "perl-metrics-simple-analysis"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-metrics-simple-analysis/"
description: "Perl::Metrics::Simple::Analysis – Contains anaylsis results."
---

<p>Perl::Metrics::Simple::Analysis – Contains anaylsis results.</p> <h2>SYNOPSIS</h2>
<p>This is the class of objects returned by the analyze_files method of the Perl::Metrics::Simple class.</p><p>Normally you would not create objects of this class directly, instead you get them by calling the analyze_files method on a Perl::Metrics::Simple object.</p><h2>VERSION</h2>
<p>This is VERSION 0.1</p>  <h2>USAGE</h2> <h3>new</h3>
<pre>  $analysis = Perl::Metrics::Simple::Analsys-&gt;new( \@file_objects )
</pre>
<p>Takes an arrayref of <b>Perl::Metrics::Simple::Analysis::File</b> objects and returns a new Perl::Metrics::Simple::Analysis object.</p> <h3>data</h3>
<p>The raw data for the analysis. This is the arrayref you passed as the argument to <b>new()</b>;</p> <h3>files</h3>
<p>Arrayref of file paths, in the order they were encountered.</p> <h3>file_count</h3>
<p>How many Perl files were found.</p> <h3>lines</h3>
<p>Total lines in all files, excluding comments and pod.</p> <h3>main_stats</h3>
<p>Returns a hashref of data based the <i>main</i> code in all files, that is, on the code minus all named subroutines.</p>

<pre>  {
    lines             =&gt; 723,
    mccabe_complexity =&gt; 45
  }
</pre> <h3>file_stats</h3>
<p>Returns an arrayref of hashrefs, each entry is for one analyzed file, in the order they were encountered. The <i>main_stats</i> slot in the hashref is for all the code in the file <b>outside of</b> any named subroutines.</p>

<pre>   [
      {
        path =&gt; '/path/to/file',
        main_stats =&gt; {
                        lines             =&gt; 23,
                        mccabe_complexity =&gt; 3,
                        path              =&gt; '/path/to/file',
                        name              =&gt; '{code not in named subroutines}',
                       },
        },
        ...
   ]
</pre> <h3>packages</h3>
<p>Arrayref of unique packages found in code.</p> <h3>package_count</h3>
<p>How many unique packages found.</p> <h3>subs</h3>
<p>Array ref containing hashrefs of all named subroutines, in the order encounted.</p>
<p>Each hashref has the structure:</p>

<pre>    {
         'lines' =&gt; 19,
         'mccabe_complexity' =&gt; 6,
         'name' =&gt; 'databaseRecords',
         'path' =&gt; '../path/to/File.pm',
    }
</pre> <h3>sub_count</h3>
<p>How many subroutines found.</p> <h3>summary_stats</h3>
<p>Returns a data structure of the summary counts for all the files examined:</p>

<pre>    {
        sub_length      =&gt; {
            min           =&gt; $min_sub_length,
            max           =&gt; $max_sub_length,
            sorted_values =&gt; \@lengths_of_all_subs,
            mean          =&gt; $average_sub_length,
            median        =&gt; $median_sub_length,
            standard_deviation =&gt; $std_dev_for_sub_lengths,
         },
        sub_complexity  =&gt; {
            min           =&gt; $min_sub_complexity,
            max           =&gt; $max_sub_complexity,
            sorted_values =&gt; \@complexities_of_all_subs,
            mean          =&gt; $average_sub_complexity,
            median        =&gt; $median_sub_complexity,
            standard_deviation =&gt; $std_dev_for_sub_complexity,
        },
        main_complexity =&gt; {
            min           =&gt; $min_main_complexity,
            max           =&gt; $max_main_complexity,
            sorted_values =&gt; \@complexities_of_all_subs,
            mean          =&gt; $average_main_complexity,
            median        =&gt; $median_main_complexity,
            standard_deviation =&gt; $std_dev_for_main_complexity,
        },
    }
</pre> <h2>STATIC PACKAGE SUBROUTINES</h2>
<p>Utility subs used internally, but no harm in exposing them for now. Call these with a fully-qualified package name, e.g.</p>

<pre>  Perl::Metrics::Simple::Analysis::is_ref($thing,'ARRAY')
</pre> <h3>is_ref</h3>
<p>Takes a <i>thing</i> and a <i>type</i>. Returns true is <i>thing</i> is a reference of type <i>type</i>, otherwise returns false.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>None reported yet ;-)</p> <h2>DEPENDENCIES</h2>
<dl> 
<dt>Readonly</dt> 
 
<dt>Statistics::Basic</dt> 

</dl> <h2>SUPPORT</h2>
<p>Via CPAN:</p> <h3>Disussion Forum</h3>
<p>http://www.cpanforum.com/dist/Perl-Metrics-Simple</p> <h3>Bug Reports</h3>
<p>http://rt.cpan.org/NoAuth/Bugs.html?Dist=Perl-Metrics-Simple</p> <h2>AUTHOR</h2>
<pre>    Matisse Enzer
    CPAN ID: MATISSE
    Eigenstate Consulting, LLC
    matisse@eigenstate.net
    http://www.eigenstate.net/
</pre> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (c) 2006-2021 by Eigenstate Consulting, LLC.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1).</p>
