---
title: "SWISH-FAQ(1)"
name: "swish-faq"
section: "1"
letter: "s"
url: "/docs/linux/man/1-swish-faq/"
description: "SWISH-FAQ – The Swish-e FAQ. Answers to Common Questions"
---

<p>SWISH-FAQ – The Swish-e FAQ. Answers to Common Questions</p> <h2>OVERVIEW</h2>
<p>List of commonly asked and answered questions. Please review this document before asking questions on the Swish-e discussion list. <br/>
</p>
<p><b>General Questions</b></p>
<p><i>What is Swish-e?</i></p>
<p>Swish-e is <b>S</b>imple <b>W</b>eb <b>I</b>ndexing <b>S</b>ystem for <b>H</b>umans - <b>E</b>nhanced. With it, you can quickly and easily index directories of files or remote web sites and search the generated indexes for words and phrases.</p>
<p><i>So, is Swish-e a search engine?</i></p>
<p>Well, yes. Probably the most common use of Swish-e is to provide a search engine for web sites. The Swish-e distribution includes CGI scripts that can be used with it to add a <i>search engine</i> for your web site. The CGI scripts can be found in the <i>example</i> directory of the distribution package. See the <i>README</i> file for information about the scripts.</p>
<p>But Swish-e can also be used to index all sorts of data, such as email messages, data stored in a relational database management system, XML documents, or documents such as Word and PDF documents -- or any combination of those sources at the same time. Searches can be limited to fields or <i>MetaNames</i> within a document, or limited to areas within an HTML document (e.g. body, title). Programs other than CGI applications can use Swish-e, as well.</p>
<p><i>Should I upgrade if I'm already running a previous version of Swish-e?</i></p>
<p>A large number of bug fixes, feature additions, and logic corrections were made in version 2.2. In addition, indexing speed has been drastically improved (reports of indexing times changing from four hours to 5 minutes), and major parts of the indexing and search parsers have been rewritten. There's better debugging options, enhanced output formats, more document meta data (e.g. last modified date, document summary), options for indexing from external data sources, and faster spidering just to name a few changes. (See the CHANGES file for more information.</p>
<p>Since so much effort has gone into version 2.2, support for previous versions will probably be limited.</p>
<p><i>Are there binary distributions available for Swish-e on platform foo?</i></p>
<p>Foo? Well, yes there are some binary distributions available. Please see the Swish-e web site for a list at http://swish-e.org/.</p>
<p>In general, it is recommended that you build Swish-e from source, if possible.</p>
<p><i>Do I need to reindex my site each time I upgrade to a new Swish-e version?</i></p>
<p>At times it might not strictly be necessary, but since you don't really know if anything in the index has changed, it is a good rule to reindex.</p>
<p><i>What's the advantage of using the libxml2 library for parsing HTML?</i></p>
<p>Swish-e may be linked with libxml2, a library for working with HTML and XML documents. Swish-e can use libxml2 for parsing HTML and XML documents.</p>
<p>The libxml2 parser is a better parser than Swish-e's built-in HTML parser. It offers more features, and it does a much better job at extracting out the text from a web page. In addition, you can use the &quot;ParserWarningLevel&quot; configuration setting to find structural errors in your documents that could (and would with Swish-e's HTML parser) cause documents to be indexed incorrectly.</p>
<p>Libxml2 is not required, but is strongly recommended for parsing HTML documents. It's also recommended for parsing XML, as it offers many more features than the internal Expat xml.c parser.</p>
<p>The internal HTML parser will have limited support, and does have a number of bugs. For example, HTML entities may not always be correctly converted and properties do not have entities converted. The internal parser tends to get confused when invalid HTML is parsed where the libxml2 parser doesn't get confused as often. The structure is better detected with the libxml2 parser.</p>
<p>If you are using the Perl module (the C interface to the Swish-e library) you may wish to build two versions of Swish-e, one with the libxml2 library linked in the binary, and one without, and build the Perl module against the library without the libxml2 code. This is to save space in the library. Hopefully, the library will someday soon be split into indexing and searching code (volunteers welcome).</p>
<p><i>Does Swish-e include a CGI interface?</i></p>
<p>Yes. Kind of.</p>
<p>There's two example CGI scripts included, swish.cgi and search.cgi. Both are installed at <i>$prefix/lib/swish-e</i>.</p>
<p>Both require a bit of work to setup and use. Swish.cgi is probably what most people will want to use as it contains more features. Search.cgi is for those that want to start with a small script and customize it to fit their needs.</p>
<p>An example of using swish.cgi is given in the INSTALL man page, and it the swish.cgi documentation. Like often is the case, it will be easier to use if you first read the documentation.</p>
<p>Please use caution about CGI scripts found on the Internet for use with Swish-e. Some are not secure.</p>
<p>The included example CGI scripts were designed with security in mind. Regardless, you are encouraged to have your local Perl expert review it (and all other CGI scripts you use) before placing it into production. This is just a good policy to follow.</p>
<p><i>How secure is Swish-e?</i></p>
<p>We know of no security issues with using Swish-e. Careful attention has been made with regard to common security problems such as buffer overruns when programming Swish-e.</p>
<p>The most likely security issue with Swish-e is when it is run via a poorly written CGI interface. This is not limited to CGI scripts written in Perl, as it's just as easy to write an insecure CGI script in C, Java, PHP, or Python. A good source of information is included with the Perl distribution. Type &quot;perldoc perlsec&quot; at your local prompt for more information. Another must-read document is located at &quot;http://www.w3.org/Security/faq/wwwsf4.html&quot;.</p>
<p>Note that there are many <i>free</i> yet insecure and poorly written CGI scripts available -- even some designed for use with Swish-e. Please carefully review any CGI script you use. Free is not such a good price when you get your server hacked...</p>
<p><i>Should I run Swish-e as the superuser (root)?</i></p>
<p>No. Never.</p>
<p><i>What files does Swish-e write?</i></p>
<p>Swish writes the index file, of course. This is specified with the &quot;IndexFile&quot; configuration directive or by the &quot;-f&quot; command line switch.</p>
<p>The index file is actually a collection of files, but all start with the file name specified with the &quot;IndexFile&quot; directive or the &quot;-f&quot; command line switch.</p>
<p>For example, the file ending in <i>.prop</i> contains the document properties.</p>
<p>When creating the index files Swish-e appends the extension <i>.temp</i> to the index file names. When indexing is complete Swish-e renames the <i>.temp</i> files to the index files specified by &quot;IndexFile&quot; or &quot;-f&quot;. This is done so that existing indexes remain untouched until it completes indexing.</p>
<p>Swish-e also writes temporary files in some cases during indexing (e.g. &quot;-s http&quot;, &quot;-s prog&quot; with filters), when merging, and when using &quot;-e&quot;). Temporary files are created with the <i><a href="/docs/linux/man/3-mkstemp/">mkstemp</a></i>(3) function (with 0600 permission on unix-like operating systems).</p>
<p>The temporary files are created in the directory specified by the environment variables &quot;TMPDIR&quot; and &quot;TMP&quot; in that order. If those are not set then swish uses the setting the configuration setting TmpDir. Otherwise, the temporary file will be located in the current directory.</p>
<p><i>Can I index PDF and MS-Word documents?</i></p>
<p>Yes, you can use a <i>Filter</i> to convert documents while indexing, or you can use a program that &quot;feeds&quot; documents to Swish-e that have already been converted. See &quot;Indexing&quot; below.</p>
<p><i>Can I index documents on a web server?</i></p>
<p>Yes, Swish-e provides two ways to index (spider) documents on a web server. See &quot;Spidering&quot; below.</p>
<p>Swish-e can retrieve documents from a file system or from a remote web server. It can also execute a program that returns documents back to it. This program can retrieve documents from a database, filter compressed documents files, convert PDF files, extract data from mail archives, or spider remote web sites.</p>
<p><i>Can I implement keywords in my documents?</i></p>
<p>Yes, Swish-e can associate words with <i>MetaNames</i> while indexing, and you can limit your searches to these MetaNames while searching.</p>
<p>In your HTML files you can put keywords in HTML META tags or in XML blocks.</p>
<p>META tags can have two formats in your source documents:</p>

