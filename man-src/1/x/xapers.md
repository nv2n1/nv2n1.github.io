---
title: "xapers(1)"
name: "xapers"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xapers/"
description: "xapers – personal journal article indexing system"
---

<p>xapers – personal journal article indexing system</p> <h2>SYNOPSIS</h2>
<pre><code>xapers command [args ...]</code></pre><h2>DESCRIPTION</h2>
<p>Xapers is a personal document indexing system, geared towards academic journal articles. It provides fast search of document text and bibliographic data (synced from online libraries) and simple document and bibtex retrieval.</p>
<p>Xapers takes as input document files (as PDF) and source identifiers. Documents are copied into a local document store (~/.xapers/docs by default) and text is extracted from the PDF and fully indexed into a Xapian database. Source identifiers are used to download document bibliographic data from online digital libraries (see <b>SOURCES</b> below), which are then parsed and indexed to prefixed terms in the database. The bibliographic data is also stored as bibtex in the document store for easy retrieval. Documents can be arbitrarily tagged.</p>
<p>A curses UI is provided for simple access to documents (see the <b>view</b> command below). Xapers is ultimately a document indexing library, though, so development of alternate user interfaces is encouraged.</p>
<p>Underlying Xapers is the wonderful Xapian database/search engine. See http://xapian.org/ for more information.</p> <h2>MAIN COMMANDS</h2>
<p>The following are the main xapers commands. See <b>SEARCH TERMS</b> below for details of the supported syntax for &lt;search-terms&gt;.</p> <h3>add [options] [&lt;search-terms&gt;]</h3>
<p>Add a document, or update an existing document. Must specify at least one of --file or --source. If search terms are provided they must match exactly one document and the matching document is updated with the newly provided information. Available options:</p> <dl> 
<dt><b>--source=[&lt;sid&gt;|&lt;file&gt;]</b></dt> 
<dd>Source identifier for document. See <b>SOURCES</b> below. This may also be a path to a file that contains a single bibtex entry.</dd>
</dl> <dl> 
<dt><b>--file[=&lt;file&gt;]</b></dt> 
<dd>Document file (as PDF) to add. Text of document will be extracted and indexed. A copy of the file will be placed in the Xapers document store. If provided without path, xapers will attempt to download file from source, assuming source supports file downloads.</dd>
</dl> <dl> 
<dt><b>--tags=&lt;tag&gt;[,...]</b></dt> 
<dd>Initial tags to apply to document. Multiple tags can be specified, comma separated.</dd>
</dl> <dl> 
<dt><b>--prompt</b></dt> 
<dd>Prompt user for source/file/tags, if not specified. When prompting for source information input files are automatically scanned for source IDs and found ids are displayed.</dd>
</dl> <dl> 
<dt><b>--view</b></dt> 
<dd>View resulting entry in curses UI when done. See the <b>viewP</b> command below for more info.</dd>
</dl> <h3>import [options] &lt;bibtex&gt;</h3>
<p>Import an existing bibtex database. Each bibtex entry will be added as a new document. If bibtex key, or any sources found in bibtex, match an existing document, that document is instead updated (this makes the command effectively idempotent). Any &quot;file&quot; fields will be parsed for document files to add. Files can be specified as a single path, or in Mendeley/Jabref format. Available options:</p> <dl> 
<dt><b>--tags=&lt;tag&gt;[,...]</b></dt> 
<dd>Tags to apply to all imported documents. Multiple tags can be specified, comma separated.</dd>
</dl> <h3>tag +&lt;tag&gt;|-&lt;tag&gt; [...] [--] &lt;search-terms&gt;</h3>
<p>Add/remove tags from documents. '--' can be used to separate tagging operations from search terms.</p> <h3>search [options] &lt;search-terms&gt;</h3>
<p>Search for documents in the database. Document information is printed to stdout.</p> <dl> 
<dt><b>--output=[summary|bibtex|tags|sources|keys|files]</b></dt> 
<dd> <p>Specify document information to be output:</p> <p><b>summary</b> outputs a single-line summary of the documents (default).</p> <p><b>bibtex</b> outputs bibtex for all documents (if available).</p> <p><b>tags</b> outputs all tags associated with documents.</p> <p><b>sources</b> outputs all sources associated with documents.</p> <p><b>keys</b> outputs all bibtex citation keys associated with documents.</p> <p><b>files</b> outputs the full paths to all files associated with documents.</p> <p>Default is <b>summary.</b></p> </dd>
</dl> <dl> 
<dt><b>--limit=N</b></dt> 
<dd> <p>Limit number of results returned to N.</p> </dd>
</dl> <h3>bibtex &lt;search-terms&gt;</h3>
<p>Short for &quot;search --output=bibtex &lt;search-terms&gt;&quot;.</p> <h3>count &lt;search-terms&gt;</h3>
<p>Return a simple count of search results.</p> <h3>view [&lt;search-terms&gt;]</h3> <h3>show [&lt;search-terms&gt;]</h3>
<p>View search results in curses search UI. Documents matching search are displayed with their bibliographic information and a short text summary. It allows for manipulating document tags and for retrieved for document files and source URLs for viewing (see <b><a href="/docs/linux/man/1-xdg-open/">xdg-open</a>(1)</b> for more info). Initial search terms can be provided, but further searches can be performed from within the UI. While in the UI type &quot;?&quot; for available commands.</p>
<p>NOTE: At the moment only the top 20 search results are displayed, due to synchronous loading restrictions. This obviously needs to be fixed.</p> <h3>export &lt;directory&gt; &lt;search-terms&gt;</h3>
<p>Copy PDF files of resulting documents into &lt;directory&gt;, named with document titles when available.</p> <h3>delete &lt;search-terms&gt;</h3>
<p>Delete documents from the database. All document files will purged from the document store.</p> <dl> 
<dt><b>--noprompt</b></dt> 
<dd>Do not prompt to confirm deletion of documents.</dd>
</dl> <h3>restore</h3>
<p>Restore a database from existing xapers root.</p> <h2>SOURCE COMMANDS</h2>
<p>These commands provide access to some of the source module methods. See <b>SOURCES</b> below.</p> <h3>sources</h3>
<p>List available sources.</p> <h3>source2url &lt;sid&gt; [&lt;sid&gt;...]</h3>
<p>Parse a source identifier string and print the corresponding source URL.</p> <h3>source2bib &lt;sid&gt; [&lt;sid&gt;...]</h3>
<p>Retrieve bibtex from source for a specified URL or source id, and write to stdout.</p> <h3>source2file &lt;sid&gt;</h3>
<p>Retrieve file from source for a specified URL or source id, and write to stdout.</p> <h3>scandoc &lt;file&gt;</h3>
<p>Scan a document file (PDF) for source IDs, and print and recognized source ids to stdout.</p> <h2>SOURCES</h2>
<p>Sources are online databases from which document bibliographic data can be retrieved. In Xapers, online libraries are assigned unique prefixes. The online libraries associate unique document identifiers to individual documents. See 'xapers sources' for a list of available online sources.</p>
<p>Xapers recognizes document a source identifier, or <b>sid</b>, in two forms:</p>
<p> <br/> full URL http://dx.doi.org/10.1364/JOSAA.29.002092 <br/> sid of form &lt;source&gt;:&lt;id&gt; doi:10.1364/JOSAA.29.002092</p>
<p>URLs are parsed into sources and source ids when recognized, and this information is used to retrieve bibtex from the online library databases. The sources and sids for a given document are stored as prefixed terms in the Xapers database (see below).</p> <h2>SEARCH TERMS</h2>
<p>Xapers supports a common syntax for search terms.</p>
<p>Search can consist of free-form text and quoted phrases. Terms can be combined with standard Boolean operators. All terms are combined with a logical OR by default. Parentheses can be used to group operators, but must be protect from shell interpretation. The string '*' will match all documents in the database.</p>
<p>Additionally, the following prefixed terms are understood (where &lt;brackets&gt; indicate user-supplied values):</p>
<p> <br/> id:&lt;docid&gt; Xapers document ID <br/> author:&lt;string&gt; string in authors (also a:) <br/> title:&lt;string&gt; string in title (also t:) <br/> tag:&lt;tag&gt; specific user tag <br/> &lt;source&gt;:&lt;id&gt; specific source id (sid) <br/> source:&lt;source&gt; specific source <br/> key:&lt;key&gt; specific bibtex citation key <br/> year:&lt;year&gt; specific publication year (also y:) <br/> year:&lt;since&gt;..&lt;until&gt; publication year range (also y:) <br/> year:..&lt;until&gt; <br/> year:&lt;since&gt;..</p>
<p>Publication years must be four-digit integers.</p>
<p>See the following for more information on search terms:</p>
<p> <br/> http://xapian.org/docs/queryparser.html</p> <h2>ENVIRONMENT</h2>
<p>The following environment variables can be used to control the behavior of xapers:</p> <h3>XAPERS_ROOT</h3>
<p>Location of the Xapers document store. Defaults to &quot;~/.xapers/docs&quot; if not specified.</p> <h3>XAPERS_SOURCE_PATH</h3>
<p>Path specification for location of additional custom Xapers source modules. Defaults to &quot;~/.xapers/sources&quot; if not specified.</p> <h2>CONTACT</h2>
<p>Feel free to email the author:</p>
<p> <br/> Jameson Rollins &lt;jrollins@finestructure.net&gt;</p>
