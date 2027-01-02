---
title: "cdbfasta(1)"
name: "cdbfasta"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cdbfasta/"
description: "cdbfasta – Creates an index file for records from a multi-fasta file."
---

<p>cdbfasta – Creates an index file for records from a multi-fasta file.</p> <h2>DESCRIPTION</h2> <h3>Usage:</h3>
<dl> 
 
<dd>cdbfasta &lt;fastafile&gt; [-o &lt;index_file&gt;] [-r &lt;record_delimiter&gt;]</dd> 
 
<dd>[-z &lt;compressed_db&gt;] [-i] [-m|-n &lt;numkeys&gt;|-f&lt;LIST&gt;]|-c|-C]</dd>
</dl>
<dl> 
<dt>[-w &lt;stopwords_list&gt;] [-s &lt;stripendchars&gt;] [{-Q|-G}]</dt> 
<dd>[-v]</dd>
<dd>Creates an index file for records from a multi-fasta file. By default (without <b>-m</b>/-n/-c/-C option), only the first space-delimited token from the defline is used as a key.</dd> 
 
<dd>&lt;fastafile&gt; is the multi-fasta file to index; <b>-o</b> the index file will be named &lt;index_file&gt;; if not given,</dd> 
 
<dd>the index filename is database name plus the suffix '.cidx'</dd></dl>
<p><b>-r</b> &lt;record_delimiter&gt; a string of characters at the beginning of line</p>
<dl> 
 
<dd>marking the start of a record (default: '&gt;')</dd>
</dl>
<p><b>-Q</b> treat input as fastq format, i.e. with '@' as record delimiter</p>
<dl> 
 
<dd>and with records expected to have at least 4 lines</dd>
</dl>
<p><b>-z</b> database is compressed into the file &lt;compressed_db&gt;</p>
<dl> 
 
<dd>before indexing (&lt;fastafile&gt; can be &quot;-&quot; or &quot;stdin&quot; in order to get the input records from stdin)</dd>
</dl>
<p><b>-s</b> strip extraneous characters from *around* the space delimited</p>
<dl> 
 
<dd>tokens, for the multikey options below (<b>-m</b>,-n,-f); Default &lt;stripendchars&gt; set is: '&quot;,`.(){}/[]!:;~|&gt;&lt;+-</dd>
</dl>
<p><b>-m</b> (&quot;multi-key&quot; option) create hash entries pointing to</p>
<dl> 
 
<dd>the same record for all tokens found in the defline</dd>
</dl>
<p><b>-n</b> &lt;numkeys&gt; same as <b>-m</b>, but only takes the first &lt;numkeys&gt;</p>
<dl> 
 
<dd>tokens from the defline; when used with <b>-a</b> option (see below), only collects the first &lt;numkeys&gt; accessions from each defline</dd>
</dl>
<p><b>-f</b> indexes *space* delimited tokens (fields) in the defline as given</p>
<dl> 
 
<dd>by LIST of fields or fields ranges (the same syntax as UNIX 'cut')</dd>
</dl>
<p><b>-w</b> &lt;stopwordslist&gt; exclude from indexing all the words found</p>
<dl> 
 
<dd>in the file &lt;stopwordslist&gt; (for options <b>-m</b>, <b>-n</b> and <b>-k</b>)</dd>
</dl>
<p><b>-i</b> do case insensitive indexing (i.e. create additional keys for</p>
<dl> 
 
<dd>all-lowercase tokens used for indexing from the defline</dd>
</dl>
<p><b>-c</b> for deflines in the format: db1|accession1|db2|accession2|...,</p>
<dl> 
 
<dd>only the first db-accession pair ('db1|accession1') is taken as key</dd>
</dl>
<p><b>-C</b> like <b>-c</b>, but also subsequent db|accession constructs are indexed,</p>
<dl> 
 
<dd>along with the full (default) token; additionally, all nrdb concatenated accessions found in the defline are parsed and stored (assuming 0x01 or '^|^' as separators)</dd>
</dl>
<p><b>-a</b> accession mode: like <b>-C</b> but indexes only the 'accession' part for all</p>
<dl> 
 
<dd>'db|accession' constructs found, plus the default first tokens</dd>
</dl>
<p><b>-A</b> like <b>-a</b> and <b>-C</b> together (both accessions and 'db|accession'</p>
<dl> 
 
<dd>constructs are used as keys</dd>
</dl>
<p><b>-D</b> index each pipe ('|') delimited token found in the record identifier</p>
<dl> 
 
<dd>(e.g. &gt;key1|key2|key3|.. )</dd>
</dl>
<p><b>-d</b> same as <b>-D</b> but using a custom key delimiter &lt;kdelim&gt; instead of the pipe</p>
<dl> 
 
<dd>character '|'</dd>
</dl>
<p><b>-G</b> FASTA records are treated as large genomic sequences (e.g. full</p>
<dl> 
 
<dd>chromosomes/contigs) and their formatting is checked for suitability for fast range queries (i.e. uniform line length within each record)</dd>
</dl>
<p><b>-v</b> show program version and exit</p>
<dl> 
 

</dl>
