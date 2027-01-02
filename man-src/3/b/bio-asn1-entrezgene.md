---
title: "Bio::ASN1::EntrezGene(3)"
name: "bio-asn1-entrezgene"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-asn1-entrezgene/"
description: "Bio::ASN1::EntrezGene – Regular expression-based Perl Parser for NCBI Entrez Gene."
---

<p>Bio::ASN1::EntrezGene – Regular expression-based Perl Parser for NCBI Entrez Gene.</p> <h2>VERSION</h2>
<p>version 1.73</p> <h2>SYNOPSIS</h2>
<pre><code>  use Bio::ASN1::EntrezGene;
  my $parser = Bio::ASN1::EntrezGene-&gt;new('file' =&gt; "Homo_sapiens");
  while(my $result = $parser-&gt;next_seq)
  {
    # extract data from $result, or Dumpvalue-&gt;new-&gt;dumpValue($result);
  }
  # a new way to get the $result data hash for a particular gene id:
  use Bio::ASN1::EntrezGene::Indexer;
  my $inx = Bio::ASN1::EntrezGene::Indexer-&gt;new(-filename =&gt; 'entrezgene.idx');
  my $seq = $inx-&gt;fetch_hash(10); # returns $result for Entrez Gene record
                                  # with geneid 10
  # note that the index file 'entrezgene.idx' can be created as follows
  my $inx = Bio::ASN1::EntrezGene::Indexer-&gt;new(
    -filename =&gt; 'entrezgene.idx',
    -write_flag =&gt; 'WRITE');
  $inx-&gt;make_index('Homo_sapiens', 'Mus_musculus'); # files come from NCBI download
  # for more detail please refer to Bio::ASN1::EntrezGene::Indexer perldoc</code></pre><h2>DESCRIPTION</h2>
