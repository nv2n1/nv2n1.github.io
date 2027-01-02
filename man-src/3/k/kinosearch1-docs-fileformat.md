---
title: "KinoSearch1::Docs::FileFormat(3)"
name: "kinosearch1-docs-fileformat"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kinosearch1-docs-fileformat/"
description: "KinoSearch1::Docs::FileFormat – overview of invindex file format"
---

<p>KinoSearch1::Docs::FileFormat – overview of invindex file format</p> <h2>OVERVIEW</h2>
<p>It is not necessary to understand the guts of the Lucene-derived &quot;invindex&quot; file format in order to use KinoSearch1, but it may be helpful if you are interested in tweaking for high performance, exotic usage, or debugging and development.</p>
<p>On a file system, all the files in an invindex exist in one, flat directory. Conceptually, the files have a hierarchical relationship: an invindex is made up of &quot;segments&quot;, each of which is an independent inverted index, and each segment is made up of several subsections.</p>

<pre>    [invindex]--|
                |-&quot;segments&quot; file
                |
                |-[segments]------|
                                  |--[seg _0]--|
                                  |            |--[postings]
                                  |            |--[stored fields]
                                  |            |--[deletions]
                                  |
                                  |--[seg _1]--|
                                  |            |--[postings]
                                  |            |--[stored fields]
                                  |            |--[deletions]
                                  |
                                  |--[ ... ]---|
</pre>
<p>The &quot;segments&quot; file keeps a list of the segments that make up an invindex. When a new segment is being written, KinoSearch1 may put files into the directory, but until the segments file is updated, a Searcher reading the index won't know about them.</p>
<p>Each segment is an independent inverted index. All the files which belong to a given segment share a common prefix which consists of an underscore followed by 1 or more decimal digits: _0, _67, _1058. A fully optimized index has only a single segment.</p>
<p>In theory there are many files which make up each segment. However, when you look inside an invindex not in the process of being updated, you'll probably see only the segments file and files with either a .cfs or .del extension. The .cfs file, a &quot;compound&quot; file which is consolidated when a segment is finalized, &quot;contains&quot; all the other per-segment files.</p>
<p>Segments are written once, and with the exception of the deletions file, are never modified once written. They are deleted when their data is written to new segments during the process of optimization.</p> <h2>A segment's component parts</h2>
<p>Each segment can be said to have four logical parts: postings, stored fields, the deletions file, and the term vectors data.</p> <h3>Stored fields</h3>
<p>The stored fields are organized into two files.</p>
<ul> <li>[seg_name]<b>.fdx</b> - Field inDeX - pointers to field data</li> <li>[seg_name]<b>.fdt</b> - Field DaTa - the actual stored fields</li>
</ul>
<p>When a document turns up as a hit in a search and must be retrieved, KinoSearch1 looks at the Field inDeX file to see where in the data file the document's stored fields start, then retrieves all of them from the .fdt file in one lump.</p>

