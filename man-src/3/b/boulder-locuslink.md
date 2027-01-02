---
title: "Boulder::LocusLink(3)"
name: "boulder-locuslink"
section: "3"
letter: "b"
url: "/docs/linux/man/3-boulder-locuslink/"
description: "Boulder::LocusLink – Fetch LocusLink data records as parsed Boulder Stones"
---

<p>Boulder::LocusLink – Fetch LocusLink data records as parsed Boulder Stones</p> <h2>SYNOPSIS</h2>
<pre><code>  # parse a file of LocusLink records
  $ll = new Boulder::LocusLink(-accessor=&gt;'File',
                             -param =&gt; '/home/data/LocusLink/LL_tmpl');
  while (my $s = $ll-&gt;get) {
    print $s-&gt;Identifier;
    print $s-&gt;Gene;
  }
  # parse flatfile records yourself
  open (LL,"/home/data/LocusLink/LL_tmpl");
  local $/ = "*RECORD*";
  while (&lt;LL&gt;) {
     my $s = Boulder::LocusLink-&gt;parse($_);
     # etc.
  }</code></pre><h2>DESCRIPTION</h2>
<p>Boulder::LocusLink provides retrieval and parsing services for LocusLink records</p>
<p>Boulder::LocusLink provides retrieval and parsing services for NCBI LocusLink records. It returns Unigene entries in Stone format, allowing easy access to the various fields and values. Boulder::LocusLink is a descendent of Boulder::Stream, and provides a stream-like interface to a series of Stone objects.</p>
<p>Access to LocusLink is provided by one <i>accessors</i>, which give access to local LocusLink database. When you create a new Boulder::LocusLink stream, you provide the accessors, along with accessor-specific parameters that control what entries to fetch. The accessors is:</p>
<dl> 
<dt>File</dt> 
<dd>This provides access to local LocusLink entries by reading from a flat file (typically Hs.dat file downloadable from NCBI's Ftp site). The stream will return a Stone corresponding to each of the entries in the file, starting from the top of the file and working downward. The parameter is the path to the local file.</dd>
</dl>
<p>It is also possible to parse a single LocusLink entry from a text string stored in a scalar variable, returning a Stone object.</p> <h3>Boulder::LocusLink methods</h3>
<p>This section lists the public methods that the <i>Boulder::LocusLink</i> class makes available.</p>
<dl> 
<dt><b>new()</b></dt> 
<dd> <pre>   # Local fetch via File
   $ug=new Boulder::LocusLink(-accessor  =&gt;  'File',
                            -param     =&gt;  '/data/LocusLink/Hs.dat');
    </pre> <p>The <b>new()</b> method creates a new <i>Boulder::LocusLink</i> stream on the accessor provided. The only possible accessors is <b>File</b>. If successful, the method returns the stream object. Otherwise it returns undef.</p> <p><b>new()</b> takes the following arguments:</p>  <pre>        -accessor       Name of the accessor to use
        -param          Parameters to pass to the accessor
    </pre> <p>Specify the accessor to use with the <b>-accessor</b> argument. If not specified, it defaults to <b>File</b>.</p> <p><b>-param</b> is an accessor-specific argument. The possibilities is:</p> <p>For <b>File</b>, the <b>-param</b> argument must point to a string-valued scalar, which will be interpreted as the path to the file to read LocusLink entries from.</p> </dd> 
<dt><b>get()</b></dt> 
<dd>The <b>get()</b> method is inherited from <i>Boulder::Stream</i>, and simply returns the next parsed LocusLink Stone, or undef if there is nothing more to fetch. It has the same semantics as the parent class, including the ability to restrict access to certain top-level tags.</dd> 
<dt><b>put()</b></dt> 
<dd>The <b>put()</b> method is inherited from the parent Boulder::Stream class, and will write the passed Stone to standard output in Boulder format. This means that it is currently not possible to write a Boulder::LocusLink object back into LocusLink flatfile form.</dd>
</dl> <h2>OUTPUT TAGS</h2>
<p>The tags returned by the parsing operation are taken from the names shown in the Flat file Hs.dat since no better description of them is provided yet by the database source producer.</p> <h3>Top-Level Tags</h3>
<p>These are tags that appear at the top level of the parsed LocusLink entry.</p>
<dl> 
<dt>Identifier</dt> 
<dd>The LocusLink identifier of this entry. Identifier is a single-value tag. <p>Example:</p>  <pre>      my $identifierNo = $s-&gt;Identifier;
    </pre> </dd> 
<dt>Current_locusid</dt> 
<dd>If a locus has been merged with another, the Current_locusid contains the previous LOCUSID line (A bit confusing, shall be called &quot;previous_locusid&quot;, but this is defined in NCBI README File ... ). <p>Example: <br/> my $prevlocusid=$s-&gt;Current_locusid;</p> </dd> 
<dt>Organism Source species ased on NCBI's Taxonomy</dt> 
<dd>Example: <br/> my $theorganism=$s-&gt;Organism;</dd> 
<dt>Status Type of reference sequence record. If &quot;PROVISIONAL&quot; then means that is generated automatically from existing Genbank record and information stored in the LocusLink database, no curation. If &quot;REVIEWED&quot; than it means that is generated from the most representative complete GenBank sequence or merge of GenBank sequenes and from information stored in the LocusLink database</dt> 
<dd>Example: <br/> my $thestatus=$s-&gt;Status;</dd> 
<dt>LocAss Here comes a complex record ... made up of LOCUS_STRING, NM The value in the LOCUS field of the RefSeq record , NP The RefSeq accession number for an mRNA record, PRODUCT The name of the produc tof this transcript, TRANSVAR a variant-specific description, ASSEMBLY The Genbank accession used to assemble the refseq record</dt> 
<dd>Example: <br/> my $theprod=$s-&gt;LocAss-&gt;Product;</dd> 
<dt>AccProt Here comes a complex record ... made up of ACCNUM	 Nucleotide sequence accessio number TYPE e=EST, m=mRNA, g=Genomic PROT set of PID values for the coding region or regions annotated on the nucleotide record. The first value is the PID (an integer or null), then either MMDB or na, separated from the PID by a |. If MMDB is present, it indicates there are structur edata available for a protein related to the protein referenced by the PID Example: my $theprot=$s-&gt;AccProt-&gt;Prot;</dt> 
 
<dt>OFFICIAL_SYMBOL The symbol used for gene reports, validated by the appropriate nomenclature committee</dt> 
 
<dt>PREFERRED_SYMBOL Interim symbol used for display</dt> 
 
<dt>OFFICIAL_GENE_NAME The gene description used for gene reports validate by the appropriate nomenclatur eommittee. If the symbol is official, the gene name will be official. No records will have both official and interim nomenclature.</dt> 
 
<dt>PREFERRED_GENE_NAME Interim used for display</dt> 
 
<dt>PREFERRED_PRODUCT The name of the product used in the RefSeq record</dt> 
 
<dt>ALIAS_SYMBOL Other symbols associated with this gene</dt> 
 
<dt>ALIAS_PROT Other protein names associated with this gene</dt> 
 
<dt>PhenoTable A complex record made up of Phenotype Phenotype_ID</dt> 
 
<dt>SUmmary</dt> 
 
<dt>Unigene</dt> 
 
<dt>Omim</dt> 
 
<dt>Chr</dt> 
 
<dt>Map</dt> 
 
<dt>STS</dt> 
 
<dt>ECNUM</dt> 
 
<dt>ButTable BUTTON LINK</dt> 
 
<dt>DBTable DB_DESCR DB_LINK</dt> 
 
<dt>PMID a subset of publications associated with this locus with the link being the PubMed unique identifier comma separated</dt> 

</dl> <h2>SEE ALSO</h2>
<p>Boulder, Boulder::Blast, Boulder::Genbank</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lstein@cshl.org&gt;. Luca I.G. Toldo &lt;luca.toldo@merck.de&gt;</p>
<p>Copyright (c) 1997 Lincoln D. Stein Copyright (c) 1999 Luca I.G. Toldo</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See DISCLAIMER.txt for disclaimers of warranty.</p>
