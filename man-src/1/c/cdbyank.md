---
title: "cdbyank(1)"
name: "cdbyank"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cdbyank/"
description: "cdbyank – Query an index file created with cdbfasta."
---

<p>cdbyank – Query an index file created with cdbfasta.</p> <h2>DESCRIPTION</h2> <h3>Usage:</h3>
<dl> 
 
<dd>cdbyank &lt;index_file&gt; [-d &lt;fasta_file&gt;] [-a &lt;key&gt;|-n|-l|-s]</dd> 
 
<dd>[-o &lt;outfile&gt;] [-q &lt;char&gt;|-Q][-F] [-R] [-P] [-x] [-w] [-z &lt;dbfasta.cdbz&gt;</dd> 
 
<dd>&lt;index_file&gt; is the index file created previously with cdbfasta</dd> 
 
<dd>(usually having a &quot;.cidx&quot; suffix)</dd>
</dl>
<p><b>-a</b> &lt;key&gt; the sequence name (accession) for a fasta record to be</p>
<dl> 
 
<dd>retrieved; if not given, a list of accessions is expected at stdin</dd>
</dl>
<p><b>-d</b> &lt;fasta_file&gt; is the fasta file to pull records from;</p>
<dl> 
 
<dd>if not specified, cdbyank will look in the same directory where &lt;index_file&gt; resides, for a file with the same name but without the &quot;.cidx&quot; suffix</dd>
</dl>
<p><b>-o</b> the records found are written to file &lt;outfile&gt; instead of stdout</p>
<p><b>-x</b> allows retrieval of multiple records per key, if the indexed</p>
<dl> 
 
<dd>database had records with the same key (non-unique keys); (without <b>-x</b> only one record for a given key is retrieved)</dd>
</dl>
<p><b>-i</b> case insensitive query (expects the &lt;index_file&gt; to have been</p>
<dl> 
 
<dd>created with cdbfasta <b>-i</b> option)</dd>
</dl>
<p><b>-Q</b> output the query key surrounded by character '%' before the</p>
<dl> 
 
<dd>corresponding record</dd>
</dl>
<p><b>-q</b> same as <b>-Q</b> but use character &lt;char&gt; instead of '%'</p>
<p><b>-w</b> enable warnings (sent to stderr) when a key is not found</p>
<p><b>-F</b> pulls only the defline for each record (discard the sequence)</p>
<p><b>-P</b> only displays the position(s) (file offset) within the</p>
<dl> 
 
<dd>database file, for the requested record(s)</dd>
</dl>
<p><b>-R</b> sequence range extraction: expects the input &lt;key(s)&gt; to have</p>
<dl> 
 
<dd>the format: '&lt;seq_name&gt; &lt;start&gt; &lt;end&gt;' and pulls only the specified sequence range</dd>
</dl>
<p><b>-z</b> decompress the entire file &lt;dbfasta.cdbz&gt;</p>
<dl> 
 
<dd>(assumes it was built using cdbfasta with '-z' option)</dd>
</dl>
<p><b>-v</b> show version number and exit</p>
<dl> 
 
<dd>Index file statistics (no database file needed): <b>-n</b> display the number of records indexed <b>-l</b> list all keys stored in &lt;index_file&gt; <b>-s</b> display indexing summary info</dd> 
 

</dl>