<pre>    _1.fdx--|
            |--[doc#0  =&gt;   0]-----&gt;_1.fdt--|
            |                               |--[bodytext]
            |                               |--[title]
            |                               |--[url]
            |--[doc#1  =&gt; 305]-----&gt;_1.fdt--|             # byte 305
            |                               |--[bodytext]
            |                               |--[title]
            |                               |--[url]
            |--[...]---------------&gt;_1.fdt--|--[...]
</pre>
<p>If a field is marked as &quot;vectorized&quot;, its &quot;term vectors&quot; are also stored in the .fdx file.</p> <h3>Postings</h3>
<p>&quot;Posting&quot; is a technical term from the field of Information Retrieval which refers to an single instance of a one term indexing one document. If you are looking at the index in the back of a book, and you see that &quot;freedom&quot; is referenced on pages 8, 86, and 240, that would be three postings, which taken together form a &quot;posting list&quot;. The same terminology applies to an index in electronic form.</p>
<p>The postings data is spread out over 4 main files (not including field normalization data, which we'll get to in a moment). From lowest to highest in the hierarchy, they are...</p>
<p>[seg_name]<b>.prx</b> - PRoXimity data. A list of the positions at which terms appear in any given document. The .prx file is just a raw stream of VInts; the document numbers and terms are implicitly indicated by files higher up the hierarchy.</p>
<p>[seg_name]<b>.frq</b> - FReQuency data for terms. If a term has a frequency of 5 in a given document, that implies that there will be 5 entries in the .prx file. The terms themselves are implicitly specified by the .tis file.</p>

<pre>    _1.frq--|
            |--[doc#40 =&gt; 2]-----&gt;_1.prx--|--[54,107]
            |--[doc#0  =&gt; 1]-----&gt;_1.prx--|--[6]
            |--[doc#6  =&gt; 1]-----&gt;_1.prx--|--[504]
            |--[doc#36 =&gt; 3]-----&gt;_1.prx--|--[2,33,747]
            |--[...]-------------&gt;_1.frq--|--[...]
</pre>
<p>[seg_name]<b>.tis</b> - TermInfoS. Among the items stored here is the term's doc_freq, which is the number of documents the term appears in. If a term has a doc_freq of 22 in a given collection, that implies that there will be 22 corresponding entries in the .frq file. Terms are ordered lexically, first by field, then by term text.</p>

<pre>    _1.tis--|
            |--[...]-----------------------&gt;_1.frq--|--[...]
            |--[bodytext:mule      =&gt;  1]--&gt;_1.frq--|--[doc#40 =&gt; 2]
            |--[bodytext:multitude =&gt;  3]--&gt;_1.frq--|--[doc#0  =&gt; 1]
            |                                       |--[doc#6  =&gt; 1]
            |                                       |--[doc#36 =&gt; 3]
            |--[bodytext:navigate  =&gt;  1]--&gt;_1.frq--|--[doc#21 =&gt; 1]
            |--[...]-----------------------&gt;_1.frq--|--[...]
            |--[title:amendment    =&gt; 27]--&gt;_1.frq--|--[doc#21 =&gt; 1]
            |                                       |--[doc#22 =&gt; 1]
            |--[...]-----------------------&gt;_1.frq--|--[...]
</pre>
<p>[seg_name]<b>.tii</b> - TermInfos Index. This file, which is decompressed and loaded into RAM as soon as the IndexReader is initialized, contains a small subset of the .tis data, with pointers to locations in the .tis file. It is used to locate the right general vicinity in the .tis file as quickly as possible.</p>

<pre>    _1.tii--|
            |--[bodytext:a =&gt; 20]----------&gt;_1.tis--|--[bodytext:a] # byte 20
            |                                       |--[bodytext:about]
            |                                       |--[bodytext:absolute]
            |                                       |--[...]
            |--[bodytext:mule =&gt; 27065]----&gt;_1.tis--|--[bodytext:mule]
            |                                       |--[bodytext:multitude]
            |                                       |--[...]
            |--[title:amendment =&gt; 56992]--&gt;_1.tis--|--[title:amendment]
                                                    |--[...]
</pre>
<p>Here's a simplified version of how a search for &quot;freedom&quot; against a given segment plays out:</p>
<dl> 
<dt>1.</dt> 
<dd>The searcher asks the .tii file, &quot;Do you know anything about 'freedom'?&quot; The .tii file replies, &quot;Can't say for sure, but if the .tis file does, 'freedom' is probably somewhere around byte 21008&quot;.</dd> 
<dt>2.</dt> 
<dd>The .tis file tells the searcher &quot;Yes, we have 2 documents which contain 'freedom'. You'll find them in the .frq file starting at byte 66991.&quot;</dd> 
<dt>3.</dt> 
<dd>The .frq file says &quot;document number 40 has 1 'freedom', and document 44 has 8. If you need to know more, like if any 'freedom' is part of the phrase 'freedom of speech', take a look at the .prx file starting at...&quot;</dd> 
<dt>4.</dt> 
<dd>If the searcher is only looking for 'freedom' in isolation, that's where it stops. It already knows enough to assign the documents scores against &quot;freedom&quot;, with the 8-freedom document scoring higher than the single-freedom document.</dd>
</dl> <h3>Deletions</h3>
<p>When a document is &quot;deleted&quot; from a segment, it is not actually purged from the postings data and the stored fields data right away; it is merely marked as &quot;deleted&quot;, via the .del file. The .del file contains a bit vector with one bit for each document in the segment; if bit #254 is set then document 254 is deleted, and if it turns up in a search it will be masked out.</p>
<p>It is only when a segment's contents are rewritten to a new segment during the segment-merging process that deleted documents truly go away.</p> <h3>Field Normalization Files</h3>
<p>For the sake of simplicity, the example search scenario above omits the role played the field normalization files, or &quot;fieldnorms&quot; for short. These files have the (theoretical) suffix of .f followed by an integer -- .f0, .f1, etc. Each segment contains one such file for every indexed field.</p>
<p>By default, the fieldnorms' job is to make sure that a field which is 100 terms long and contains 10 mentions of the word 'freedom' scores higher than a field which also contains 10 mentions of the word 'freedom', but is 1000 terms in length. The idea is that the higher the density of the desired term, the more relevant the document.</p>
<p>The fieldnorms files contain one byte per document per indexed field, and all of them must be loaded into RAM before a search can be executed.</p> <h2>Document Numbers</h2>
<p>Document numbers are ephemeral. They change every time a document gets moved from one segment to a new one during optimization. If you need to assign a primary key to each document, you need to create a field and populate it with an externally generated unique identifier.</p> <h2>Not compatible with Java Lucene</h2>
<p>The file format used by KinoSearch1 is closely related to the Lucene compound index format. (The technical specification for Lucene's file format is distributed along with Lucene.) However, indexes generated by Lucene and KinoSearch1 are not compatible.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2005-2010 Marvin Humphrey</p> <h2>LICENSE, DISCLAIMER, BUGS, etc.</h2>
<p>See KinoSearch1 version 1.01.</p>