<pre>    &lt;META NAME=&quot;DC.subject&quot; CONTENT=&quot;digital libraries&quot;&gt;
</pre>
<p>And in XML format (can also be used in HTML documents when using libxml2):</p>

<pre>    &lt;meta2&gt;
        Some Content
    &lt;/meta2&gt;
</pre>
<p>Then, to inform Swish-e about the existence of the meta name in your documents, edit the line in your configuration file:</p>

<pre>    MetaNames DC.subject meta1 meta2
</pre>
<p>When searching you can now limit some or all search terms to that MetaName. For example, to look for documents that contain the word apple and also have either fruit or cooking in the DC.subject meta tag.</p>
<p><i>What are document properties?</i></p>
<p>A document property is typically data that describes the document. For example, properties might include a document's path name, its last modified date, its title, or its size. Swish-e stores a document's properties in the index file, and they can be reported back in search results.</p>
<p>Swish-e also uses properties for sorting. You may sort your results by one or more properties, in ascending or descending order.</p>
<p>Properties can also be defined within your documents. HTML and XML files can specify tags (see previous question) as properties. The <i>contents</i> of these tags can then be returned with search results. These user-defined properties can also be used for sorting search results.</p>
<p>For example, if you had the following in your documents</p>

<pre>   &lt;meta name=&quot;creator&quot; content=&quot;accounting department&quot;&gt;
</pre>
<p>and &quot;creator&quot; is defined as a property (see &quot;PropertyNames&quot; in SWISH-CONFIG) Swish-e can return &quot;accounting department&quot; with the result for that document.</p>

<pre>    swish-e -w foo -p creator
</pre>
<p>Or for sorting:</p>

<pre>    swish-e -w foo -s creator
</pre>
<p><i>What's the difference between MetaNames and PropertyNames?</i></p>
<p>MetaNames allows keywords searches in your documents. That is, you can use MetaNames to restrict searches to just parts of your documents.</p>
<p>PropertyNames, on the other hand, define text that can be returned with results, and can be used for sorting.</p>
<p>Both use <i>meta tags</i> found in your documents (as shown in the above two questions) to define the text you wish to use as a property or meta name.</p>
<p>You may define a tag as <b>both</b> a property and a meta name. For example:</p>

<pre>   &lt;meta name=&quot;creator&quot; content=&quot;accounting department&quot;&gt;
</pre>
<p>placed in your documents and then using configuration settings of:</p>

<pre>    PropertyNames creator
    MetaNames creator
</pre>
<p>will allow you to limit your searches to documents created by accounting:</p>

<pre>    swish-e -w 'foo and creator=(accounting)'
</pre>
<p>That will find all documents with the word &quot;foo&quot; that also have a creator meta tag that contains the word &quot;accounting&quot;. This is using MetaNames.</p>
<p>And you can also say:</p>

<pre>    swish-e -w foo -p creator
</pre>
<p>which will return all documents with the word &quot;foo&quot;, but the results will also include the contents of the &quot;creator&quot; meta tag along with results. This is using properties.</p>
<p>You can use properties and meta names at the same time, too:</p>

<pre>    swish-e -w creator=(accounting or marketing) -p creator -s creator
</pre>
<p>That searches only in the &quot;creator&quot; <i>meta name</i> for either of the words &quot;accounting&quot; or &quot;marketing&quot;, prints out the contents of the contents of the &quot;creator&quot; <i>property</i>, and sorts the results by the &quot;creator&quot; <i>property name</i>.</p>
<p>(See also the &quot;-x&quot; output format switch in SWISH-RUN.)</p>
<p><i>Can Swish-e index multi-byte characters?</i></p>
<p>No. This will require much work to change. But, Swish-e works with eight-bit characters, so many characters sets can be used. Note that it does call the ANSI-C <i>tolower()</i> function which does depend on the current locale setting. See <a href="/docs/linux/man/7-locale/">locale</a>(7) for more information. <br/>
</p>
<p><b>Indexing</b></p>
<p><i>How do I pass Swish-e a list of files to index?</i></p>
<p>Currently, there is not a configuration directive to include a file that contains a list of files to index. But, there is a directive to include another configuration file.</p>

<pre>    IncludeConfigFile /path/to/other/config
</pre>
<p>And in &quot;/path/to/other/config&quot; you can say:</p>

<pre>    IndexDir file1 file2 file3 file4 file5 ...
    IndexDir file20 file21 file22
</pre>
<p>You may also specify more than one configuration file on the command line:</p>

<pre>    ./swish-e -c config_one config_two config_three
</pre>
<p>Another option is to create a directory with symbolic links of the files to index, and index just that directory.</p>
<p><i>How does Swish-e know which parser to use?</i></p>
<p>Swish can parse HTML, XML, and text documents. The parser is set by associating a file extension with a parser by the &quot;IndexContents&quot; directive. You may set the default parser with the &quot;DefaultContents&quot; directive. If a document is not assigned a parser it will default to the HTML parser (HTML2 if built with libxml2).</p>
<p>You may use Filters or an external program to convert documents to HTML, XML, or text.</p>
<p><i>Can I reindex and search at the same time?</i></p>
<p>Yes. Starting with version 2.2 Swish-e indexes to temporary files, and then renames the files when indexing is complete. On most systems renames are atomic. But, since Swish-e also generates more than one file during indexing there will be a very short period of time between renaming the various files when the index is out of sync.</p>
<p>Settings in <i>src/config.h</i> control some options related to temporary files, and their use during indexing.</p>
<p><i>Can I index phrases?</i></p>
<p>Phrases are indexed automatically. To search for a phrase simply place double quotes around the phrase.</p>
<p>For example:</p>

