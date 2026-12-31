---

title: "gcov2perl(1)"
name: "gcov2perl"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gcov2perl/"
description: "gcov2perl – convert gcov files to Devel::Cover databases"
---

<p>gcov2perl – convert gcov files to Devel::Cover databases</p> <h2>VERSION</h2>
<p>version 1.52</p> <h2>SYNOPSIS</h2>
<pre><code> gcov2perl -h -i -v -db database gcov_files</code></pre><h2>DESCRIPTION</h2>
<p>Convert gcov files to Devel::Cover databases.</p> <h2>OPTIONS</h2>
<p>The following command line options are supported:</p>

<pre> -db database    - specify the database to use
 -h -help        - show help
 -i -info        - show documentation
 -v -version     - show version
</pre> <h2>DETAILS</h2>
<p>To obtain coverage of XS files they must first be compiled with the appropriate options. In a standard Makefile environment, such as that created by ExtUtils::MakeMaker, this can be accomplished with the command:</p>

<pre> HARNESS_PERL_SWITCHES=-MDevel::Cover make test \
   CCFLAGS=-O0\ -fprofile-arcs\ -ftest-coverage \
   OTHERLDFLAGS=-fprofile-arcs\ -ftest-coverage
</pre>
<p>If you have already built your object files it may be necessary to run make clean first, or to find some other way to ensure that they get rebuilt with the options gcov requires.</p>
<p>Now the code coverage data has been collected &quot;gcov&quot; needs to be run:</p>

<pre> gcov Mylib.xs
</pre>
<p>This will create one or more gcov files on which you can run &quot;gcov2perl&quot;:</p>

<pre> gcov2perl Mylib.xs.gcov
</pre>
<p>Finally, &quot;cover&quot; should be run as usual with any options required:</p>

<pre> cover
</pre>
<p>If you are running everything with standard options, you can do all this with one command:</p>

<pre> cover -test
</pre> <h2>EXIT STATUS</h2>
<p>The following exit values are returned:</p>

<pre> 0   All files converted successfully
 &gt;0  An error occurred.
</pre> <h2>SEE ALSO</h2>
<pre> Devel::Cover
</pre> <h2>LICENCE</h2>
<p>Copyright 2001-2026, Paul Johnson (paul@pjcj.net)</p>
<p>This software is free. It is licensed under the same terms as Perl itself.</p>
<p>The latest version of this software should be available from my homepage: https://pjcj.net</p>
