---
title: "bp_genbank_ref_extractor(1)"
name: "bp_genbank_ref_extractor"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bp_genbank_ref_extractor/"
description: "bp_genbank_ref_extractor – Retrieves all related sequences for a list of searches on Entrez gene"
---

<p>bp_genbank_ref_extractor – Retrieves all related sequences for a list of searches on Entrez gene</p> <h2>VERSION</h2>
<p>version 1.77</p> <h2>SYNOPSIS</h2>
<pre><code>bp_genbank_ref_extractor [options] [Entrez Gene Queries]</code></pre><h2>DESCRIPTION</h2>
<p>This script searches on <i>Entrez Gene</i> database and retrieves not only the gene sequence but also the related transcript and protein sequences.</p>
<p>The gene UIDs of multiple searches are collected before attempting to retrieve them so each gene will only be analyzed once even if appearing as result on more than one search.</p>
<p>Note that <i>by default no sequences are saved</i> (see options and examples).</p> <h2>OPTIONS</h2>
<p>Several options can be used to fine tune the script behaviour. It is possible to obtain extra base pairs upstream and downstream of the gene, control the naming of files and genome assembly to use.</p>
<p>See the section bugs for problems when using default values of options.</p>
<dl> 
<dt><b>--assembly</b></dt> 
<dd>When retrieving the sequence, a specific assemly can be defined. The value expected is a regex that will be case-insensitive. If it matches more than one assembly, it will use the first match. It defaults to &quot;(primary|reference) assembly&quot;.</dd> 
<dt><b>--debug</b></dt> 
<dd>If set, even more output will be printed that may help on debugging. Unlike the messages from <b>--verbose</b> and <b>--very-verbose</b>, these will not appear on the log file unless this option is selected. This option also sets <b>--very-verbose</b>.</dd> 
<dt><b>--downstream</b>, <b>--down</b></dt> 
<dd>Specifies the number of extra base pairs to be retrieved downstream of the gene. This extra base pairs will only affect the gene sequence, not the transcript or proteins.</dd> 
<dt><b>--email</b></dt> 
<dd>A valid email used to connect to the NCBI servers. This may be used by NCBI to contact users in case of problems and before blocking access in case of heavy usage.</dd> 
<dt>B &lt;--api-key&gt;</dt> 
<dd>NCBI requires an API key for requests over 10/sec as of December 2018. You may generate one in the &quot;My NCBI&quot; area.</dd> 
<dt><b>--format</b></dt> 
<dd>Specifies the format that the sequences will be saved. Defaults to <i>genbank</i> format. Valid formats are 'genbank' or 'fasta'.</dd> 
<dt><b>--genes</b></dt> 
<dd>Specifies the name for gene file. By default, they are not saved. If no value is given defaults to its UID. Possible values are 'uid', 'name', 'symbol' (the official symbol or nomenclature).</dd> 
<dt><b>--help</b></dt> 
<dd>Display the documentation (this text).</dd> 
<dt><b>--limit</b></dt> 
<dd>When making a query, limit the result to these first specific results. This is to prevent the use of specially unspecific queries and a warning will be given if a query returns more results than the limit. The default value is 200. Note that this limit is for <i>each</i> search.</dd> 
<dt><b>--non-coding</b>, <b>--nonon-coding</b></dt> 
<dd>Some protein coding genes have transcripts that are non-coding. By default, these sequences are saved as well. <b>--nonon-coding</b> can be used to ignore those transcripts.</dd> 
<dt><b>--proteins</b></dt> 
<dd>Specifies the name for proteins file. By default, they are not saved. If no value is given defaults to its accession. Possible values are 'accession', 'description', 'gene' (the corresponding gene ID) and 'transcript' (the corresponding transcript accesion). <p>Note that if not using 'accession' is possible for files to be overwritten. It is possible for the same gene to encode more than one protein or different proteins to have the same description.</p> </dd> 
<dt><b>--pseudo</b>, <b>--nopseudo</b></dt> 
<dd>By default, sequences of pseudo genes will be saved. <b>--nopseudo</b> can be used to ignore those genes.</dd> 
<dt><b>--save</b></dt> 
<dd>Specifies the path for the directory where the sequence and log files will be saved. If the directory does not exist it will be created although the path to it must exist. Files on the directory may be rewritten if necessary. If unspecified, a directory named <i>extracted sequences</i> on the current directory will be used.</dd> 
<dt><b>--save-data</b></dt> 
<dd>This options saves the data (gene UIDs, description, product accessions, etc) to a file. As an optional value, the file format can be specified. Defaults to CSV. <p>Currently only CSV is supported.</p> <p>Saving the data structure as a CSV file, requires the installation of the Text::CSV module.</p> </dd> 
<dt><b>--transcripts</b>, <b>--mrna</b></dt> 
<dd>Specifies the name for transcripts file. By default, they are not saved. If no value is given defaults to its accession. Possible values are 'accession', 'description', 'gene' (the corresponding gene ID) and 'protein' (the protein the transcript encodes). <p>Note that if not using 'accession' is possible for files to be overwritten. It is possible for the same gene to have more than one transcript or different transcripts to have the same description. Also, non-coding transcripts will create problems if using 'protein'.</p> </dd> 
<dt><b>--upstream</b>, <b>--up</b></dt> 
<dd>Specifies the number of extra base pairs to be extracted upstream of the gene. This extra base pairs will only affect the gene sequence, not the transcript or proteins.</dd> 
<dt><b>--verbose</b>, <b>--v</b></dt> 
<dd>If set, program becomes verbose. For an extremely verbose program, use <b>--very-verbose</b> instead.</dd> 
<dt><b>--very-verbose</b>, <b>--vv</b></dt> 
<dd>If set, program becomes extremely verbose. Setting this option, automatically sets <b>--verbose</b> as well. For help in debugging, consider using <b>--debug</b></dd>
</dl> <h2>EXAMPLES</h2>
<pre> bp_genbank_ref_extractor \
   --transcripts=accession \
   '&quot;homo sapiens&quot;[organism] AND H2B'