<pre>    swish-e -w 'free and &quot;fast search engine&quot;'
</pre>
<p><i>How can I prevent phrases from matching across sentences?</i></p>
<p>Use the BumpPositionCounterCharacters configuration directive.</p>
<p><i>Swish-e isn't indexing a certain word or phrase.</i></p>
<p>There are a number of configuration parameters that control what Swish-e considers a &quot;word&quot; and it has a debugging feature to help pinpoint any indexing problems.</p>
<p>Configuration file directives (SWISH-CONFIG) &quot;WordCharacters&quot;, &quot;BeginCharacters&quot;, &quot;EndCharacters&quot;, &quot;IgnoreFirstChar&quot;, and &quot;IgnoreLastChar&quot; are the main settings that Swish-e uses to define a &quot;word&quot;. See SWISH-CONFIG and SWISH-RUN for details.</p>
<p>Swish-e also uses compile-time defaults for many settings. These are located in <i>src/config.h</i> file.</p>
<p>Use of the command line arguments &quot;-k&quot;, &quot;-v&quot; and &quot;-T&quot; are useful when debugging these problems. Using &quot;-T INDEXED_WORDS&quot; while indexing will display each word as it is indexed. You should specify one file when using this feature since it can generate a lot of output.</p>

<pre>     ./swish-e -c my.conf -i problem.file -T INDEXED_WORDS
</pre>
<p>You may also wish to index a single file that contains words that are or are not indexing as you expect and use -T to output debugging information about the index. A useful command might be:</p>

<pre>    ./swish-e -f index.swish-e -T INDEX_FULL
</pre>
<p>Once you see how Swish-e is parsing and indexing your words, you can adjust the configuration settings mentioned above to control what words are indexed.</p>
<p>Another useful command might be:</p>

<pre>     ./swish-e -c my.conf -i problem.file -T PARSED_WORDS INDEXED_WORDS
</pre>
<p>This will show white-spaced words parsed from the document (PARSED_WORDS), and how those words are split up into separate words for indexing (INDEXED_WORDS).</p>
<p><i>How do I keep Swish-e from indexing numbers?</i></p>
<p>Swish-e indexes words as defined by the &quot;WordCharacters&quot; setting, as described above. So to avoid indexing numbers you simply remove digits from the &quot;WordCharacters&quot; setting.</p>
<p>There are also some settings in <i>src/config.h</i> that control what &quot;words&quot; are indexed. You can configure swish to never index words that are all digits, vowels, or consonants, or that contain more than some consecutive number of digits, vowels, or consonants. In general, you won't need to change these settings.</p>
<p>Also, there's an experimental feature called &quot;IgnoreNumberChars&quot; which allows you to define a set of characters that describe a number. If a word is made up of <b>only</b> those characters it will not be indexed.</p>
<p><i>Swish-e crashes and burns on a certain file. What can I do?</i></p>
<p>This shouldn't happen. If it does please post to the Swish-e discussion list the details so it can be reproduced by the developers.</p>
<p>In the mean time, you can use a &quot;FileRules&quot; directive to exclude the particular file name, or pathname, or its title. If there are serious problems in indexing certain types of files, they may not have valid text in them (they may be binary files, for instance). You can use NoContents to exclude that type of file.</p>
<p>Swish-e will issue a warning if an embedded null character is found in a document. This warning will be an indication that you are trying to index binary data. If you need to index binary files try to find a program that will extract out the text (e.g. <i><a href="/docs/linux/man/1-strings/">strings</a></i>(1), <i><a href="/docs/linux/man/1-catdoc/">catdoc</a></i>(1), <i><a href="/docs/linux/man/1-pdftotext/">pdftotext</a></i>(1)).</p>
<p><i>How to I prevent indexing of some documents?</i></p>
<p>When using the file system to index your files you can use the &quot;FileRules&quot; directive. Other than &quot;FileRules title&quot;, &quot;FileRules&quot; only works with the file system (&quot;-S fs&quot;) indexing method, not with &quot;-S prog&quot; or &quot;-S http&quot;.</p>
<p>If you are spidering a site you have control over, use a <i>robots.txt</i> file in your document root. This is a standard way to excluded files from search engines, and is fully supported by Swish-e. See http://www.robotstxt.org/</p>
<p>If spidering a website with the included <i>spider.pl</i> program then add any necessary tests to the spider's configuration file. Type &lt;perldoc spider.pl&gt; in the &quot;prog-bin&quot; directory for details or see the spider documentation on the Swish-e website. Look for the section on callback functions.</p>
<p>If using the libxml2 library for parsing HTML (which you probably are), you may also use the Meta Robots Exclusion in your documents:</p>

<pre>    &lt;meta name=&quot;robots&quot; content=&quot;noindex&quot;&gt;
</pre>
<p>See the obeyRobotsNoIndex directive.</p>
<p><i>How do I prevent indexing parts of a document?</i></p>
<p>To prevent Swish-e from indexing a common header, footer, or navigation bar, AND you are using libxml2 for parsing HTML, then you may use a fake HTML tag around the text you wish to ignore and use the &quot;IgnoreMetaTags&quot; directive. This will generate an error message if the &quot;ParserWarningLevel&quot; is set as it's invalid HTML.</p>
<p>&quot;IgnoreMetaTags&quot; works with XML documents (and HTML documents when using libxml2 as the parser), but not with documents parsed by the text (TXT) parser.</p>
<p>If you are using the libxml2 parser (HTML2 and XML2) then you can use the the following comments in your documents to prevent indexing:</p>

<pre>       &lt;!-- SwishCommand noindex --&gt;
       &lt;!-- SwishCommand index --&gt;
</pre>
<p>and/or these may be used also:</p>

<pre>       &lt;!-- noindex --&gt;
       &lt;!-- index --&gt;
