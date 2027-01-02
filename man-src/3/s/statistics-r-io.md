---
title: "Statistics::R::IO(3)"
name: "statistics-r-io"
section: "3"
letter: "s"
url: "/docs/linux/man/3-statistics-r-io/"
description: "Statistics::R::IO – Perl interface to serialized R data"
---

<p>Statistics::R::IO – Perl interface to serialized R data</p> <h2>VERSION</h2>
<p>version 1.0002</p> <h2>SYNOPSIS</h2>
<pre><code>    use Statistics::R::IO;
    
    my $var = Statistics::R::IO::readRDS('file.rds');
    print $var-&gt;to_pl;
    
    my %r_workspace = Statistics::R::IO::readRData('.RData');
    while (my ($var_name, $value) = each %r_workspace) {
        print $var_name, $value;
    }
    my $pi = Statistics::R::IO::evalRserve('pi');
    print $pi-&gt;to_pl;</code></pre><h2>DESCRIPTION</h2>
<p>This module is a pure-Perl implementation for reading native data files produced by the R statistical computing environment &lt;http://www.r-project.org&gt;)</p>
<p>It provides routines for reading files in the two primary file formats used in R for serializing native objects:</p>
<dl> 
<dt>RDS</dt> 
<dd>RDS files store a serialization of a single R object (and, if the object contains references to other objects, such as environments, all the referenced objects as well). These files are created in R using the &quot;readRDS&quot; function and are typically named with the &quot;.rds&quot; file extension.</dd> 
<dt>RData</dt> 
<dd>RData files store a serialization of a collection of <i>named</i> objects, typically a workspace. These files are created in R using the &quot;save&quot; function and are typically named with the &quot;.RData&quot; file extension. (Contents of the R workspace can also be saved automatically on exit to the file named <i>.RData</i>, which is by default automatically read in on startup.)</dd>
</dl>
<p>As of version 0.04, the module can also evaluate R code on a remote host that runs the Rserve &lt;http://www.rforge.net/Rserve/&gt; binary R server. This allows Perl programs to access all facilities of R without the need to have a local install of R or link to an R library.</p>
<p>See &quot;SUBROUTINES&quot; for invocation and usage information on individual subroutines, and the R Internals manual &lt;http://cran.r-project.org/doc/manuals/R-ints.html&gt; for the specification of the file formats.</p> <h2>EXPORT</h2>
<p>Nothing by default. Optionally, subroutines &quot;readRDS&quot;, &quot;readRData&quot;, and &quot;evalRserve&quot;, or &quot;:all&quot; for all three.</p> <h2>SUBROUTINES</h2>
<dl> 
<dt>readRDS EXPR</dt> 
<dd>Reads a file in RDS format whose filename is given by EXPR and returns a Statistics::R::REXP object.</dd> 
<dt>readRData EXPR</dt> 
<dd>Reads a file in RData format whose filename is given by EXPR and returns a hash whose keys are the names of objects stored in the file with corresponding values as Statistics::R::REXP instances.</dd> 
<dt>evalRserve REXPR [ HOSTNAME [, PORT] | HANDLE]</dt> 
<dd>Evaluates an R expression, given as text string in REXPR, on an Rserve &lt;http://www.rforge.net/Rserve/&gt; server and returns its result as a Statistics::R::REXP object. <p>The server location can be specified either by its host name and (optionally) port or by a connected instance of IO::Handle. The caller passing the HANDLE is responsible for reading (and checking) the server ID that is returned in the first 32-byte response when the connection was established. This allows opening the connection once and reusing it in multiple calls to 'evalRserve'.</p> <p>If only REXPR is given, the function assumes that the server runs on the localhost. If PORT is not specified, it defaults to the standard Rserve port, 6311.</p> <p>The function will close the connection to the Rserve host if it has opened it itself, but not if the connection was passed as a HANDLE.</p> </dd>
</dl> <h2>DEPENDENCIES</h2>
<p>Requires perl 5.010 or newer.</p> <h3>Core modules</h3>
<ul> <li>strict</li> <li>warnings</li> <li>overload</li> <li>Carp</li> <li>Exporter</li> <li>Module::Build</li> <li>Scalar::Util</li> <li>Test::More</li>
</ul> <h3>Additional CPAN modules</h3>
<ul> <li>Class::Tiny</li> <li>Class::Tiny::Antlers</li> <li>Class::Method::Modifiers</li> <li>namespace::clean</li> <li>Test::Fatal</li>
</ul> <h2>BUGS AND LIMITATIONS</h2>
<p>The module currently handles the 'version 2' serialization format, used since R 1.4.0 (released in December 2001). Only XDR and native-order binary is implemented, and since the R documentation describes the ASCII save format as &quot;now mainly of historical interest&quot;, this is unlikely to change soon. No check is performed that a file stored in native-order binary was created on a platform that used the same order, and it is up to the caller to ensure compatibility. (Given that the default save format is XDR, and the prevalence of Intel platforms, this is unlikely to be a problem for either publicly-distributed or internal data files.)</p>
<p>Data files compressed with 'gzip' and 'bzip2' are supported, but not 'xz' ones. Again, given the R defaults ('gzip') and the fact that &quot;IO::Uncompress::UnXz&quot; is not production-ready, this is unlikely to change soon.</p>
<p>There are some R types that are not (yet) implemented, although all typical &quot;user-facing&quot; types -- such as vectors, lists, and environments -- are. The remaining R types will be implemented as-needed; in other words, if you come across one that you need to read a particular file, please send me the type (the id will included in the &quot;unimplemented SEXPTYPE&quot; error message) and, if possible, how it was generated.</p>
<p>There are no known bugs in this module. Please report any bugs or feature requests to &quot;bug-statistics-r-io at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Statistics-R-IO&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc Statistics::R::IO
</pre>
<p>You can also look for information at:</p>
<ul> <li>RT: CPAN's request tracker (report bugs here) <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=Statistics-R-IO&gt;</p> </li> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/Statistics-R-IO&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/Statistics-R-IO&gt;</p> </li> <li>Search CPAN <p>&lt;http://search.cpan.org/dist/Statistics-R-IO/&gt;</p> </li>
</ul> <h2>AUTHOR</h2>
<p>Davor Cubranic &lt;cubranic@stat.ubc.ca&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2017 by University of British Columbia.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 3, June 2007
</pre>