</pre>
<p>Search Entrez Gene with the query '&quot;homo sapiens&quot;[organism] AND H2B' and save their transcripts sequences only. Note that default value of <b>--limit</b> may only extract some of the hits.</p>

<pre> bp_genbank_ref_extractor \
   --transcripts=accession --proteins=accession \
    --format=fasta \
    '&quot;homo sapiens&quot;[organism] AND H2B' \
    '&quot;homo sapiens&quot;[organism] AND MCPH1'
</pre>
<p>Save both transcript and protein sequences in the fasta format, for two queries, '&quot;homo sapiens&quot;[organism] AND H2B' and '&quot;homo sapiens&quot;[organism] AND MCPH1'.</p>

<pre> bp_genbank_ref_extractor \
   --genes --down=500 --up=100 \
   '&quot;homo sapiens&quot;[organism] AND H2B'
</pre>
<p>Download genomic sequences, including 500 bp downstream and 100 bp upstream of each gene.</p>

<pre> bp_genbank_ref_extractor \
   --genes --asembly='Alternate HuRef' \
   '&quot;homo sapiens&quot;[organism] AND H2B'
</pre>
<p>Download genomic sequences from the Alternate HuRef genome assembly.</p>

<pre> bp_genbank_ref_extractor --save-data=CSV \
   '&quot;homo sapiens&quot;[organism] AND H2B'
</pre>
<p>Do not save any sequence, only save the results in a CSV file.</p>

<pre> bp_genbank_ref_extractor --save='search-results' \
   --genes=name  downstream=500 --upstream=200 \
   --nopseudo --nonnon-coding --transcripts --proteins \
   --format=fasta --save-data=CSV \
   '&quot;homo sapiens&quot;[organism] AND H2B' \
   '&quot;homo sapiens&quot;[organism] AND MCPH1'
</pre>
<p>Ignoring non-coding and pseudo genes, downloads: genomic sequences with 500 and 200 bp downstream and upstream respectively, using the gene name as filename; transcript and proteins sequences using their accession number as filename; everything in fasta format plus a CSV file with search results; saved in a directory named <i>search-results</i></p> <h2>NON-BUGS</h2>
<dl> 
<dt>•</dt> 
<dd>When supplying options, it's possible to not supply a value and use their default. However, when the expected value is a string, the next argument may be confused as value for the option. For example, when using the following command:  <pre> bp_genbank_ref_extractor --transcripts \
   'H2A AND homo sapiens'
    </pre> <p>we mean to search for 'H2A AND homo sapiens' saving only the transcripts and using the default as base for the filename. However, the search terms will be interpreted as the base for the filenames (but since it's not a valid identifier, it will return an error). To prevent this, you can either specify the values:</p>  <pre> bp_genbank_ref_extractor --transcripts='accession' \
   'H2A AND homo sapiens'
    </pre> <p>or you can use the double hash to stop processing options. Note that this should only be used after the last option. All arguments supplied after the double dash will be interpreted as search terms</p>  <pre> bp_genbank_ref_extractor --transcripts \
   -- 'H2A AND homo sapiens'
    </pre> </dd>
</dl> <h2>NOTES ON USAGE</h2>
<ul> <li>Genes that are marked as 'live' and 'protein-coding' should have at least one transcript. However, This is not always true due to mistakes on annotation. Such cases will throw a warning. When faced with this, be nice and write to the entrez RefSeq maintainers &lt;http://www.ncbi.nlm.nih.gov/RefSeq/update.cgi&gt;.</li> <li>When creating the directories to save the files, if the directory already exists it will be used and no error or warning will be issued unless <b>--debug</b> as been set. If a non-directory file already exists with that name bp_genbank_ref_extractor exits with an error.</li> <li>On the subject of verbosity, all messages are saved on the log file. The options <b>--verbose</b> and <b>--very-verbose</b> only affect their printing to standard output. Debug messages are different as they will only show up (and be logged) if requested with <b>--debug</b>.</li> <li>When saving a file, to avoid problems with limited filesystems such as NTFS or FAT, only some characters are allowed. All other characters will be replaced by an underscore. Allowed characters are: <p><b>a-z 0-9 - + . , () {} []'</b></p> </li> <li><b>bp_genbank_ref_extractor</b> tries to use the same file extensions that bioperl would expect when saving the file. If unable it will use the '.seq' extension.</li>
</ul> <h2>FEEDBACK</h2> <h3>Mailing lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org               - General discussion
  https://bioperl.org/Support.html    - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list: <i>bioperl-l@bioperl.org</i> rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bio-eutilities/issues
</pre> <h2>AUTHOR</h2>
<p>Carnë Draug &lt;carandraug+dev@gmail.com&gt;</p> <h2>COPYRIGHT</h2>
<p>This software is copyright (c) 2011-2015 by Carnë Draug.</p>
<p>This software is available under the GNU General Public License, Version 3, June 2007.</p>