</pre>
<p><i>How do I modify the path or URL of the indexed documents.</i></p>
<p>Use the &quot;ReplaceRules&quot; configuration directive to rewrite path names and URLs. If you are using &quot;-S prog&quot; input method you may set the path to any string.</p>
<p><i>How can I index data from a database?</i></p>
<p>Use the &quot;prog&quot; document source method of indexing. Write a program to extract out the data from your database, and format it as XML, HTML, or text. See the examples in the &quot;prog-bin&quot; directory, and the next question.</p>
<p><i>How do I index my PDF, Word, and compressed documents?</i></p>
<p>Swish-e can internally only parse HTML, XML and TXT (text) files by default, but can make use of <i>filters</i> that will convert other types of files such as MS Word documents, PDF, or gzipped files into one of the file types that Swish-e understands.</p>
<p>Please see SWISH-CONFIG and the examples in the <i>filters</i> and <i>filter-bin</i> directory for more information.</p>
<p>See the next question to learn about the filtering options with Swish-e.</p>
<p><i>How do I filter documents?</i></p>
<p>The term &quot;filter&quot; in Swish-e means the converstion of a document of one type (one that swish-e cannot index directly) into a type that Swish-e can index, namely HTML, plain text, or XML. To add to the confusion, there are a number of ways to accomplish this in Swish-e. So here's a bit of background.</p>
<p>The FileFilter directive was added to swish first. This feature allows you to specify a program to run for documents that match a given file extension. For example, to filter PDF files (files that end in .pdf) you can specify the configuation setting of:</p>

