---
title: "MARC::Record::MiJ(3)"
name: "marc-record-mij"
section: "3"
letter: "m"
url: "/docs/linux/man/3-marc-record-mij/"
description: "MARC::Record::MiJ – Convert MARC::Record to/from marc-in-json structure"
---

<p>MARC::Record::MiJ – Convert MARC::Record to/from marc-in-json structure</p> <h2>VERSION</h2>
<p>Version 0.04</p> <h2>SYNOPSIS</h2>
<pre><code>  use MARC::Record;
  use MARC::Record::MIJ
  my $str = get_marc_in_json_from_somewhere;
  # The most common use will be to use methods monkeypatched into MARC::Record
  my $r = MARC::Record-&gt;new_from_mij($str);
  my $json = $r-&gt;to_mij;
  # You can also work with the underlying hash/array structure if you're dealing with
  # json serialization/deserialization on your own
  my $mij_structure = $r-&gt;to_mij_structure;
  my $r = MARC::Record-&gt;new_from_mij_structure($mij_structure);
  # You can also call things on MARC::Record::MiJ
  my $r = MARC::Record::MiJ-&gt;new($str);
  my $json = MARC::Record::MiJ-&gt;to_mij($r);
  my $mij_structure = MARC::Record::MiJ-&gt;to_mij_structure($r);
  my $r = MARC::Record::MiJ-&gt;new_from_mij_structure($mij_structure);</code></pre><h2>DESCRIPTION</h2>
<p>Reads and writes MARC-in-JSON structures and strings as supported by pymarc/ruby-marc/marc4j and described at http://dilettantes.code4lib.org/blog/2010/09/a-proposal-to-serialize-marc-in-json/</p>
<p>Don't confuse with another (incompatible) JSON encoding in the module &quot;MARC::File::JSON&quot;, which to the best of my knowledge isn't supported by other readers/writers.</p>
<p>For reading, you probably don't need to use this directly; take a look at &quot;MARC::File::MiJ&quot; for reading in newline-delimited marc-in-json files by itself or in conjunction with &quot;MARC::Batch&quot;.</p>
<p>The MARC::Record distribution doesn't so much do do writing out files. You can do something like this:</p>

<pre>    # convert file from marc binary to marc-in-json
    use MARC::Batch;
    use MARC::Record::MiJ;
    my $batch = MARC::Batch-&gt;new('USMARC', 'file.mrc');
    open(my $jsonfile, '&gt;', 'file.ndj' );
    while (my $r = $batch-&gt;next) {
      print $jsonfile MARC::Record::MiJ-&gt;to_mij($r), &quot;\n&quot;;
    }
    close $jsonfile;
</pre>
<p>...to produce newline-delimited marc-in-json from a binary file.</p> <h2>SUBROUTINES/METHODS</h2> <h3>json</h3>
<p>Get a json object to work with (memoized). We want to control it so we make sure it's not doing anything pretty (like, say, putting newlines in, which woudl make it harder to produce newline-delimited json file).</p> <h3>new($str)</h3>
<p>Take a JSON string and turn it into a MARC::Record object</p> <h3>to_mij($r)</h3>
<p>Take a record; return a JSON string</p> <h3>MARC::Record::JSON-&gt;to_mij_structure($r)</h3>
<p>Turn a record into a marc-in-json compatible hash; return the hash pointer</p> <h3>controlfield_to_mij_structure($field)</h3>
<p>Turn a MARC::Record controlfield into an appropriate hash</p> <h3>valuefield_to_mij_structure($field)</h3>
<p>Turn a MARC::Record valuefield into an appropriate hash</p> <h3>subfield_to_mij_structure($sf)</h3>
<p>Turn a MARC::Record subfield pair (arrayref duple of code/value) into an appropriate hash</p> <h3>my $r = MARC::Record::JSON-&gt;new_from_mij_structure($mij_structure)</h3>
<p>Given a marc-in-json structure, return a MARC::Record object</p> <h3>new_field_from_mij_structure($f)</h3>
<p>Given a field structure, create an appropriate (control or variable) field</p> <h3>new_datafield_from_mij_structure</h3>
<p>Support for new_field_from_mij_structure; do the more complex work of creating a datafield</p> <h2>Monkeypatching MARC::Record</h2>
<p>Add new_from_mij_structure($mij_structure) and to_mij_structure() to MARC::Record</p>

<pre>  my $r = MARC::Record-&gt;new_from_mij_structure($mij_structure);
  $mij_structure = $r-&gt;to_mij_structure;
</pre> <h2>AUTHOR</h2>
<p>Bill Dueber, &quot;&lt;dueberb at umich.edu&gt;&quot;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-MARC-File-MiJ at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=MARC-File-MiJ&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc MARC::Record::MiJ
</pre>
<p>You can also look for information at:</p>
<ul> <li>RT: CPAN's request tracker (report bugs here) <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=MARC-File-MiJ&gt;</p> </li> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/MARC-File-MiJ&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/MARC-File-MiJ&gt;</p> </li> <li>Search CPAN <p>&lt;http://search.cpan.org/dist/MARC-File-MiJ/&gt;</p> </li>
</ul>  <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2013 Bill Dueber.</p>
<p>This software is free software and may be distributed under the same terms as Perl itself.</p>
