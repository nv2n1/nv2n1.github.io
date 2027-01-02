---
title: "MARC::File::MiJ(3)"
name: "marc-file-mij"
section: "3"
letter: "m"
url: "/docs/linux/man/3-marc-file-mij/"
description: "MARC::File::MiJ – Read newline-delimited marc-in-json files"
---

<p>MARC::File::MiJ – Read newline-delimited marc-in-json files</p> <h2>VERSION</h2>
<p>Version 0.04</p> <h2>SYNOPSIS</h2>
<p>Use by itself or with MARC::Batch</p><pre><code>    use MARC::Batch;
    use MARC::File::MiJ;
    my $reader = new MARC::Batch('MiJ', $jsonfilename);
    while (my $r = $batch-&gt;next) { ... }
    # or, use it without MARC::Batch
    my $reader = MARC::File::MiJ-&gt;in($jsonfilename);</code></pre><h2>DESCRIPTION</h2>
<p>A subclass of MARC::File for reading MARC records encoded as newline-delimited marc-in-json, as supported by pymarc/ruby-marc/marc4j and described at http://dilettantes.code4lib.org/blog/2010/09/a-proposal-to-serialize-marc-in-json/.</p> <h2>SUBROUTINES/METHODS</h2> <h3><b>_next()</b></h3>
<p>The underlying &quot;next&quot; that pulls the next line from the filehandle;</p> <h3>decode(json)</h3> <h3>encode</h3> <h2>AUTHOR</h2>
<p>Bill Dueber, &quot;&lt;dueberb at umich.edu&gt;&quot;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-MARC-File-MiJ at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=MARC-File-MiJ&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc MARC::File::MiJ
</pre>
<p>You can also look for information at:</p>
<ul> <li>RT: CPAN's request tracker (report bugs here) <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=MARC-File-MiJ&gt;</p> </li> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/MARC-File-MiJ&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/MARC-File-MiJ&gt;</p> </li> <li>Search CPAN <p>&lt;http://search.cpan.org/dist/MARC-File-MiJ/&gt;</p> </li>
</ul>  <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2013 Bill Dueber.</p>
<p>This software is free software and may be distributed under the same terms as Perl itself.</p>