<pre>    FileFilter .pdf pdftotext   &quot;'%p' -&quot;
</pre>
<p>which says to run the program &quot;pdftotext&quot; passing it the pathname of the file (%p) and a dash (which tells pdftotext to output to stdout). Then for each .pdf file Swish-e runs this program and reads in the filtered document from the output from the filter program.</p>
<p>This has the advantage that it is easy to setup -- a single line in the config file is all that is needed to add the filter into Swish-e. But it also has a number of problems. For example, if you use a Perl script to do your filtering it can be very slow since the filter script must be run (and thus compiled) for each processed document. This is exacerbated when using the -S http method since the -S http method also uses a Perl script that is run for every URL fetched. Also, when using -S prog method of input (reading input from a program) using FileFilter means that Swish-e must first read the file in from the external program and then write the file out to a temporary file before running the filter.</p>
<p>With -S prog it makes much more sense to filter the document in the program that is fetching the documents than to have swish-e read the file into memory, write it to a temporary file and then run an external program.</p>
<p>The Swish-e distribution contains a couple of example -S prog programs. <i>spider.pl</i> is a reasonably full-featured web spider that offers many more options than the -S http method. And it is much faster than running -S http, too.</p>
<p>The spider has a perl configuration file, which means you can add programming logic right into the configuration file without editing the spider program. One bit of logic that is provided in the spider's configuration file is a &quot;call-back&quot; function that allows you to filter the content. In other words, before the spider passes a fetched web document to swish for indexing the spider can call a simple subroutine in the spider's configuration file passing the document and its content type. The subroutine can then look at the content type and decide if the document needs to be filtered.</p>
<p>For example, when processing a document of type &quot;application/msword&quot; the call-back subroutine might call the doc2txt.pm perl module, and a document of type &quot;appliation/pdf&quot; could use the pdf2html.pm module. The <i>prog-bin/SwishSpiderConfig.pl</i> file shows this usage.</p>
<p>This system works reasonably well, but also means that more work is required to setup the filters. First, you must explicitly check for specific content types and then call the appropriate Perl module, and second, you have to know how each module must be called and how each returns the possibly modified content.</p>
<p>In comes SWISH::Filter.</p>
<p>To make things easier the SWISH::Filter Perl module was created. The idea of this module is that there is one interface used to filter all types of documents. So instead of checking for specific types of content you just pass the content type and the document to the SWISH::Filter module and it returns a new content type and document if it was filtered. The filters that do the actual work are designed with a standard interface and work like filter &quot;plug-ins&quot;. Adding new filters means just downloading the filter to a directory and no changes are needed to the spider's configuation file. Download a filter for Postscript and next time you run indexing your Postscript files will be indexed.</p>
<p>Since the filters are standardized, hopefully when you have the need to filter documents of a specific type there will already be a filter ready for your use.</p>
<p>Now, note that the perl modules may or may not do the actual conversion of a document. For example, the PDF conversion module calls the pdfinfo and pdftotext programs. Those programs (part of the Xpfd package) must be installed separately from the filters.</p>
<p>The SwishSpiderConfig.pl examle spider configuration file shows how to use the SWISH::Filter module for filtering. This file is installed at $prefix/share/doc/swish-e/examples/prog-bin, where $prefix is normally /usr/local on unix-type machines.</p>
<p>The SWISH::Filter method of filtering can also be used with the -S http method of indexing. By default the <i>swishspider</i> program (the Perl helper script that fetches documents from the web) will attempt to use the SWISH::Filter module if it can be found in Perls library path. This path is set automatically for spider.pl but not for swishspider (because it would slow down a method that's already slow and spider.pl is recommended over the -S http method).</p>
<p>Therefore, all that's required to use this system with -S http is setting the @INC array to point to the filter directory.</p>
<p>For example, if the swish-e distribution was unpacked into ~/swish-e:</p>

<pre>   PERL5LIB=~/swish-e/filters swish-e -c conf -S http
</pre>
<p>will allow the -S http method to make use of the SWISH::Filter module.</p>
<p>Note that if you are not using the SWISH::Filter module you may wish to edit the <i>swishspider</i> program and disable the use of the SWISH::Filter module using this setting:</p>

<pre>    use constant USE_FILTERS  =&gt; 0;  # disable SWISH::Filter
</pre>
<p>This prevents the program from attempting to use the SWISH::Filter module for every non-text URL that is fetched. Of course, if you are concerned with indexing speed you should be using the -S prog method with spider.pl instead of -S http.</p>
<p>If you are not spidering, but you still want to make use of the SWISH::Filter module for filtering you can use the DirTree.pl program (in $prefix/lib/swish-e). This is a simple program that traverses the file system and uses SWISH::Filter for filtering.</p>
<p>Here's two examples of how to run a filter program, one using Swish-e's &quot;FileFilter&quot; directive, another using a &quot;prog&quot; input method program. See the <i>SwishSpiderConfig.pl</i> file for an example of using the SWISH::Filter module.</p>
<p>These filters simply use the program &quot;/bin/cat&quot; as a filter and only indexes .html files.</p>
<p>First, using the &quot;FileFilter&quot; method, here's the entire configuration file (swish.conf):</p>

<pre>    IndexDir .
    IndexOnly .html
    FileFilter .html &quot;/bin/cat&quot;   &quot;'%p'&quot;
</pre>
<p>and index with the command</p>

<pre>    swish-e -c swish.conf -v 1
</pre>
<p>Now, the same thing with using the &quot;-S prog&quot; document source input method and a Perl program called catfilter.pl. You can see that's it's much more work than using the &quot;FileFilter&quot; method above, but provides a place to do additional processing. In this example, the &quot;prog&quot; method is only slightly faster. But if you needed a perl script to run as a FileFilter then &quot;prog&quot; will be significantly faster.</p>

<pre>    #!/usr/local/bin/perl -w
    use strict;
    use File::Find;  # for recursing a directory tree
</pre>

<pre>    $/ = undef;
    find(
        { wanted =&gt; \&amp;wanted, no_chdir =&gt; 1, },
        '.',
    );
</pre>

<pre>    sub wanted {
        return if -d;
        return unless /\.html$/;
</pre>

<pre>        my $mtime  = (stat)[9];
</pre>

<pre>        my $child = open( FH, '-⎪' );
        die &quot;Failed to fork $!&quot; unless defined $child;
        exec '/bin/cat', $_ unless $child;
</pre>

<pre>        my $content = &lt;FH&gt;;
        my $size = length $content;
</pre>

<pre>        print &lt;&lt;EOF;
    Content-Length: $size
    Last-Mtime: $mtime
    Path-Name: $_
</pre>

<pre>    EOF
</pre>

<pre>        print &lt;FH&gt;;
    }
</pre>
<p>And index with the command:</p>

<pre>    swish-e -S prog -i ./catfilter.pl -v 1
</pre>
<p>This example will probably not work under Windows due to the '-⎪' open. A simple piped open may work just as well:</p>
<p>That is, replace:</p>

<pre>    my $child = open( FH, '-⎪' );
    die &quot;Failed to fork $!&quot; unless defined $child;
    exec '/bin/cat', $_ unless $child;
</pre>
<p>with this:</p>

<pre>    open( FH, &quot;/bin/cat $_ ⎪&quot; ) or die $!;
</pre>
<p>Perl will try to avoid running the command through the shell if meta characters are not passed to the open. See &quot;perldoc -f open&quot; for more information.</p>
<p><i>Eh, but I just want to know how to index PDF documents!</i></p>
<p>See the examples in the <i>conf</i> directory and the comments in the <i>SwishSpiderConfig.pl</i> file.</p>
<p>See the previous question for the details on filtering. The method you decide to use will depend on how fast you want to index, and your comfort level with using Perl modules.</p>
<p>Regardless of the filtering method you use you will need to install the Xpdf packages available from http://www.foolabs.com/xpdf/.</p>
<p><i>I'm using Windows and can't get Filters or the prog input method to work!</i></p>
<p>Both the &quot;-S prog&quot; input method and filters use the &quot;popen()&quot; system call to run the external program. If your external program is, for example, a perl script, you have to tell Swish-e to run perl, instead of the script. Swish-e will convert forward slashes to backslashes when running under Windows.</p>
<p>For example, you would need to specify the path to perl as (assuming this is where perl is on your system):</p>

<pre>    IndexDir e:/perl/bin/perl.exe
</pre>
<p>Or run a filter like:</p>

<pre>    FileFilter .foo e:/perl/bin/perl.exe 'myscript.pl &quot;%p&quot;'
</pre>
<p>It's often easier to just install Linux.</p>
<p><i>How do I index non-English words?</i></p>
<p>Swish-e indexes 8-bit characters only. This is the ISO 8859-1 Latin-1 character set, and includes many non-English letters (and symbols). As long as they are listed in &quot;WordCharacters&quot; they will be indexed.</p>
<p>Actually, you probably can index any 8-bit character set, as long as you don't mix character sets in the same index and don't use libxml2 for parsing (see below).</p>
<p>The &quot;TranslateCharacters&quot; directive (SWISH-CONFIG) can translate characters while indexing and searching. You may specify the mapping of one character to another character with the &quot;TranslateCharacters&quot; directive.</p>
<p>&quot;TranslateCharacters :ascii7:&quot; is a predefined set of characters that will translate eight-bit characters to ascii7 characters. Using the &quot;:ascii7:&quot; rule will, for example, translate &quot;Ääç&quot; to &quot;aac&quot;. This means: searching &quot;Çelik&quot;, &quot;çelik&quot; or &quot;celik&quot; will all match the same word.</p>
<p>Note: When using libxml2 for parsing, parsed documents are converted internally (within libxml2) to UTF-8. This is converted to ISO 8859-1 Latin-1 when indexing. In cases where a string can not be converted from UTF-8 to ISO 8859-1 (because it contains non 8859-1 characters), the string will be sent to Swish-e in UTF-8 encoding. This will results in some words indexed incorrectly. Setting &quot;ParserWarningLevel&quot; to 1 or more will display warnings when UTF-8 to 8859-1 conversion fails.</p>
<p><i>Can I add/remove files from an index?</i></p>
<p>Try building swish-e with the &quot;--enable-incremental&quot; option.</p>
<p>The rest of this FAQ applies to the default swish-e format.</p>
<p>Swish-e currently has no way to add or remove items from its index. But, Swish-e indexes so quickly that it's often possible to reindex the entire document set when a file needs to be added, modified or removed. If you are spidering a remote site then consider caching documents locally compressed.</p>
<p>Incremental additions can be handled in a couple of ways, depending on your situation. It's probably easiest to create one main index every night (or every week), and then create an index of just the new files between main indexing jobs and use the &quot;-f&quot; option to pass both indexes to Swish-e while searching.</p>
<p>You can merge the indexes into one index (instead of using -f), but it's not clear that this has any advantage over searching multiple indexes.</p>
<p>How does one create the incremental index?</p>
<p>One method is by using the &quot;-N&quot; switch to pass a file path to Swish-e when indexing. It will only index files that have a last modification date &quot;newer&quot; than the file supplied with the &quot;-N&quot; switch.</p>
<p>This option has the disadvantage that Swish-e must process every file in every directory as if they were going to be indexed (the test for &quot;-N&quot; is done last right before indexing of the file contents begin and after all other tests on the file have been completed) -- all that just to find a few new files.</p>
<p>Also, if you use the Swish-e index file as the file passed to &quot;-N&quot; there may be files that were added after indexing was started, but before the index file was written. This could result in a file not being added to the index.</p>
<p>Another option is to maintain a parallel directory tree that contains symlinks pointing to the main files. When a new file is added (or changed) to the main directory tree you create a symlink to the real file in the parallel directory tree. Then just index the symlink directory to generate the incremental index.</p>
<p>This option has the disadvantage that you need to have a central program that creates the new files that can also create the symlinks. But, indexing is quite fast since Swish-e only has to look at the files that need to be indexed. When you run full indexing you simply unlink (delete) all the symlinks.</p>
<p>Both of these methods have issues where files could end up in both indexes, or files being left out of an index. Use of file locks while indexing, and hash lookups during searches can help prevent these problems.</p>
<p><i>I run out of memory trying to index my files.</i></p>
<p>It's true that indexing can take up a lot of memory! Swish-e is extremely fast at indexing, but that comes at the cost of memory.</p>
<p>The best answer is install more memory.</p>
<p>Another option is use the &quot;-e&quot; switch. This will require less memory, but indexing will take longer as not all data will be stored in memory while indexing. How much less memory and how much more time depends on the documents you are indexing, and the hardware that you are using.</p>
<p>Here's an example of indexing all .html files in /usr/doc on Linux. This first example is <i>without</i> &quot;-e&quot; and used about 84M of memory:</p>

<pre>    270279 unique words indexed.
    23841 files indexed.  177640166 total bytes.
    Elapsed time: 00:04:45 CPU time: 00:03:19
</pre>
<p>This is <i>with</i> &quot;-e&quot;, and used about 26M or memory:</p>

<pre>    270279 unique words indexed.
    23841 files indexed.  177640166 total bytes.
    Elapsed time: 00:06:43 CPU time: 00:04:12
</pre>
<p>You can also build a number of smaller indexes and then merge together with &quot;-M&quot;. Using &quot;-e&quot; while merging will save memory.</p>
<p>Finally, if you do build a number of smaller indexes, you can specify more than one index when searching by using the &quot;-f&quot; switch. Sorting large results sets by a property will be slower when specifying multiple index files while searching.</p>
<p><i>&quot;too many open files&quot; when indexing with -e option</i></p>
<p>Some platforms report &quot;too many open files&quot; when using the -e economy option. The -e feature uses many temporary files (something like 377) plus the index files and this may exceed your system's limits.</p>
<p>Depending on your platform you may need to set &quot;ulimit&quot; or &quot;unlimit&quot;.</p>
<p>For example, under Linux bash shell:</p>

<pre>  $ ulimit -n 1024
</pre>
<p>Or under an old Sparc</p>

<pre>  % unlimit openfiles
</pre>
<p><i>My system admin says Swish-e uses too much of the CPU!</i></p>
<p>That's a good thing! That expensive CPU is supposed to be busy.</p>
<p>Indexing takes a lot of work -- to make indexing fast much of the work is done in memory which reduces the amount of time Swish-e is waiting on I/O. But, there's two things you can try:</p>
<p>The &quot;-e&quot; option will run Swish-e in economy mode, which uses the disk to store data while indexing. This makes Swish-e run somewhat slower, but also uses less memory. Since it is writing to disk more often it will be spending more time waiting on I/O and less time in CPU. Maybe.</p>
<p>The other thing is to simply lower the priority of the job using the <i><a href="/docs/linux/man/1-nice/">nice</a></i>(1) command:</p>

<pre>    /bin/nice -15 swish-e -c search.conf
</pre>
<p>If concerned about searching time, make sure you are using the -b and -m switches to only return a page at a time. If you know that your result sets will be large, and that you wish to return results one page at a time, and that often times many pages of the same query will be requested, you may be smart to request all the documents on the first request, and then cache the results to a temporary file. The perl module File::Cache makes this very simple to accomplish. <br/>
</p>
<p><b>Spidering</b></p>
<p><i>How can I index documents on a web server?</i></p>
<p>If possible, use the file system method &quot;-S fs&quot; of indexing to index documents in you web area of the file system. This avoids the overhead of spidering a web server and is much faster. (&quot;-S fs&quot; is the default method if &quot;-S&quot; is not specified).</p>
<p>If this is impossible (the web server is not local, or documents are dynamically generated), Swish-e provides two methods of spidering. First, it includes the http method of indexing &quot;-S http&quot;. A number of special configuration directives are available that control spidering (see &quot;Directives for the HTTP Access Method Only&quot; in SWISH-CONFIG). A perl helper script (swishspider) is included in the <i>src</i> directory to assist with spidering web servers. There are example configurations for spidering in the <i>conf</i> directory.</p>
<p>As of Swish-e 2.2, there's a general purpose &quot;prog&quot; document source where a program can feed documents to it for indexing. A number of example programs can be found in the &quot;prog-bin&quot; directory, including a program to spider web servers. The provided spider.pl program is full-featured and is easily customized.</p>
<p>The advantage of the &quot;prog&quot; document source feature over the &quot;http&quot; method is that the program is only executed one time, where the swishspider.pl program used in the &quot;http&quot; method is executed once for every document read from the web server. The forking of Swish-e and compiling of the perl script can be quite expensive, time-wise.</p>
<p>The other advantage of the &quot;spider.pl&quot; program is that it's simple and efficient to add filtering (such as for PDF or MS Word docs) right into the spider.pl's configuration, and it includes features such as MD5 checks to prevent duplicate indexing, options to avoid spidering some files, or index but avoid spidering. And since it's a perl program there's no limit on the features you can add.</p>
<p><i>Why does swish report &quot;./swishspider: not found&quot;?</i></p>
<p>Does the file <i>swishspider</i> exist where the error message displays? If not, either set the configuration option SpiderDirectory to point to the directory where the <i>swishspider</i> program is found, or place the <i>swishspider</i> program in the current directory when running swish-e.</p>
<p>If you are running Windows, make sure &quot;perl&quot; is in your path. Try typing <i>perl</i> from a command prompt.</p>
<p>If you not running windows, make sure that the shebang line (the first line of the swishspider program that starts with #!) points to the correct location of perl. Typically this will be <i>/usr/bin/perl</i> or <i>/usr/local/bin/perl</i>. Also, make sure that you have execute and read permissions on <i>swishspider</i>.</p>
<p>The <i>swishspider</i> perl script is only used with the -S http method of indexing.</p>
<p><i>I'm using the spider.pl program to spider my web site, but some large files are not indexed.</i></p>
<p>The &quot;spider.pl&quot; program has a default limit of 5MB file size. This can be changed with the &quot;max_size&quot; parameter setting. See &quot;perldoc spider.pl&quot; for more information.</p>
<p><i>I still don't think all my web pages are being indexed.</i></p>
<p>The <i>spider.pl</i> program has a number of debugging switches and can be quite verbose in telling you what's happening, and why. See &quot;perldoc spider.pl&quot; for instructions.</p>
<p><i>Swish is not spidering Javascript links!</i></p>
<p>Swish cannot follow links generated by Javascript, as they are generated by the browser and are not part of the document.</p>
<p><i>How do I spider other websites and combine it with my own (filesystem) index?</i></p>
<p>You can either merge &quot;-M&quot; two indexes into a single index, or use &quot;-f&quot; to specify more than one index while searching.</p>
<p>You will have better results with the &quot;-f&quot; method. <br/>
</p>
<p><b>Searching</b></p>
<p><i>How do I limit searches to just parts of the index?</i></p>
<p>If you can identify &quot;parts&quot; of your index by the path name you have two options.</p>
<p>The first options is by indexing the document path. Add this to your configuration:</p>

<pre>    MetaNames swishdocpath
</pre>
<p>Now you can search for words or phrases in the path name:</p>

<pre>    swish-e -w 'foo AND swishdocpath=(sales)'
</pre>
<p>So that will only find documents with the word &quot;foo&quot; and where the file's path contains &quot;sales&quot;. That might not works as well as you like, though, as both of these paths will match:</p>

<pre>    /web/sales/products/index.html
    /web/accounting/private/sales_we_messed_up.html
</pre>
<p>This can be solved by searching with a phrase (assuming &quot;/&quot; is not a WordCharacter):</p>

<pre>    swish-e -w 'foo AND swishdocpath=(&quot;/web/sales/&quot;)'
    swish-e -w 'foo AND swishdocpath=(&quot;web sales&quot;)'  (same thing)
</pre>
<p>The second option is a bit more powerful. With the &quot;ExtractPath&quot; directive you can use a regular expression to extract out a sub-set of the path and save it as a separate meta name:</p>

<pre>    MetaNames department
    ExtractPath department regex !^/web/([^/]+).+$!$1/
</pre>
<p>Which says match a path that starts with &quot;/web/&quot; and extract out everything after that up to, but not including the next &quot;/&quot; and save it in variable $1, and then match everything from the &quot;/&quot; onward. Then replace the entire matches string with $1. And that gets indexed as meta name &quot;department&quot;.</p>
<p>Now you can search like:</p>

<pre>    swish-e -w 'foo AND department=sales'
</pre>
<p>and be sure that you will only match the documents in the /www/sales/* path. Note that you can map completely different areas of your file system to the same metaname:</p>

<pre>    # flag the marketing specific pages
    ExtractPath department regex !^/web/(marketing⎪sales)/.+$!marketing/
    ExtractPath department regex !^/internal/marketing/.+$!marketing/
</pre>

<pre>    # flag the technical departments pages
    ExtractPath department regex !^/web/(tech⎪bugs)/.+$!tech/
</pre>
<p>Finally, if you have something more complicated, use &quot;-S prog&quot; and write a perl program or use a filter to set a meta tag when processing each file.</p>
<p><i>How is ranking calculated?</i></p>
<p>The &quot;swishrank&quot; property value is calculated based on which Ranking Scheme (or algorithm) you have selected. In this discussion, any time the word <b>fancy</b> is used, you should consult the actual code for more details. It is open source, after all.</p>
<p>Things you can do to affect ranking:</p>
<dl> 
<dt>MetaNamesRank</dt> 
<dd>You may configure your index to bias certain metaname values more or less than others. See the &quot;MetaNamesRank&quot; configuration option in SWISH-CONFIG.</dd> 
<dt>IgnoreTotalWordCountWhenRanking</dt> 
<dd>Set to 1 (default) or 0 in your config file. See SWISH-CONFIG. <b>NOTE:</b> You must set this to 0 to use the IDF Ranking Scheme.</dd> 
<dt>structure</dt> 
<dd>Each term's position in each HTML document is given a structure value based on the context in which the word appears. The structure value is used to artificially inflate the frequency of each term in that particular document. These structural values are defined in <i>config.h</i>:  <pre> #define RANK_TITLE             7
 #define RANK_HEADER            5
 #define RANK_META              3
 #define RANK_COMMENTS          1
 #define RANK_EMPHASIZED        0
    </pre> <p>For example, if the word &quot;foo&quot; appears in the title of a document, the Scheme will treat that document as if &quot;foo&quot; appeared 7 additional times.</p> </dd>
</dl>
<p>All Schemes share the following characteristics:</p>
<dl> 
<dt>AND searches</dt> 
<dd>The rank value is averaged for all AND'd terms. Terms within a set of parentheses () are averaged as a single term (this is an acknowledged weakness and is on the TODO list).</dd> 
<dt>OR searches</dt> 
<dd>The rank value is summed and then doubled for each pair of OR'd terms. This results in higher ranks for documents that have multiple OR'd terms.</dd> 
<dt>scaled rank</dt> 
<dd>After a document's raw rank score is calculated, a final rank score is calculated using a fancy &quot;log()&quot; function. All the documents are then scaled against a base score of 1000. The top-ranked document will therefore always have a &quot;swishrank&quot; value of 1000.</dd>
</dl>
<p>Here is a brief overview of how the different Schemes work. The number in parentheses after the name is the value to invoke that scheme with &quot;swish-e -R&quot; or &quot;RankScheme()&quot;.</p>
<dl> 
<dt>Default (0)</dt> 
<dd>The default ranking scheme considers the number of times a term appears in a document (frequency), the MetaNamesRank and the structure value. The rank might be summarized as:  <pre> DocRank = Sum of ( structure + metabias )
    </pre> <p>Consider this output with the DEBUG_RANK variable set at compile time:</p>  <pre> Ranking Scheme: 0 
 Word entry 0 at position 6 has struct 7
 Word entry 1 at position 64 has struct 41
 Word entry 2 at position 71 has struct 9
 Word entry 3 at position 132 has struct 9
 Word entry 4 at position 154 has struct 9
 Word entry 5 at position 423 has struct 73
 Word entry 6 at position 541 has struct 73
 Word entry 7 at position 662 has struct 73
 File num: 1104.  Raw Rank: 21.  Frequency: 8 scaled rank: 30445
  Structure tally:
  struct 0x7 = count of 1 ( HEAD TITLE FILE ) x rank map of 8 = 8
    </pre>  <pre>  struct 0x9 = count of 3 ( BODY FILE ) x rank map of 1 = 3
    </pre>  <pre>  struct 0x29 = count of 1 ( HEADING BODY FILE ) x rank map of 6 = 6
    </pre>  <pre>  struct 0x49 = count of 3 ( EM BODY FILE ) x rank map of 1 = 3
    </pre> <p>Every word instance starts with a base score of 1. Then for each instance of your word, a running sum is taken of the structural value of that word position plus any bias you've configured. In the example above, the raw rank is &quot;1 + 8 + 3 + 6 + 3 = 21&quot;.</p> <p>Consider this line:</p>  <pre>  struct 0x7 = count of 1 ( HEAD TITLE FILE ) x rank map of 8 = 8
    </pre> <p>That means there was one instance of our word in the title of the file. It's context was in the &lt;head&gt; tagset, inside the &lt;title&gt;. The &lt;title&gt; is the most specific structure, so it gets the RANK_TITLE score: 7. The base rank of 1 plus the structure score of 7 equals 8. If there had been two instances of this word in the title, then the score would have been &quot;8 + 8 = 16&quot;.</p> </dd> 
<dt>IDF (1)</dt> 
<dd>IDF is short for Inverse Document Frequency. That's fancy ranking lingo for taking into account the total frequency of a term across the entire index, in addition to the term's frequency in a single document. IDF ranking also uses the relative density of a word in a document to judge its relevancy. Words that appear more often in a doc make that doc's rank higher, and longer docs are not weighted higher than shorter docs. <p>The IDF Scheme might be summarized as:</p>  <pre>  DocRank = Sum of ( density * idf * ( structure + metabias ) )
    </pre> <p>Consider this output from DEBUG_RANK:</p>  <pre> Ranking Scheme: 1 
 File num: 1104  Word Score: 1  Frequency: 8  Total files: 1451   
 Total word freq: 108   IDF: 2564  
 Total words: 1145877   Indexed words in this doc: 562   
 Average words: 789   Density: 1120    Word Weight: 28716   
 Word entry 0 at position 6 has struct 7
 Word entry 1 at position 64 has struct 41
 Word entry 2 at position 71 has struct 9
 Word entry 3 at position 132 has struct 9
 Word entry 4 at position 154 has struct 9
 Word entry 5 at position 423 has struct 73
 Word entry 6 at position 541 has struct 73
 Word entry 7 at position 662 has struct 73
 Rank after IDF weighting: 574321  
 scaled rank: 132609
  Structure tally:
  struct 0x7 = count of  1 ( HEAD TITLE FILE ) x rank map of 8 = 8
    </pre>  <pre>  struct 0x9 = count of  3 ( BODY FILE ) x rank map of 1 = 3
    </pre>  <pre>  struct 0x29 = count of  1 ( HEADING BODY FILE ) x rank map of 6 = 6
    </pre>  <pre>  struct 0x49 = count of  3 ( EM BODY FILE ) x rank map of 1 = 3
    </pre> <p>It is similar to the default Scheme, but notice how the total number of files in the index and the total word frequency (as opposed to the document frequency) are both part of the equation.</p> </dd>
</dl>
<p>Ranking is a complicated subject. SWISH-E allows for more Ranking Schemes to be developed and experimented with, using the -R option (from the swish-e command) and the RankScheme (see the API documentation). Experiment and share your findings via the discussion list.</p>
<p><i>How can I limit searches to the title, body, or comment?</i></p>
<p>Use the &quot;-t&quot; switch.</p>
<p><i>I can't limit searches to title/body/comment.</i></p>
<p>Or, <i>I can't search with meta names, all the names are indexed as</i> <i>&quot;plain&quot;.</i></p>
<p>Check in the config.h file if #define INDEXTAGS is set to 1. If it is, change it to 0, recompile, and index again. When INDEXTAGS is 1, ALL the tags are indexed as plain text, that is you index &quot;title&quot;, &quot;h1&quot;, and so on, AND they loose their indexing meaning. If INDEXTAGS is set to 0, you will still index meta tags and comments, unless you have indicated otherwise in the user config file with the IndexComments directive.</p>
<p>Also, check for the &quot;UndefinedMetaTags&quot; setting in your configuration file.</p>
<p><i>I've tried running the included CGI script and I get a &quot;Internal Server Error&quot;</i></p>
<p>Debugging CGI scripts are beyond the scope of this document. Internal Server Error basically means &quot;check the web server's log for an error message&quot;, as it can mean a bad shebang (#!) line, a missing perl module, FTP transfer error, or simply an error in the program. The CGI script <i>swish.cgi</i> in the <i>example</i> directory contains some debugging suggestions. Type &quot;perldoc swish.cgi&quot; for information.</p>
<p>There are also many, many CGI FAQs available on the Internet. A quick web search should offer help. As a last resort you might ask your webadmin for help...</p>
<p><i>When I try to view the swish.cgi page I see the contents of the Perl program.</i></p>
<p>Your web server is not configured to run the program as a CGI script. This problem is described in &quot;perldoc swish.cgi&quot;.</p>
<p><i>How do I make Swish-e highlight words in search results?</i></p>
<p>Short answer:</p>
<p>Use the supplied swish.cgi or search.cgi scripts located in the <i>example</i> directory.</p>
<p>Long answer:</p>
<p>Swish-e can't because it doesn't have access to the source documents when returning results, of course. But a front-end program of your creation can highlight terms. Your program can open up the source documents and then use regular expressions to replace search terms with highlighted or bolded words.</p>
<p>But, that will fail with all but the most simple source documents. For HTML documents, for example, you must parse the document into words and tags (and comments). A word you wish to highlight may span multiple HTML tags, or be a word in a URL and you wish to highlight the entire link text.</p>
<p>Perl modules such as HTML::Parser and XML::Parser make word extraction possible. Next, you need to consider that Swish-e uses settings such as WordCharacters, BeginCharacters, EndCharacters, IgnoreFirstChar, and IgnoreLast, char to define a &quot;word&quot;. That is, you can't consider that a string of characters with white space on each side is a word.</p>
<p>Then things like TranslateCharacters, and HTML Entities may transform a source word into something else, as far as Swish-e is concerned. Finally, searches can be limited by metanames, so you may need to limit your highlighting to only parts of the source document. Throw phrase searches and stopwords into the equation and you can see that it's not a trivial problem to solve.</p>
<p>All hope is not lost, thought, as Swish-e does provide some help. Using the &quot;-H&quot; option it will return in the headers the current index (or indexes) settings for WordCharacters (and others) required to parse your source documents as it parses them during indexing, and will return a &quot;Parsed Words:&quot; header that will show how it parsed the query internally. If you use fuzzy indexing (word stemming, soundex, or metaphone) then you will also need to stem each word in your document before comparing with the &quot;Parsed Words:&quot; returned by Swish-e.</p>
<p>The Swish-e stemming code is available either by using the Swish-e Perl module (SWISH::API) or the C library (included with the swish-e distribution), or by using the SWISH::Stemmer module available on CPAN. Also on CPAN is the module Text::DoubleMetaphone. Using SWISH::API probably provides the best stemming support.</p>
<p><i>Do filters effect the performance during search?</i></p>
<p>No. Filters (FileFilter or via &quot;prog&quot; method) are only used for building the search index database. During search requests there will be no filter calls. <br/>
</p>
<p><b>I have read the FAQ but I still have questions about using Swish-e.</b></p>
<p>The Swish-e discussion list is the place to go. http://swish-e.org/. Please do not email developers directly. The list is the best place to ask questions.</p>
<p>Before you post please read <i>QUESTIONS AND TROUBLESHOOTING</i> located in the INSTALL page. You should also search the Swish-e discussion list archive which can be found on the swish-e web site.</p>
<p>In short, be sure to include in the following when asking for help.</p>
<dl> 
<dt>* The swish-e version (./swish-e -V)</dt> 
 
<dt>* What you are indexing (and perhaps a sample), and the number of files</dt> 
 
<dt>* Your Swish-e configuration file</dt> 
 
<dt>* Any error messages that Swish-e is reporting</dt> 

</dl> <h2>Document Info</h2>
<p>$Id: SWISH-FAQ.pod 2147 2008-07-21 02:48:55Z karpet $</p>
<p>.</p>