<p>Bio::ASN1::EntrezGene is a regular expression-based Perl Parser for NCBI Entrez Gene genome databases (&lt;http://www.ncbi.nih.gov/entrez/query.fcgi?db=gene&gt;). It parses an ASN.1-formatted Entrez Gene record and returns a data structure that contains all data items from the gene record.</p>
<p>The parser will report error &amp; line number if input data does not conform to the NCBI Entrez Gene genome annotation file format.</p>
<p>Note that it is possible to provide reading of all NCBI's ASN.1-formatted files through simple variations of the Entrez Gene parser (I need more investigation to be sure, but at least the sequence parser is a very simple variation on Entrez Gene parser and works well).</p>
<p>It took the parser version 1.0 11 minutes to parse the human genome Entrez Gene file on one 2.4 GHz Intel Xeon processor. The addition of validation and error reporting in 1.03 and handling of new Entrez Gene format slowed the parser down about 40%.</p>
<p>Since V1.07, this package also included an indexer that runs pretty fast (it takes 21 seconds for the indexer to index the human genome on the same processor). Therefore the combination of the modules would allow user to retrieve and parse arbitrary records.</p> <h2>ATTRIBUTES</h2> <h3>maxerrstr</h3>
<pre>  Parameters: $maxerrstr (optional) - maximum number of characters after
                offending element, used by error reporting, default is 20
  Example:    $parser-&gt;maxerrstr(20);
  Function:   get/set maxerrstr.
  Returns:    maxerrstr.
  Notes:
</pre> <h3>input_file</h3>
<pre>  Parameters: $filename for file that contains Entrez Gene record(s)
  Example:    $parser-&gt;input_file($filename);
  Function:   Takes in name of a file containing Entrez Gene records.
              opens the file and stores file handle
  Returns:    none.
  Notes:      Attempts to open file larger than 2 GB even on Perl that
                does not support 2 GB file (accomplished by calling
                &quot;cat&quot; and piping output. On OS that does not have &quot;cat&quot;
                error message will be displayed)
</pre> <h2>METHODS</h2> <h3>new</h3>
<pre>  Parameters: maxerrstr =&gt; 20 (optional) - maximum number of characters after
                offending element, used by error reporting, default is 20
              file or -file =&gt; $filename (optional) - name of the file to be
                parsed. call next_seq to parse!
              fh or -fh =&gt; $filehandle (optional) - handle of the file to be
                parsed.
  Example:    my $parser = Bio::ASN1::EntrezGene-&gt;new();
  Function:   Instantiate a parser object
  Returns:    Object reference
  Notes:      Setting file or fh will reset line numbers etc. that are used
                for error reporting purposes, and seeking on file handle would
                mess up linenumbers!
</pre> <h3>parse</h3>
<pre>  Parameters: $string that contains Entrez Gene record,
              $trimopt (optional) that specifies how the data structure
                returned should be trimmed. 2 is recommended and
                default
              $noreset (optional) that species that line number should not
                be reset
              DEPRECATED as external function!!! Do not call this function
                directly!  Call next_seq() instead
  Example:    my $value = $parser-&gt;parse($text); # DEPRECATED as
                # external function!!! Do not call this function
                # directly!  Call next_seq() instead
  Function:   Takes in a string representing Entrez Gene record, parses
                the record and returns a data structure.
  Returns:    A data structure containing all data items from the Entrez
                Gene record.
  Notes:      DEPRECATED as external function!!! Do not call this function
                directly!  Call next_seq() instead
              $string should not contain 'EntrezGene ::=' at beginning!
</pre> <h3>next_seq</h3>
<pre>  Parameters: $trimopt (optional) that specifies how the data structure
                returned should be trimmed. option 2 is recommended and
                default
  Example:    my $value = $parser-&gt;next_seq();
  Function:   Use the file handle generated by input_file, parses the next
                the record and returns a data structure.
  Returns:    A data structure containing all data items from the Entrez
                Gene record.
  Notes:      Must pass in a filename through new() or input_file() first!
              For details on how to use the $trimopt data trimming option
                please see comment for the trimdata method. An option
                of 2 is recommended and default
              The acceptable values for $trimopt include:
                1 - trim as much as possible
                2 (or 0, undef) - trim to an easy-to-use structure
                3 - no trimming (in version 1.06, prior to version
                    1.06, 0 or undef means no trimming)
</pre> <h3>trimdata</h3>
<pre>  Parameters: $hashref or $arrayref
              $trimflag (optional, see Notes)
  Example:    trimdata($datahash); # using the default flag
  Function:   recursively process all attributes of a hash/array
              hybrid and get rid of any arrayref that points to
              one-element arrays (trims data structure) depending on
              the optional flag.
  Returns:    none - trimming happenes in-place
  Notes:      This function is useful to compact a data structure produced by
                Bio::ASN1::EntrezGene::parse.
              The acceptable values for $trimopt include:
                1 - trim as much as possible
                2 (or 0, undef) - trim to an easy-to-use structure
                3 - no trimming (in version 1.06, prior to version
                    1.06, 0 or undef means no trimming)
</pre> <h3>fh</h3>
<pre>  Parameters: $filehandle (optional)
  Example:    trimdata($datahash); # using the default flag
  Function:   getter/setter for file handle
  Returns:    file handle for current file being parsed.
  Notes:      Use with care!
              Line number report would not be corresponding to file's line
                number if seek operation is performed on the file handle!
</pre> <h3>rawdata</h3>
<pre>  Parameters: none
  Example:    my $data = $parser-&gt;rawdata();
  Function:   Get the entrez gene data file that was just parsed
  Returns:    a string containing the ASN1-formatted Entrez Gene record
  Notes:      Must first parse a record then call this function!
              Could be useful in interpreting line number value in error
                report (if user did a seek on file handle right before parsing
                call)
</pre> <h2>INTERNAL METHODS</h2> <h3>_parse</h3>
<p>NCBI's Apr 05, 2005 format change forced much usage of lookahead, which would for sure slows parser down. But can't code efficiently without it.</p> <h2>PREREQUISITE</h2>
<p>None.</p> <h2>INSTALLATION</h2>
<p>Bio::ASN1::EntrezGene package can be installed &amp; tested as follows:</p>

<pre>  perl Makefile.PL
  make
  make test
  make install
</pre> <h2>SEE ALSO</h2>
<p>The parse_entrez_gene_example.pl script included in this package (please see the Bio-ASN1-EntrezGene-x.xx/examples directory) is a very important and near-complete demo on using this module to extract all data items from Entrez Gene records. Do check it out because in fact, this script took me about 3-4 times more time to make for my project than the parser V1.0 itself. Note that the example script was edited to leave out stuff specific to my internal project.</p>
<p>For details on various parsers I generated for Entrez Gene, example scripts that uses/benchmarks the modules, please see &lt;http://sourceforge.net/projects/egparser/&gt;. Those other parsers etc. are included in V1.05 download.</p> <h2>CITATION</h2>
<p>Liu, Mingyi, and Andrei Grigoriev. &quot;Fast parsers for Entrez Gene.&quot; Bioinformatics 21, no. 14 (2005): 3189-3190.</p> <h2>OPERATION SYSTEMS SUPPORTED</h2>
<p>Any OS that Perl runs on.</p> <h2>FEEDBACK</h2> <h3>Mailing lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org              - General discussion
  http://bioperl.org/Support.html    - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list: <i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bio-asn1-entrezgene/issues
</pre> <h2>AUTHOR</h2>
<p>Dr. Mingyi Liu &lt;mingyiliu@gmail.com&gt;</p> <h2>COPYRIGHT</h2>
<p>This software is copyright (c) 2005 by Mingyi Liu, 2005 by GPC Biotech AG, and 2005 by Altana Research Institute.</p>
<p>This software is available under the same terms as the perl 5 programming language system itself.</p>
