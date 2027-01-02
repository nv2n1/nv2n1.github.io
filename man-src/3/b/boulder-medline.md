---
title: "Boulder::Medline(3)"
name: "boulder-medline"
section: "3"
letter: "b"
url: "/docs/linux/man/3-boulder-medline/"
description: "Boulder::Medline – Fetch Medline data records as parsed Boulder Stones"
---

<p>Boulder::Medline – Fetch Medline data records as parsed Boulder Stones</p> <h2>SYNOPSIS</h2>
<pre><code>  # parse a file of Medline records
  $ml = new Boulder::Medline(-accessor=&gt;'File',
                             -param =&gt; '/data/medline/medline.txt');
  while (my $s = $ml-&gt;get) {
    print $s-&gt;Identifier;
    print $s-&gt;Abstract;
  }
  # parse flatfile  yourself
  open (ML,"/data/medline/medline.txt");
  local $/ = "*RECORD*";
  while (&lt;ML&gt;) {
     my $s = Boulder::Medline-&gt;parse($_);
     # etc.
  }</code></pre><h2>DESCRIPTION</h2>
<p>Boulder::Medline provides retrieval and parsing services for Medline records</p>
<p>Boulder::Medline provides retrieval and parsing services for NCBI Medline records. It returns Medline entries in Stone format, allowing easy access to the various fields and values. Boulder::Medline is a descendent of Boulder::Stream, and provides a stream-like interface to a series of Stone objects.</p>
<p>Access to Medline is provided by one <i>accessors</i>, which give access to local Medline database. When you create a new Boulder::Medline stream, you provide the accessors, along with accessor-specific parameters that control what entries to fetch. The accessors is:</p>
<dl> 
<dt>File</dt> 
<dd>This provides access to local Medline entries by reading from a flat file. The stream will return a Stone corresponding to each of the entries in the file, starting from the top of the file and working downward. The parameter is the path to the local file.</dd>
</dl>
<p>It is also possible to parse a single Medline entry from a text string stored in a scalar variable, returning a Stone object.</p> <h3>Boulder::Medline methods</h3>
<p>This section lists the public methods that the <i>Boulder::Medline</i> class makes available.</p>
<dl> 
<dt><b>new()</b></dt> 
<dd> <pre>   # Local fetch via File
   $ml=new Boulder::Medline(-accessor  =&gt;  'File',
                            -param     =&gt;  '/data/medline/medline.txt');
    </pre> <p>The <b>new()</b> method creates a new <i>Boulder::Medline</i> stream on the accessor provided. The only possible accessors is <b>File</b>. If successful, the method returns the stream object. Otherwise it returns undef.</p> <p><b>new()</b> takes the following arguments:</p>  <pre>        -accessor       Name of the accessor to use
        -param          Parameters to pass to the accessor
    </pre> <p>Specify the accessor to use with the <b>-accessor</b> argument. If not specified, it defaults to <b>File</b>.</p> <p><b>-param</b> is an accessor-specific argument. The possibilities is:</p> <p>For <b>File</b>, the <b>-param</b> argument must point to a string-valued scalar, which will be interpreted as the path to the file to read Medline entries from.</p> </dd> 
<dt><b>get()</b></dt> 
<dd>The <b>get()</b> method is inherited from <i>Boulder::Stream</i>, and simply returns the next parsed Medline Stone, or undef if there is nothing more to fetch. It has the same semantics as the parent class, including the ability to restrict access to certain top-level tags.</dd> 
<dt><b>put()</b></dt> 
<dd>The <b>put()</b> method is inherited from the parent Boulder::Stream class, and will write the passed Stone to standard output in Boulder format. This means that it is currently not possible to write a Boulder::Medline object back into Medline flatfile form.</dd>
</dl> <h2>OUTPUT TAGS</h2>
<p>The tags returned by the parsing operation are taken from the MEDLARS definition file MEDDOC.DOC</p> <h3>Top-Level Tags</h3>
<p>These are tags that appear at the top level of the parsed Medline entry.</p>

<pre>    ABSTRACT
    ABSTRACT AUTHOR
    ADDRESS
    AUTHOR
    CALL NUMBER
    CAS REGISTRY/EC NUMBER
    CLASS UPDATE DATE
    COMMENTS
    COUNTRY
    DATE OF ENTRY
    DATE OF PUBLICATION
    ENGLISH ABSTRACT INDICATOR
    ENTRY MONTH
    GENE SYMBOL
    ID NUMBER
    INDEXING PRIORITY
    ISSN
    ISSUE/PART/SUPPLEMENT
    JOURNAL SUBSET
    JOURNAL TITLE CODE
    LANGUAGE
    LAST REVISION DATE
    MACHINE-READABLE IDENTIFIER
    MeSH HEADING
    NO-AUTHOR INDICATOR
    NOT FOR PUBLICATION
    NUMBER OF REFERENCES
    PAGINATION
    PERSONAL NAME AS SUBJECT
    PUBLICATION TYPE
    RECORD ORIGINATOR
    SECONDARY SOURCE ID
    SPECIAL LIST INDICATOR
    TITLE
    TITLE ABBREVIATION
    TRANSLITERATED/VERNACULAR  TITLE
    UNIQUE IDENTIFIER
    VOLUME ISSUE
</pre>
<dl> 
<dt>Identifier</dt> 
<dd>The Medline identifier of this entry. Identifier is a single-value tag. <p>Example:</p>  <pre>      my $identifierNo = $s-&gt;Identifier;
    </pre> </dd> 
<dt>Title</dt> 
<dd>The Medline title for this entry. <p>Example: <br/> my $titledef=$s-&gt;Title;</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Boulder, Boulder::Blast, Boulder::Genbank</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lstein@cshl.org&gt;. Luca I.G. Toldo &lt;luca.toldo@merck.de&gt;</p>
<p>Copyright (c) 1997 Lincoln D. Stein Copyright (c) 1999 Luca I.G. Toldo</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See DISCLAIMER.txt for disclaimers of warranty.</p>
