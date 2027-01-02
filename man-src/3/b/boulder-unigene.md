---
title: "Boulder::Unigene(3)"
name: "boulder-unigene"
section: "3"
letter: "b"
url: "/docs/linux/man/3-boulder-unigene/"
description: "Boulder::Unigene – Fetch Unigene data records as parsed Boulder Stones"
---

<p>Boulder::Unigene – Fetch Unigene data records as parsed Boulder Stones</p> <h2>SYNOPSIS</h2>
<pre><code>  # parse a file of Unigene records
  $ug = new Boulder::Unigene(-accessor=&gt;'File',
                             -param =&gt; '/data/unigene/Hs.dat');
  while (my $s = $ug-&gt;get) {
    print $s-&gt;Identifier;
    print $s-&gt;Gene;
  }
  # parse flatfile records yourself
  open (UG,"/data/unigene/Hs.dat");
  local $/ = "*RECORD*";
  while (&lt;UG&gt;) {
     my $s = Boulder::Unigene-&gt;parse($_);
     # etc.
  }</code></pre><h2>DESCRIPTION</h2>
<p>Boulder::Unigene provides retrieval and parsing services for UNIGENE records</p>
<p>Boulder::Unigene provides retrieval and parsing services for NCBI Unigene records. It returns Unigene entries in Stone format, allowing easy access to the various fields and values. Boulder::Unigene is a descendent of Boulder::Stream, and provides a stream-like interface to a series of Stone objects.</p>
<p>Access to Unigene is provided by one <i>accessors</i>, which give access to local Unigene database. When you create a new Boulder::Unigene stream, you provide the accessors, along with accessor-specific parameters that control what entries to fetch. The accessors is:</p>
<dl> 
<dt>File</dt> 
<dd>This provides access to local Unigene entries by reading from a flat file (typically Hs.dat file downloadable from NCBI's Ftp site). The stream will return a Stone corresponding to each of the entries in the file, starting from the top of the file and working downward. The parameter is the path to the local file.</dd>
</dl>
<p>It is also possible to parse a single Unigene entry from a text string stored in a scalar variable, returning a Stone object.</p> <h3>Boulder::Unigene methods</h3>
<p>This section lists the public methods that the <i>Boulder::Unigene</i> class makes available.</p>
<dl> 
<dt><b>new()</b></dt> 
<dd> <pre>   # Local fetch via File
   $ug=new Boulder::Unigene(-accessor  =&gt;  'File',
                            -param     =&gt;  '/data/unigene/Hs.dat');
    </pre> <p>The <b>new()</b> method creates a new <i>Boulder::Unigene</i> stream on the accessor provided. The only possible accessors is <b>File</b>. If successful, the method returns the stream object. Otherwise it returns undef.</p> <p><b>new()</b> takes the following arguments:</p>  <pre>        -accessor       Name of the accessor to use
        -param          Parameters to pass to the accessor
    </pre> <p>Specify the accessor to use with the <b>-accessor</b> argument. If not specified, it defaults to <b>File</b>.</p> <p><b>-param</b> is an accessor-specific argument. The possibilities is:</p> <p>For <b>File</b>, the <b>-param</b> argument must point to a string-valued scalar, which will be interpreted as the path to the file to read Unigene entries from.</p> </dd> 
<dt><b>get()</b></dt> 
<dd>The <b>get()</b> method is inherited from <i>Boulder::Stream</i>, and simply returns the next parsed Unigene Stone, or undef if there is nothing more to fetch. It has the same semantics as the parent class, including the ability to restrict access to certain top-level tags.</dd> 
<dt><b>put()</b></dt> 
<dd>The <b>put()</b> method is inherited from the parent Boulder::Stream class, and will write the passed Stone to standard output in Boulder format. This means that it is currently not possible to write a Boulder::Unigene object back into Unigene flatfile form.</dd>
</dl> <h2>OUTPUT TAGS</h2>
<p>The tags returned by the parsing operation are taken from the names shown in the Flat file Hs.dat since no better description of them is provided yet by the database source producer.</p> <h3>Top-Level Tags</h3>
<p>These are tags that appear at the top level of the parsed Unigene entry.</p>
<dl> 
<dt>Identifier</dt> 
<dd>The Unigene identifier of this entry. Identifier is a single-value tag. <p>Example:</p>  <pre>      my $identifierNo = $s-&gt;Identifier;
    </pre> </dd> 
<dt>Title</dt> 
<dd>The Unigene title for this entry. <p>Example: <br/> my $titledef=$s-&gt;Title;</p> </dd> 
<dt>Gene The Gene associated with this Unigene entry</dt> 
<dd>Example: <br/> my $thegene=$s-&gt;Gene;</dd> 
<dt>Cytoband The cytological band position of this entry</dt> 
<dd>Example: <br/> my $thecytoband=$s-&gt;Cytoband;</dd> 
<dt>Counts The number of EST in this record</dt> 
<dd>Example: <br/> my $thecounts=$s-&gt;Counts;</dd> 
<dt>LocusLink The id of the LocusLink entry associated with this record</dt> 
<dd>Example: <br/> my $thelocuslink=$s-&gt;LocusLink;</dd> 
<dt>Chromosome This field contains a list, of the chromosomes numbers in which this entry has been linked</dt> 
<dd>Example: <br/> my @theChromosome=$s-&gt;Chromosome;</dd>
</dl> <h3>STS Multiple records in the form ^STS ACC=XXXXXX NAME=YYYYYY</h3>
<dl> 
<dt>ACC</dt> 
 
<dt>NAME</dt> 

</dl> <h3>TXMAP Multiple records in the form ^TXMAP XXXXXXX; MARKER=YYYYY; RHPANEL=ZZZZ</h3>
<p>The TXMAP tag points to a Stone record that contains multiple subtags. Each subtag is the name of a feature which points, in turn, to a Stone that describes the feature's location and other attributes.</p>
<p>Each feature will contain one or more of the following subtags:</p>
<dl> 
<dt>MARKER</dt> 
 
<dt>RHPANEL</dt> 

</dl> <h3>PROTSIM Multiple records in the form ^PROTSIM ORG=XXX; PROTID=DBID:YYY; PCT=ZZZ; ALN=QQQQ Where DBID is PID for indicate presence of GenPept identifier, SP to indicate SWISSPROT identifier, PIR to indicate PIR identifier, PRF to indicate ???</h3>
<dl> 
<dt>ORG</dt> 
 
<dt>PROTID</dt> 
 
<dt>PCT</dt> 
 
<dt>ALN</dt> 

</dl> <h3>SEQUENCE Multiple records in the form ^SEQUENCE ACC=XXX; NID=YYYY; PID = CLONE= END= LID=</h3>
<dl> 
<dt>ACC</dt> 
 
<dt>NID</dt> 
 
<dt>PID</dt> 
 
<dt>CLONE</dt> 
 
<dt>END</dt> 
 
<dt>LID</dt> 

</dl> <h2>SEE ALSO</h2>
<p>Boulder, Boulder::Blast, Boulder::Genbank</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lstein@cshl.org&gt;. Luca I.G. Toldo &lt;luca.toldo@merck.de&gt;</p>
<p>Copyright (c) 1997 Lincoln D. Stein Copyright (c) 1999 Luca I.G. Toldo</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See DISCLAIMER.txt for disclaimers of warranty.</p>
