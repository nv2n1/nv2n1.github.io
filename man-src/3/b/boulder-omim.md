---
title: "Boulder::Omim(3)"
name: "boulder-omim"
section: "3"
letter: "b"
url: "/docs/linux/man/3-boulder-omim/"
description: "Boulder::Omim – Fetch Omim data records as parsed Boulder Stones"
---

<p>Boulder::Omim – Fetch Omim data records as parsed Boulder Stones</p> <h2>SYNOPSIS</h2>
<pre><code>  # parse a file of Omim records
  $om = new Boulder::Omim(-accessor=&gt;'File',
                             -param =&gt; '/data/omim/omim.txt');
  while (my $s = $om-&gt;get) {
    print $s-&gt;Identifier;
    print $s-&gt;Text;
  }
  # parse flatfile records yourself
  open (OM,"/data/omim/omim.txt");
  local $/ = "*RECORD*";
  while (&lt;OM&gt;) {
     my $s = Boulder::Omim-&gt;parse($_);
     # etc.
  }</code></pre><h2>DESCRIPTION</h2>
<p>Boulder::Omim provides retrieval and parsing services for OMIM records</p>
<p>Boulder::Omim provides retrieval and parsing services for NCBI Omim records. It returns Omim entries in Stone format, allowing easy access to the various fields and values. Boulder::Omim is a descendent of Boulder::Stream, and provides a stream-like interface to a series of Stone objects.</p>
<p>Access to Omim is provided by one <i>accessors</i>, which give access to local Omim database. When you create a new Boulder::Omim stream, you provide the accessors, along with accessor-specific parameters that control what entries to fetch. The accessors is:</p>
<dl> 
<dt>File</dt> 
<dd>This provides access to local Omim entries by reading from a flat file (typically omim.txt file downloadable from NCBI's Ftp site). The stream will return a Stone corresponding to each of the entries in the file, starting from the top of the file and working downward. The parameter is the path to the local file.</dd>
</dl>
<p>It is also possible to parse a single Omim entry from a text string stored in a scalar variable, returning a Stone object.</p> <h3>Boulder::Omim methods</h3>
<p>This section lists the public methods that the <i>Boulder::Omim</i> class makes available.</p>
<dl> 
<dt><b>new()</b></dt> 
<dd> <pre>   # Local fetch via File
   $om=new Boulder::Omim(-accessor  =&gt;  'File',
                            -param     =&gt;  '/data/omim/omim.txt');
    </pre> <p>The <b>new()</b> method creates a new <i>Boulder::Omim</i> stream on the accessor provided. The only possible accessors is <b>File</b>. If successful, the method returns the stream object. Otherwise it returns undef.</p> <p><b>new()</b> takes the following arguments:</p>  <pre>        -accessor       Name of the accessor to use
        -param          Parameters to pass to the accessor
    </pre> <p>Specify the accessor to use with the <b>-accessor</b> argument. If not specified, it defaults to <b>File</b>.</p> <p><b>-param</b> is an accessor-specific argument. The possibilities is:</p> <p>For <b>File</b>, the <b>-param</b> argument must point to a string-valued scalar, which will be interpreted as the path to the file to read Omim entries from.</p> </dd> 
<dt><b>get()</b></dt> 
<dd>The <b>get()</b> method is inherited from <i>Boulder::Stream</i>, and simply returns the next parsed Omim Stone, or undef if there is nothing more to fetch. It has the same semantics as the parent class, including the ability to restrict access to certain top-level tags.</dd> 
<dt><b>put()</b></dt> 
<dd>The <b>put()</b> method is inherited from the parent Boulder::Stream class, and will write the passed Stone to standard output in Boulder format. This means that it is currently not possible to write a Boulder::Omim object back into Omim flatfile form.</dd>
</dl> <h2>OUTPUT TAGS</h2>
<p>The tags returned by the parsing operation are taken from the names shown in the network Entrez interface to Omim.</p> <h3>Top-Level Tags</h3>
<p>These are tags that appear at the top level of the parsed Omim entry.</p>
<dl> 
<dt>Identifier</dt> 
<dd>The Omim identifier of this entry. Identifier is a single-value tag. <p>Example:</p>  <pre>      my $identifierNo = $s-&gt;Identifier;
    </pre> </dd> 
<dt>Title</dt> 
<dd>The Omim title for this entry. <p>Example: <br/> my $titledef=$s-&gt;Title;</p> </dd> 
<dt>Text The Text of this Omim entry</dt> 
<dd>Example: <br/> my $thetext=$s-&gt;Text;</dd> 
<dt>Mini The text condensed version, also called &quot;Mini&quot; in Entrez interface</dt> 
<dd>Example: <br/> my $themini=$s-&gt;Mini;</dd> 
<dt>SeeAlso References to other relevant work.</dt> 
<dd>Example: <br/> my $thereviews=$s-&gt;Reviews;</dd> 
<dt>CreationDate This field contains the name of the person who originated the initial entry in OMIM and the date it appeared in the database. The entry may have been subsequently added to, edited, or totally rewritten by others, and their attribution is listed in the CONTRIBUTORS field.</dt> 
<dd>Example: <br/> my $theCreation=$s-&gt;CreationDate;</dd> 
<dt>Contributors This field contains a list, in chronological order, of the persons who have contributed significantly to the content of the MIM entry. The name is followed by &quot;updated&quot;, &quot;edited&quot; or &quot;re-created&quot;.</dt> 
<dd>Example: <br/> my @theContributors=$s-&gt;Contributors;</dd> 
<dt>History This field contains the edit history of this record, with an identifier and a date in which minor changes had been performed on the record.</dt> 
<dd>Example: <br/> my @theHistory=$s-&gt;History;</dd> 
<dt>References The references cited in the entry. Example: my @theReferences=$s-&gt;References;</dt> 
 
<dt>ClinicalSynopsis The content of the Clinical Synopsis data field. Example: my @theClinicalSynopsis=$s-&gt;ClinicalSynopsis;</dt> 
 
<dt>AllelicVariants The Allelic Variants Example: my @theAllelicVariants=$s-&gt;AllelicVariants;</dt> 

</dl> <h2>SEE ALSO</h2>
<p>Boulder, Boulder::Blast, Boulder::Genbank</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lstein@cshl.org&gt;. Luca I.G. Toldo &lt;luca.toldo@merck.de&gt;</p>
<p>Copyright (c) 1997 Lincoln D. Stein Copyright (c) 1999 Luca I.G. Toldo</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See DISCLAIMER.txt for disclaimers of warranty.</p>
