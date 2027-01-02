---
title: "SWISH-CONFIG(1)"
name: "swish-config"
section: "1"
letter: "s"
url: "/docs/linux/man/1-swish-config/"
description: "SWISH-CONFIG – Configuration File Directives"
---

<p>SWISH-CONFIG – Configuration File Directives</p> <h2>OVERVIEW</h2>
<p>This document lists the available configuration directives available in Swish-e.</p> <h2>CONFIGURATION FILE</h2>
<p>What files Swish-e indexes and how they are indexed, and where the index is written can be controlled by a configuration file.</p>
<p>The configuration file is a text file composed of comments, blank lines, and <b>configuration directives</b>. The order of the directives is not important. Some directives may be used more than once in the configuration file, while others can only be used once (e.g. additional directives will overwrite preceding directives). Case of the directive is not important -- you may use upper, lower, or mixed case.</p>
<p>Comments are any line that begin with a &quot;#&quot;.</p>

<pre>    # This is a comment
</pre>
<p>As of 2.4.3 lines may be continued by placing a backslas as the last character on the line:</p>

<pre>    IgnoreWords \
        am \
        the \
        foo
</pre>
<p>Directives may take more than one parameter. Enclose single parameters that include whitespace in quotes (single or double). Inside of quotes the backslash escapes the next character.</p>

<pre>    ReplaceRules append &quot;foo bar&quot;   &lt;- define &quot;foo bar&quot; as a single parameter
</pre>
<p>If you need to include a quote character in the value either use a backslash to escape it, or enclose it in quotes of the other type.</p>
<p>Backslashes also have special meaning in regular expressions.</p>

<pre>    FileFilterMatch pdftotext &quot;'%p' -&quot; /\.pdf$/
</pre>
<p>This says that the dot is a real dot (instead of matching any character). If you place the regular expression in quotes then you must use double-backslashes.</p>

<pre>    FileFilterMatch pdftotext &quot;'%p' -&quot; &quot;/\\.pdf$/&quot;
</pre>
<p>Swish-e will convert the double backslash into a single backslash before passing the parameter to the regular expression compiler.</p>
<p>Commented example configuration files are included in the <i>conf</i> directory of the Swish-e distribution.</p>
<p>Some command line arguments can override directives specified in the configuration file. Please see also the SWISH-RUN for instructions on running Swish-e, and the SWISH-SEARCH page for information and examples on how to search your index.</p>
<p>The configuration file is specified to Swish-e by the &quot;-c&quot; switch. For example,</p>

<pre>    swish-e -c myconfig.conf
</pre>
<p>You may also split your directives up into different configuration files. This allows you to have a master configuration file used for many different indexes, and smaller configuration files for each separate index. You can specify the different configuration files when running from the command line with the &quot;-c&quot; switch (see SWISH-RUN), or you may include other Configuration file with the <b>IncludeConfigFile</b> directive below.</p>
<p>Typically, in a configuration file the directives are grouped together in some logical order -- that is, directives that control the source of the documents would be grouped together first, and directives that control how each document is filtered or its words index in another group of directives. (The directives listed below are grouped in this order).</p>
<p>The configuration file directives are listed below in these groups:</p>
<ul> <li>&quot;Administrative Headers Directives&quot; -- You may add administrative information to the header of the index file.</li> <li>&quot;Document Source Directives&quot; -- Directives for selecting the source documents and the location of the index file.</li> <li>&quot;Document Contents Directives&quot; -- Directives that control how a document content is indexed.</li> <li>&quot;Directives for the File Access method only&quot; -- These directives are only applicable to the File Access indexing method.</li> <li>&quot;Directives for the HTTP Access Method Only&quot; -- Likewise, these only apply to the HTTP Access method.</li> <li>&quot;Directives for the prog Access Method Only&quot; -- These only apply to the prog Access method.</li> <li>&quot;Document Filter Directives&quot; -- This is a special section that describes using document filters with Swish-e.</li>
</ul>
<p><b>Alphabetical Listing of Directives</b></p>
<ul> <li>AbsoluteLinks [yes⎪NO]</li> <li>BeginCharacters *string of characters*</li> <li>BumpPositionCounterCharacters *string*</li> <li>Buzzwords [*list of buzzwords*⎪File: path]</li> <li>CompressPositions [yes⎪NO]</li> <li>ConvertHTMLEntities [YES⎪no]</li> <li>DefaultContents [TXT⎪HTML⎪XML⎪TXT2⎪HTML2⎪XML2⎪TXT*⎪HTML*⎪XML*]</li> <li>Delay *seconds*</li> <li>DontBumpPositionOnEndTags *list of names*</li> <li>DontBumpPositionOnStartTags *list of names*</li> <li>EnableAltSearchSyntax [yes⎪NO]</li> <li>EndCharacters *string of characters*</li> <li>EquivalentServer *server alias*</li> <li>ExtractPath *metaname* [replace⎪remove⎪prepend⎪append⎪regex]</li> <li>FileFilter *suffix* *program* [options]</li> <li>FileFilterMatch *program* *options* *regex* [*regex* ...]</li> <li>FileInfoCompression [yes⎪NO]</li> <li>FileMatch [contains⎪is⎪regex] *regular expression*</li> <li>FileRules [contains⎪is⎪regex] *regular expression*</li> <li>FuzzyIndexingMode [NONE⎪Stemming⎪Soundex⎪Metaphone⎪DoubleMetaphone]</li> <li>FollowSymLinks [yes⎪NO]</li> <li>HTMLLinksMetaName *metaname*</li> <li>IgnoreFirstChar *string of characters*</li> <li>IgnoreLastChar *string of characters*</li> <li>IgnoreLimit *integer integer*</li> <li>IgnoreMetaTags *list of names*</li> <li>IgnoreNumberChars *list of characters*</li> <li>IgnoreTotalWordCountWhenRanking [YES⎪no]</li> <li>IgnoreWords [*list of stop words*⎪File: path]</li> <li>ImageLinksMetaName *metaname*</li> <li>IncludeConfigFile</li> <li>IndexAdmin *text*</li> <li>IndexAltTagMetaName *tagname*⎪as-text</li> <li>IndexComments [yes⎪NO]</li> <li>IndexContents [TXT⎪HTML⎪XML⎪TXT2⎪HTML2⎪XML2⎪TXT*⎪HTML*⎪XML*] *file extensions*</li> <li>IndexDescription *text*</li> <li>IndexDir [URL⎪directories or files]</li> <li>IndexFile *path*</li> <li>IndexName *text*</li> <li>IndexOnly *list of file suffixes*</li> <li>IndexPointer *text*</li> <li>IndexReport [0⎪1⎪2⎪3]</li> <li>MaxDepth *integer*</li> <li>MaxWordLimit *integer*</li> <li>MetaNameAlias *meta name* *list of aliases*</li> <li>MetaNames *list of names*</li> <li>MinWordLimit *integer*</li> <li>NoContents *list of file suffixes*</li> <li>obeyRobotsNoIndex [yes⎪NO]</li> <li>ParserWarnLevel [0⎪1⎪2⎪3]</li> <li>PreSortedIndex *list of property names*</li> <li>PropCompressionLevel [0-9]</li> <li>PropertyNameAlias *property name* *list of aliases*</li> <li>PropertyNames *list of meta names*</li> <li>PropertyNamesCompareCase *list of meta names*</li> <li>PropertyNamesIgnoreCase *list of meta names*</li> <li>PropertyNamesNoStripChars *list of meta names*</li> <li>PropertyNamesDate *list of meta names*</li> <li>PropertyNamesNumeric *list of meta names*</li> <li>PropertyNamesMaxLength integer *list of meta names*</li> <li>PropertyNamesSortKeyLength integer *list of meta names*</li> <li>ReplaceRules [replace⎪remove⎪prepend⎪append⎪regex]</li> <li>ResultExtFormatName name -x format string</li> <li>SpiderDirectory *path*</li> <li>StoreDescription [XML &lt;tag&gt;⎪HTML &lt;meta&gt;⎪TXT size]</li> <li>&quot;SwishProgParameters *list of parameters*</li> <li>SwishSearchDefaultRule [&lt;AND-WORD&gt;⎪&lt;or-word&gt;]</li> <li>TmpDir *path*</li> <li>TranslateCharacters [*string1 string2*⎪:ascii7:]</li> <li>TruncateDocSize *number of characters*</li> <li>UndefinedMetaTags [error⎪ignore⎪INDEX⎪auto]</li> <li>UndefinedXMLAttributes [DISABLE⎪error⎪ignore⎪index⎪auto]</li> <li>UseStemming [yes⎪NO]</li> <li>UseSoundex [yes⎪NO]</li> <li>UseWords [*list of words*⎪File: path]</li> <li>WordCharacters *string of characters*</li> <li>XMLClassAttributes *list of XML attribute names*</li>
</ul>
<p><b>Directives that Control Swish</b></p>
<p>These configuration directives control the general behavior of Swish-e.</p>
<dl> 
<dt>IncludeConfigFile *path to config file*</dt> 
<dd>This directive can be used to include configuration directives located in another file.  <pre>    IncludeConfigFile /usr/local/swish/conf/site_config.config
    </pre> </dd> 
<dt>IndexReport [0⎪1⎪2⎪3]</dt> 
<dd>This is how detailed you want reporting while indexing. You can specify numbers 0 to 3. 0 is totally silent, 3 is the most verbose. The default is 1. <p>This may be overridden from the command line via the &quot;-v&quot; switch (see SWISH-RUN).</p> </dd> 
<dt>ParserWarnLevel [0⎪1⎪2⎪3]</dt> 
<dd>Sets the error level when using the libxml2 parser for XML and HTML. libxml2 will point out structural errors in your documents.  <pre>    0 = no report
    1 = fatal errors
    2 = errors
    3 = warnings
    </pre> <p>Currently (as of 2.4.4 - early 2005) libxml2 only reports errors at level 2. The default as of 2.4.4 is &quot;2&quot; which should report any errors that might indicate a problem parsing a document.</p> <p>The exception to this is UTF-8 to Latin-1 conversion errors are reported at level 3 (changed from 1 in 2.4.4). Although these errors indicate a problem indexing text, they are only reported at level 3 because they can be very common.</p> <p>It is recommended that you index at ParserWarnLevel 3 when first starting out to see what errors and warnings are reported. Then reduce the level when you understand what documents are causing parsing problems and why.</p> </dd> 
<dt>IndexFile *path*</dt> 
<dd>Index file specifies the location of the generated index file. If not specified, Swish-e will create the file <i>index.swish-e</i> in the current directory.  <pre>    IndexFile /usr/local/swish/site.index
    </pre> </dd> 
<dt>obeyRobotsNoIndex [yes⎪NO]</dt> 
<dd>When enabled, Swish-e will not index any HTML file that contains:  <pre>    &lt;meta name=&quot;robots&quot; content=&quot;noindex&quot;&gt;
    </pre> <p>The default is to ignore these meta tags and index the document. This tag is described at http://www.robotstxt.org/wc/exclusion.html.</p> <p>Note: This feature is only available with the libxml2 HTML parser.</p> <p>Also, if you are using the libxml2 parser (HTML2 and XML2) then you can use the following comments in your documents to prevent indexing:</p>  <pre>       &lt;!-- SwishCommand noindex --&gt;
       &lt;!-- SwishCommand index --&gt;
    </pre> <p>and/or these may be used also:</p>  <pre>       &lt;!-- noindex --&gt;
       &lt;!-- index --&gt;
    </pre> <p>For example, these are very helpful to prevent indexing of common headers, footers, and menus.</p> </dd>
</dl>
<p><b>NOTE</b>: This following items are currently not available. These items require Swish-e to parse the configuration file while searching.</p>
<dl> 
<dt>EnableAltSearchSyntax [yes⎪NO]</dt> 
<dd><b>NOTE</b>: This following item is currently not available. <p>Enable alternate search syntax. Allows the usage of a basic &quot;Altavista(c)&quot;, &quot;Lycos(c)&quot;, etc. like search syntax. This means a search query can contain &quot;+&quot; and &quot;-&quot; as syntax parameter.</p> <p>Example:</p>  <pre>    swish-e -w &quot;+word1 +word2 -word3  word4 word5&quot;
    &quot;+&quot;  = following word has to be in all found documents
    &quot;-&quot;  = following word may not be in any document found
    &quot; &quot;  = following word will be searched in documents
    </pre> </dd> 
<dt>SwishSearhOperators &lt;and-word&gt; &lt;or-word&gt; &lt;not-word&gt;</dt> 
<dd><b>NOTE</b>: This following item is currently not available. <p>Using this config directive you can change the boolean search operators of Swish-e, e.g. to adapt these to your language. The default is: AND OR NOT</p> <p>Example (german):</p>  <pre>    SwishSearchOperators   UND  ODER  NICHT
    </pre> </dd> 
<dt>SwishSearchDefaultRule [&lt;AND-WORD&gt;⎪&lt;or-word&gt;]</dt> 
<dd><b>NOTE</b>: This following item is currently not available. <p>&quot;SwishSearchDefaultRule&quot; defines the default Boolean operator to use if none is specified between words or phrases. The default is &quot;AND&quot;.</p> <p>The word you specify must match one of the available &quot;SwishSearchOperators&quot;.</p> <p>Example:</p>  <pre>    SwishSearchOperators   UND  ODER  NICHT
    # Make it act like a web search engine
    SwishSearchDefaultRule ODER
    </pre> </dd> 
<dt>ResultExtFormatName name -x format string</dt> 
<dd><b>NOTE</b>: This following item is currently not available. <p>The output of Swish-e can be defined by specifying a format string with the &quot;-x&quot; command line argument. Using &quot;ResultExtFormatName&quot; you can assign a predefined format string to a name.</p> <p>Examples:</p>  <pre>    ResultExtFormatName  moreinfo   &quot;%c⎪%r⎪%t⎪%p⎪&lt;author&gt;⎪&lt;publishyear&gt;\n&quot;
    </pre> <p>Then when searching you can specify the format string's name</p>  <pre>    swish-e   ...  -x moreinfo  ...
    </pre> <p>See the &quot;-x&quot; switch in SWISH-RUN for more information about output formats.</p> </dd>
</dl>
<p><b>Administrative Headers Directives</b></p>
<p>Swish-e stores configuration information in the header of the index file. This information can be retrieved while searching or by functions in the Swish-e C library. There are a number of fields available for your own use. None of these fields are required:</p>
<dl> 
<dt>IndexName *text*</dt> 
 
<dt>IndexDescription *text*</dt> 
 
<dt>IndexPointer *text*</dt> 
 
<dt>IndexAdmin *text*</dt> 
<dd>These variables specify information that goes into index files to help users and administrators. IndexName should be the name of your index, like a book title. IndexDescription is a short description of the index or a URL pointing to a more full description. IndexPointer should be a pointer to the original information, most likely a URL. IndexAdmin should be the name of the index maintainer and can include name and email information. These values should not be more than 70 or so characters and should be contained in quotes. Note that the automatically generated date in index files is in D/M/Y and 24-hour format. <p>Examples:</p>  <pre>    IndexName &quot;Linux Documentation&quot;
    IndexDescription &quot;This is an index of /usr/doc on our Linux machine.&quot; 
    IndexPointer http://localhost/swish/linux/index.html
    IndexAdmin webmaster
    </pre> </dd>
</dl>
<p><b>Document Source Directives</b></p>
<p>These directives control <i>what</i> documents are indexed and <i>how</i> they are accessed. See also Directives for the File Access method only and Directives for the HTTP Access Method Only for directives that are specific to those access methods.</p>
<dl> 
<dt>IndexDir [directories or files⎪URL⎪external program]</dt> 
<dd>IndexDir defines the source of the documents for Swish-e. Swish-e currently supports three file access methods: <b>File system</b>, <b>HTTP</b> (also called <b>spidering</b>), and <b>prog</b> for reading files from an external program. <p>The &quot;-S&quot; command line argument is used to select the file access method.</p>  <pre>    swish-e -c swish.config -S fs    - file system
    swish-e -c swish.config -S http  - internal http spider
    swish-e -c swish.config -S prog  - external program of any type
    </pre> <p>For the <b>fs</b> method of access <b>IndexDir</b> is a space-separated list of files and directories to index. Use a forward slash as the path separator in MS Windows.</p> <p>For the <b>http</b> method the <b>IndexDir</b> setting is a list of space-separated URLs.</p> <p>For the <b>prog</b> method the <b>IndexDir</b> setting is a list of space-separated programs to run (which generate documents for swish to index).</p> <p>You may specify more than one <b>IndexDir</b> directive.</p> <p>Any sub-directories of any listed directory will also be indexed.</p> <p>Note: While <i>processing</i> directories, Swish-e will ignore any files or directories that begin with a dot (&quot;.&quot;). You may index files or directories that begin with a dot by specifying their name with &quot;IndexDir&quot; or &quot;-i&quot;.</p> <p>Examples:</p>  <pre>    # Index this directory an any subdirectories
    IndexDir /usr/local/home/http
    </pre>  <pre>    # Index the docs directory in current directory
    IndexDir ./docs
    </pre>  <pre>    # Index these files in the current directory
    IndexDir ./index.html ./page1.html ./page2.html
    # and index this directory, too
    IndexDir ../public_html
    </pre> <p>For the <b>HTTP</b> method of access specify the URL's from which you want the spidering to begin.</p> <p>Example:</p>  <pre>    IndexDir http://www.my-site.com/index.html
    IndexDir http://localhost/index.html
    </pre> <p>Obviously, using the <b>HTTP</b> method to index is <b>much</b> slower than indexing local files. Be well aware that some sites do not appreciate spidering and may block your IP address. You may wish to contact the remote site before spidering their web site. More information about spidering can be found in Directives for the HTTP Access Method Only below.</p> <p>For the prog method of access <b>IndexDir</b> specifies the path to the program(s) to execute. The external program must correctly format the documents being passed back to Swish-e. Examples of external programs are provided in the <i>prog-bin</i> directory.</p>  <pre>    IndexDir ./myprogram.pl
    </pre> <p>See prog for details.</p> <p>Note: Not all directives work with all methods.</p> </dd> 
<dt>NoContents *list of file suffixes*</dt> 
<dd>Files with these suffixes will <b>not</b> have their contents indexed, but will have their path name (file name) indexed instead. <p>If the file's type is HTML or HTML2 (as set by &quot;IndexContents&quot; or &quot;DefaultContents&quot;) then the file will be parsed for a HTML title and that title will be indexed. Note that you must set the file's type with &quot;IndexContents&quot; or &quot;DefaultContents&quot;: &quot;.html&quot; and &quot;.htm&quot; are NOT type HTML by default. For example:</p>  <pre>   IndexContents HTML* .htm .html
    </pre> <p>If a title is found, it will still be checked for &quot;FileRules title&quot;, and the file will be skipped if a match is found. See &quot;FileRules&quot;.</p> <p>If the file's type is not HTML, or it is HTML and no title is found, then the file's path will be indexed.</p> <p>For example, this will allow searching by image file name.</p>  <pre>    NoContents .gif .xbm .au .mov .mpg .pdf .ps
    </pre> <p>Note: Using this directive will <b>not</b> cause files with those suffixes to be indexed. That is, if you use &quot;IndexOnly&quot; to limit the types of files that are indexed, then you must specify in &quot;IndexOnly&quot; the same suffixes listed in &quot;NoContents&quot;.</p> <p>This does <b>not</b> work:</p>  <pre>    # Wrong!
    IndexOnly .htm .html
    NoContents .gif .xbm .au .mov .mpg .pdf .ps
    </pre> <p>A &quot;-S prog&quot; program may set the &quot;No-Contents:&quot; header to enable this feature for a specific document (although it would be smarter for the &quot;-S prog&quot; program to simply only send the pathname or title to be indexed.</p> </dd> 
<dt>ReplaceRules [replace⎪remove⎪prepend⎪append⎪regex]</dt> 
<dd>ReplaceRules allows you to make changes to file pathnames before they're indexed. These changed file names or URLs will be returned in search results. <p>For example, you may index your files locally (with the File system indexing method), yet return a URL in search results. This directive can be used to map the file names to their respective URLs on your web server.</p> <p>There are five operations you can specify: <b>replace</b>, <b>append</b>, <b>remove</b>, <b>prepend</b>, and <b>regex</b> They will parse the pathname in the order you've typed these commands.</p> <p>This directive uses C library regex.h regular expressions.</p>  <pre>   replace &quot;the string you want replaced&quot; &quot;what to change it to&quot;
   remove &quot;a string to remove&quot;   
   prepend &quot;a string to add before the result&quot;
   append &quot;a string to add after the result&quot;
   regex  &quot;/search string/replace string/options&quot;
    </pre> <p>Remember, quotes are needed if an expression contains white space, and backslashes have special meaning.</p> <p>Regex is an Extended Regular Expression. The first character found is the delimiter (but it's not smart enough to use matched chars such as [], (), and {}).</p> <p>The <b>replace</b> string may use substitution variables:</p>  <pre>    $0      the entire matched (sub)string
    $1-$9   returns patterns captured in &quot;(&quot; &quot;)&quot; pairs
    $`      the string before the matched pattern
    $'      the string after the matched pattern
    </pre> <p>The <b>options</b> change the behavior of expression:</p>  <pre>    i       ignore the case when matching
    g       repeat the substitution for the entire pattern
    </pre> <p>Examples:</p>  <pre>    ReplaceRules replace testdir/ anotherdir/
    ReplaceRules replace [a-z_0-9]*_m.*\.html index.html
    </pre>  <pre>    ReplaceRules remove testdir/
    </pre>  <pre>    ReplaceRules prepend http://localhost/
    ReplaceRules append .html
    </pre>  <pre>    ReplaceRules regex  !^/web/(.+)/!http://$1.domain.com/!
    replaces a file path:
        /web/search/foo/index.html
    with
        http://search.domain.com/foo/index.html
    </pre>  <pre>    ReplaceRules regex  #^#http://localhost/www#
    ReplaceRules prepend http://localhost/www  (same thing)
    </pre>  <pre>    # Remove all extensions from C source files
    ReplaceRules remove .c     # ERROR! That &quot;.&quot; is *any char*
    ReplaceRules remove \.c    # much better...
    </pre>  <pre>    ReplaceRules remove &quot;\\.c&quot; # if in quotes you need double-backslash!  
    ReplaceRules remove &quot;\.c&quot;  # ERROR! &quot;\.&quot; -&gt; &quot;.&quot; and is *any char*
    </pre> </dd> 
<dt>IndexContents [TXT⎪HTML⎪XML⎪TXT2⎪HTML2⎪XML2⎪TXT*⎪HTML*⎪XML*] *file extensions*</dt> 
<dd>The &quot;IndexContents&quot; directive assigns one of Swish-e's document parsers to a document, based on the its extension. Swish-e currently knows how to parse TXT, HTML, and XML documents. <p>The XML2, HTML2, and TXT2 parsers are currently only available when Swish-e is configured to use libxml2.</p> <p>You may use XML*, HTML*, and TXT* to select the parser automatically. If libxml2 is installed then it will be used to parse the content. Otherwise, Swish-e's internal parsers will be used.</p> <p>Documents that are not assigned a parser with &quot;IndexContents&quot; will, by default, use the HTML2 parser if libxml2 is installed, otherwise will use Swish-e's internal HTML parser. The &quot;DefaultContents&quot; directive may be used to assign a parser to documents that do not match a file extension defined with the &quot;IndexContents&quot; directive.</p> <p>Example:</p>  <pre>    IndexContents HTML* .htm .html .shtml
    IndexContents TXT*  .txt .log .text
    IndexContents XML*  .xml
    </pre> <p>HTML* is the default type for all files, unless otherwise specified (and this default can be changed by the <b>DefaultContents</b> directive. Swish-e parses titles from HTML files, if available, and keeps track of the context of the text for context searching (see &quot;-t&quot; in SWISH-RUN).</p> <p>If using filters (with the &quot;FileFilter&quot; directive) to convert documents you should include those extensions, too. For example, if using a filter to convert .pdf to .html, you need to tell Swish-e that .pdf should be indexed by the internal HTML parser:</p>  <pre>    FileFilter  .pdf   pdf2html
    IndexContent  HTML  .pdf
    </pre> <p>See also Document Filter Directives.</p> <p><b>Note:</b> Some of this may be changed in the future to use content-types instead of file extensions. See SWISH-3.0</p> </dd> 
<dt>DefaultContents [TXT⎪HTML⎪XML⎪TXT2⎪HTML2⎪XML2⎪TXT*⎪HTML*⎪XML*]</dt> 
<dd>This sets the default parser for documents that are not specified in <b>IndexContents</b>. If not specified the default is HTML. <p>The XML2, HTML2, and TXT2 parsers are currently only available when Swish-e is configured to use libxml2.</p> <p>You may use XML*, HTML*, and TXT* to select the parser automatically. If libxml2 is installed then it will be used to parse the content. Otherwise, Swish-e's internal parsers will be used.</p> <p>Example:</p>  <pre>    DefaultContents HTML
    </pre> <p>The &quot;DefaultContents&quot; directive <i>should</i> be used when spidering, as HTML files may be returned without a file extension (such as when requesting a directory and the default index.html is returned).</p> </dd> 
<dt>FileInfoCompression [yes⎪NO]</dt> 
<dd>** This directive is currently not supported ** <p>Setting <b>FileInfoCompression</b> to &quot;yes&quot; will compress the index file to save disk space. This may result in longer indexing times. The default is &quot;no&quot;.</p> <p>Also see the &quot;-e&quot; switch in SWISH-RUN for saving RAM during indexing.</p> </dd>
</dl>
<p><b>Document Contents Directives</b></p>
<p>These directives control what information is extracted from your source documents, and how that information is made available during searching.</p>
<dl> 
<dt>ConvertHTMLEntities [YES⎪no]</dt> 
<dd>ASCII <i>entities</i> can be converted automatically while indexing documents of type HTML (not for HTML2). For performance reasons you may wish to set this to &quot;no&quot; if your documents do not contain HTML entities. The default is &quot;yes&quot;. <p>If &quot;ConvertHTMLEntities&quot; is set &quot;no&quot; the entities will be indexed without conversion.</p> <p><b>NOTE:</b> Entities within XML files and files parsed with libxml2 (HTML2) are converted regardless of this setting.</p> </dd> 
<dt>MetaNames *list of names*</dt> 
<dd>META names are a way to define &quot;fields&quot; in your XML and HTML documents. You can use the META names in your queries to limit the search to just the words contained in that META name of your document. For example, you might have a META tagged field in your documents called &quot;subjects&quot; and then you can search your documents for the word &quot;foo&quot; but only return documents where &quot;foo&quot; is within the &quot;subjects&quot; META tag.  <pre>    swish-e -w subjects=foo
    </pre> <p>(See also the &quot;-t&quot; switch in SWISH-RUN for information about <i>context</i> searching in HTML documents.)</p> <p>The <b>MetaNames</b> directive is a space separated list. For example:</p>  <pre>    MetaNames meta1 meta2 keywords subjects
    </pre> <p>You may also use &quot;UndefinedMetaTags&quot; to specify automatic extraction of meta names from your HTML and XML documents, and also to ignore indexing content of meta tags.</p> <p>META tags can have two formats in your <b>HTML</b> source documents:</p>  <pre>    &lt;META NAME=&quot;meta1&quot; CONTENT=&quot;some content&quot;&gt;
    </pre> <p>and (if using the HTML2/libxml2 parser)</p>  <pre>    &lt;meta1&gt;
        some content
    &lt;/meta1&gt;
    </pre> <p>But this second version is invalid HTML, and will generate a warning if ParserWarningLevel is set (libxml2 only).</p> <p>And in <b>XML</b> documents, use the format:</p>  <pre>    &lt;meta1&gt;
        Some Content
    &lt;/meta1&gt;
    </pre> <p>Then you can limit your search to just META <b>meta1</b> like this:</p>  <pre>    swish-e -w 'meta1=(apples or oranges)'
    </pre> <p>You may nest the XML and the start/end tag versions:</p>  <pre>    &lt;keywords&gt;
        &lt;tag1&gt;
            some content
        &lt;/tag1&gt;
        &lt;tag2&gt;
            some other content
        &lt;/tag2&gt;
    &lt;keywords&gt;
    </pre> <p>Then you can search in both tag2 and tag2 with:</p>  <pre>    swish-e -w 'keywords=(query words)'
    </pre> <p>Swish-e indexes all text as some metaname. The default is &quot;swishdefault&quot;, so these two queries are the same:</p>  <pre>    swish-e -w foo
    swish-e -w swishdefault=foo
    </pre> <p>When indexing HTML Swish-e indexes the HTML title as default text, so when searching Swish-e will find matches in both the HTML body and the HTML title. Swish also, by default, indexes content of meta tags. So:</p>  <pre>    swish-e -w foo
    </pre> <p>will find &quot;foo&quot; in the body, the title, or any meta tags.</p> <p>Currently, there's no way to prevent Swish-e from indexing the title contents along with the body contents, but see &quot;UndefinedMetaTags&quot; for how to control the indexing of meta tags.</p> <p>If you would like to search just the title text, you may use:</p>  <pre>    MetaNames swishtitle
    </pre> <p>This will index the title text separately under the built-in swish internal meta name &quot;swishtitle&quot;. You may then search like</p>  <pre>    swish-e -w foo  -- search for &quot;foo&quot; in title, body (and undefined meta tags)
    swish-e -w swishtitle=foo -- search for &quot;foo&quot; in title only
    </pre> <p>In addition to swishtitle, you can limit searches to documents' path with:</p>  <pre>   MetaNames swishdocpath
    </pre> <p>Then to search for &quot;foo&quot; but also limit searches to documents that include &quot;manual&quot; or &quot;tutorial&quot; in their path:</p>  <pre>   swish-e -w foo swishdocpath=(manual or tutorial)
    </pre> <p>See also &quot;ExtractPath&quot;.</p> </dd> 
<dt>MetaNameAlias *meta name* *list of aliases*</dt> 
<dd>MetaNameAlias assigns aliases for a meta name. For example, if your documents contain meta tags &quot;description&quot;, &quot;summary&quot;, and &quot;overview&quot; that all give a summary of your documents you could do this:  <pre>    MetaNames summary
    MetaNameAlias summary description overview
    </pre> <p>Then all three tags will get indexed as meta tag &quot;summary&quot;. You can then search all the fields as:</p>  <pre>    -w summary=foo
    </pre> <p>The Alias work at search time, too. So these will also limit the search to the &quot;summary&quot; meta name.</p>  <pre>    -w description=foo
    -w overview=foo
    </pre> </dd> 
<dt>MetaNamesRank integer *list of meta names*</dt> 
<dd>You can assign a bias to metanames that will affect how ranking is calculated. The range of values is from -10 to +10, with zero being no bias.  <pre>    MetaNamesRank 4 subject
    MetaNamesRank 3 swishdefault
    MetaNamesRank 2 author publisher
    MetaNamesRank -5 wrongwords
    </pre> <p>This feature is still considered experimental. If you use it, please send feedback to the discussion list.</p> </dd> 
<dt>HTMLLinksMetaName *metaname*</dt> 
<dd>Allows indexing of HTML links. Normally, HTML links (href tags) are not indexed by Swish-e. This directive defines a metaname, and links will be indexed under this meta name. <p>Example:</p>  <pre>    HTMLLinksMetaName links
    </pre> <p>Now, to limit searches to files with a link to &quot;home.html&quot; do this:</p>  <pre>    -w links='&quot;home.html&quot;'
    </pre> <p>The double quotes force a phrase search.</p> <p>To make Swish-e index links as normal text, you may use:</p>  <pre>    HTMLLinksMetaName swishdefault
    </pre> <p>This feature is only available with the libxml2 HTML parser.</p> </dd> 
<dt>ImageLinksMetaName *metaname*</dt> 
<dd>Allows indexing of image links under a metaname. Normally, image URLs are not indexed. <p>Example:</p>  <pre>    ImagesLinksMetaName images
    </pre> <p>Now, if you would like to find pages that include a nice image of a beach:</p>  <pre>    -w images='beach'
    </pre> <p>To make Swish-e index links as normal text, you may use:</p>  <pre>    ImageLinksMetaName swishdefault
    </pre> <p>This feature is only available with the libxml2 HTML parser.</p> </dd> 
<dt>IndexAltTagMetaName *tagname*⎪as-text</dt> 
<dd>Allows indexing of images &lt;IMG&gt; ALT tag text. Specify either a tag name which will be used as a metaname, or the special text &quot;as-text&quot; which says to index the ALT text as if it were plain text at the current location. <p>For example, by specifying a tag name:</p>  <pre>   IndexAltTagMetaName bar
    </pre> <p>would make this markup:</p>  <pre>    &lt;foo&gt;
        &lt;img src=&quot;/someimage.png&quot; alt=&quot;Alt text here&quot;&gt;
    &lt;/foo&gt;
    </pre> <p>appear like</p>  <pre>    &lt;foo&gt;
        &lt;bar&gt;Alt text here&lt;/bar&gt;
    &lt;/foo&gt;
    </pre> <p>Then the normal rules (&quot;MetaNames&quot; and &quot;PropertyNames&quot;) apply to how that text is indexed.</p> <p>If you use the special tag &quot;as-text&quot; then</p>  <pre>    &lt;foo&gt;
        &lt;img src=&quot;/someimage.png&quot; alt=&quot;Alt text here&quot;&gt;
    &lt;/foo&gt;
    </pre> <p>simply becomes</p>  <pre>    &lt;foo&gt;
        Alt text here
    &lt;/foo&gt;
    </pre> <p>This feature is only available when using the libxml2 parser (HTML2 and XML2).</p> </dd> 
<dt>AbsoluteLinks [yes⎪NO]</dt> 
<dd>If this is set true then Swish-e will attempt to convert relative URIs extracted from HTML documents for use with &quot;HTMLLinksMetaName&quot; and &quot;ImageLinksMetaName&quot; into absolute URIs. Swish-e will use any &lt;BASE&gt; tag found in the document, otherwise it will use the file's pathname. The pathname used will be the pathname *after* &quot;ReplaceRules&quot; has been applied to the document's pathname. <p>For example, say you wish to index image links under the metaname &quot;images&quot;.</p>  <pre>    ImageLinksMetaName images
    </pre> <p>If an image is located in http://localhost/vacations/france/index.html and &quot;AbsoluteLinks&quot; is set to no, then a image within that document:</p>  <pre>     &lt;img src=&quot;beach.jpeg&quot;&gt;
    </pre> <p>will only index &quot;beach.jpeg&quot;.</p> <p>But, if you want more detail when searching, you can enable &quot;AbsoluteLinks&quot; and Swish-e will index &quot;http://localhost/vacations/france/beach.jpeg&quot;. You can then look for images of beaches, but only in France:</p>  <pre>    -w images=(beach and france)
    </pre> <p>This also means you can search for any images within France:</p>  <pre>    -w images=(france)
    </pre> <p>This feature is only available with the libxml2 HTML parser.</p> </dd> 
<dt>UndefinedMetaTags [error⎪ignore⎪INDEX⎪auto]</dt> 
<dd>This directive defines the behavior of Swish-e during indexing when a meta name is found but is <b>not</b> listed in <b>MetaNames</b>. There are four choices:</dd>
</dl> <dl> 
<dt>error</dt> 
<dd>If a meta name is found that is not listed in <b>MetaNames</b> then indexing will be halted and an error reported.</dd> 
<dt>ignore</dt> 
<dd>The contents of the meta tag are ignored and <b>not</b> indexed unless a metaname has been defined with the &quot;MetaNames&quot; directive.</dd> 
<dt>index</dt> 
<dd>The contents of the meta tag are indexed, but placed in the main index unless there's an enclosing metatag already in force. This is the default.</dd> 
<dt>auto</dt> 
<dd>This method create meta tags automatically for HTML meta names and XML elements. Using this is the same as specifying all the meta names explicitly in a <b>MetaNames</b> directive.</dd>
</dl> 
<dl> 
<dt>UndefinedXMLAttributes [DISABLE⎪error⎪ignore⎪index⎪auto]</dt> 
<dd>This is similar to &quot;UndefinedMetaTags&quot;, but only applies to XML documents (parsed with libxml2). This allows indexing of attribute content, and provides a way to index the content under a metaname. For example, &quot;UndefinedXMLAttributes&quot; can make  <pre>    &lt;person age=&quot;23&quot;&gt;
          John Doe
    &lt;/person&gt;
    </pre> <p>look like the following to swish:</p>  <pre>    &lt;person&gt;
        &lt;person.age&gt;
            23
        &lt;/person.age&gt;
        John Doe
    &lt;/person&gt;
    </pre> <p>What happens to the text &quot;23&quot; will depend on the setting of &quot;UndefinedXMLAttributes&quot;:</p> </dd>
</dl> <dl> 
<dt>disable</dt> 
<dd>XML attributes are not parsed and not indexed. This is the default.</dd> 
<dt>error</dt> 
<dd>If the concatenated meta name (e.g. person.age) is not listed in <b>MetaNames</b> then indexing will be halted and an error reported.</dd> 
<dt>ignore</dt> 
<dd>The contents of the meta tag are ignored and <b>not</b> indexed unless a metaname has been defined with the &quot;MetaNames&quot; directive.</dd> 
<dt>index</dt> 
<dd>The contents of the meta tag are indexed, but placed in the main index unless there's an enclosing metatag already in force.</dd> 
<dt>auto</dt> 
<dd>This method will create meta tags from the combined element and attributes (and XML Class name) This options should be used with caution as it can generate a lot of metaname entries. <p>See also the example below &quot;XMLClassAttribues&quot;.</p> </dd>
</dl> 
<dl> 
<dt>XMLClassAttributes *list of XML attribute names*</dt> 
<dd>Combines an XML class name with the element name to make up a metaname. For example:  <pre>    XMLClassAttributes class
    </pre>  <pre>    &lt;person class=&quot;first&quot;&gt;
        John
    &lt;/person&gt;
    &lt;person class=&quot;last&quot;&gt;
        Doe
    &lt;/person&gt;
    </pre> <p>Will appear to Swish-e as:</p>  <pre>    &lt;person&gt;
        &lt;person.first&gt;
        John
        &lt;/person.first&gt;
    &lt;/person&gt;
    &lt;person&gt;
        &lt;person.last&gt;
        Doe
        &lt;/person.last&gt;
    &lt;/person&gt;
    </pre> <p>How the data is indexed depends on &quot;MetaNames&quot; and &quot;UndefinedMetaTags&quot;.</p> <p>Here's an example using the following configuration which combines the two directives &quot;XMLClassAttributes&quot; and &quot;UndefinedXMLAttributes&quot;.</p>  <pre>    XMLClassAttributes class
    UndefinedMetaTags auto
    UndefinedXMLAttributes auto
    IndexContents XML2 .xml
    </pre> <p>The source XML file looks like:</p>  <pre>    &lt;xml&gt; &lt;person class=&quot;student&quot; phone=&quot;555-1212&quot; age=&quot;102&quot;&gt; John &lt;/person&gt;
    &lt;person greeting=&quot;howdy&quot;&gt;Bill&lt;/person&gt; &lt;/xml&gt;
    </pre> <p>Swish-e parses as:</p>  <pre>    ./swish-e -c 2 -i 1.xml -T parsed_tags  parsed_text  -v 0
    Indexing Data Source: &quot;File-System&quot;
    </pre>  <pre>    &lt;xml&gt; (MetaName)
    </pre>  <pre>        &lt;person&gt; (MetaName)
            &lt;person.student&gt; (MetaName)
                &lt;person.student.phone&gt; (MetaName)
                    555-1212
                &lt;/person.student.phone&gt; 
                &lt;person.student.age&gt; (MetaName)
                    102
                &lt;/person.student.age&gt; 
                John
        &lt;/person&gt;
    </pre>  <pre>        &lt;person&gt; (MetaName)
            &lt;person.greeting&gt; (MetaName)
                howdy
            &lt;/person.greeting&gt; 
            Bill
        &lt;/person&gt;
    </pre>  <pre>    &lt;/xml&gt; 
    Indexing done!
    </pre> <p>One thing to note is that the first &lt;person&gt; block finds a class name &quot;student&quot; so all metanames that are created from attributes use the combined name &quot;person.student&quot;. The second &lt;person&gt; block doesn't contain a &quot;class&quot; so, the attribute name is combined directly with the element name (e.g. &quot;person.greeting&quot;).</p> </dd> 
<dt>ExtractPath *metaname* [replace⎪remove⎪prepend⎪append⎪regex]</dt> 
<dd>This directive can be used to index extracted parts of a document's path. A common use would be to limit searches to specific areas of your file tree. <p>The extracted string will be indexed under the specified meta name.</p> <p>See &quot;ReplaceRules&quot; for a description of the various pattern replacement methods, but you will use the <i>regex</i> method.</p> <p>For example, say your file system (or web tree) was organized into departments:</p>  <pre>    /web/sales/foo...
    /web/parts/foo...
    /web/accounting/foo...
    </pre> <p>And you wanted a way to limit searches to just documents under &quot;sales&quot;.</p>  <pre>    ExtractPath department regex !^/web/([^/]+)/.*$!$1!
    </pre> <p>Which says, extract out the department name (as substring $1) and index it as meta name &quot;department&quot;. Then to limit a search to the sales department:</p>  <pre>    swish-e -w foo AND department=sales
    </pre> <p>Note that the &quot;regex&quot; method uses a substitution pattern, so to index only a sub-string match the <i>entire</i> document path in the regular expression, as shown above. Otherwise any part that is not matched will end up in the substitution pattern.</p> <p>See the &quot;ExtractPathDefault&quot; option for a way to set a value if not patterns match.</p> <p>Although unlikely, you may use more than one &quot;ExtractPath&quot; directive. More than one directive of the <i>same</i> meta name will operate successively (in order listed in the configuration file) on the path. This allows you to use regular expressions on the results of the previous pattern substitution (as if piping the output from one expression to the patter of the next).</p>  <pre>    ExtractPath foo regex !^(...).+$!$1!
    ExtractPath foo regex !^.+(.)$!$1!
    </pre> <p>So, the third letter is indexed as meta name &quot;foo&quot; if both patterns match.</p>  <pre>    ExtractPath foo regex !^X(...).+$!$1!
    ExtractPath foo regex !^.+(.)$!$1!
    </pre> <p>Now (not the &quot;X&quot;), if the first pattern doesn't match, the last character of the path name is indexed. You must be clear on this behavior if you are using more than one &quot;ExtractPath&quot; directive with the same metaname.</p> <p>The document path operated on is the real path swish used to access the document. That is, the &quot;ReplaceRules&quot; directive has no effect on the path used with &quot;ExtractPath&quot;.</p> <p>The full path is used for each meta name if more than one &quot;ExtractPath&quot; directive is used. That is, changes to the path used in &quot;ExtractPath foo&quot; do not affect the path used by &quot;ExtractPath bar&quot;.</p> </dd> 
<dt>ExtractPathDefault *metaname* default_value</dt> 
<dd>This can be used with &quot;ExtractPath&quot; to set a default string to index under the given metaname if none of the &quot;ExtractPath&quot; patterns match. <p>For example, say your want to index each document with a metaname &quot;department&quot; based on the following path examples:</p>  <pre>    /web/sales/foo...
    /web/parts/foo...
    /web/accounting/foo...
    </pre> <p>But you are also indexing documents that do not follow that pattern and you want to search those separately, too.</p>  <pre>    ExtractPath department regex !^/web/([^/]+)/.*$!$1!
    ExtractPathDefault department other
    </pre> <p>Now, you may search like this:</p>  <pre>    -w foo department=(sales)      - limit searches to the sales documents
    -w foo department=(parts)      - limit searches to the parts documents
    -w foo department=(accounting) - limit searches to the accounting documents
    -w foo department=(other)      - everything but sales, parts, and accounting.
    </pre> <p>This basically is a shortcut for:</p>  <pre>    -w foo not department=(sales or parts or accounting)
    </pre> <p>but you don't need to keep track of what was extracted.</p> </dd> 
<dt>PropertyNames *list of meta names*</dt> 
 
<dt>PropertyNamesCompareCase *list of meta names*</dt> 
 
<dt>PropertyNamesIgnoreCase *list of meta names*</dt> 
<dd>Swish-e allows you to specify certain META tags that can be used as <b>document</b> <b>properties</b>. The contents of any META tag that has been identified as a document property can be returned as part of the search results along with the rank, file name, title, and document size (see the &quot;-p&quot; and &quot;-x&quot; switches in SWISH-RUN). <p>Properties are useful for returning additional data from documents in search results -- this saves the effort of reading and parsing the source files while reading Swish-e search results, and is especially useful when the source documents are no longer available or slow to access (e.g. over http).</p> <p>Another feature of properties is that Swish-e can use the PropertyNames for sorting the search results (see the &quot;-s&quot; switch).</p>  <pre>    PropertyNames author subjects
    </pre> <p>Two variations are available. &quot;PropertyNamesCompareCase&quot; and &quot;PropertyNamesIgnoreCase&quot;. These tell Swish-e to either ignore or compare case when sorting results. The default for &quot;PropertyNames&quot; is to ignore the case.</p>  <pre>    PropertyNamesIgnoreCase subject
    PropertyNamesCompareCase keyword
    </pre> <p>The defaults for &quot;internal&quot; properties are:</p>  <pre>    swishtitle          --  ignore the case
    swishdocpath        --  compare case
    swishdescription    --  compare case
    </pre> <p>These can be overridden with &quot;PropertyNamesCompareCase&quot; and &quot;PropertyNamesIgnoreCase&quot;.</p>  <pre>    PropertyNamesCompareCase swishtitle
    </pre> <p>Use of PropertyNames will increase the size of your index files, sometimes significantly. Properties will be compressed if Swish-e is compiled with zlib as described in the INSTALL manual page.</p> <p>If Swish-e finds more than one property of the same name in a document the property's contents will be concatinated for strings, and a warning issues for numeric (or date) properties.</p> </dd> 
<dt>PropertyNamesNoStripChars</dt> 
<dd>PropertyNamesNoStripChars specifies that the listed properties should not have strings of low ASCII characters replaced with a space character. Properties will be stored as found in the document. <p>When printing properties with the swish-e binary newlines are replaced with a space character. Use the swish-e library (or SWISH::API perl module) to fetch properties without newlines replaced.</p> </dd> 
<dt>PropertyNamesNumeric</dt> 
<dd>This directive is similar to &quot;PropertyNames&quot;, but it flags the property as being a string of digits (integer value) that will be stored as binary data instead of a string. This allows sorting with &quot;-s&quot; and limiting with &quot;-L&quot; to sort and limit the property correctly. <p>Swish-e uses <a href="/docs/linux/man/3-strtoul/">strtoul</a>(3) to convert the string into an unsigned long integer. Therefore, only positive integers can be stored.</p> <p>Future versions of Swish-e may be able to store different property types (such as negative integers and real numbers). This directive may change in future releases of Swish.</p> </dd> 
<dt>PropertyNamesDate</dt> 
<dd>This directive is exactly like &quot;PropertyNamesNumeric&quot;, but it also flags the number as a machine timestamp (seconds since Epoch), and will print a formatted date when returning this property. See &quot;-x&quot; in SWISH-RUN. <p>Swish-e will not parse dates when indexing; you must use a timestamp.</p> </dd> 
<dt>PropertyNameAlias *property name* *list of aliases*</dt> 
<dd>This allows aliases for a property name. For example, if you are indexing HTML files, plus XML files that are written in English, German, and Spanish and thus use the tags &quot;title&quot;, &quot;titel&quot;, and &quot;título&quot; you can use:  <pre>    PropertyNameAlias swishtitle title titel título titulo
    </pre> <p>Note that &quot;swishtitle&quot; is the built-in property used to store the title of a document, and therefore you do not need to specify it as a PropertyName before use.</p> </dd> 
<dt>PropertyNamesMaxLength integer *list of meta names*</dt> 
<dd>This option will set the max length of the text stored in a property. You must specify a number between 0 and the max integer size on your platform, and a list of properties. The properties specified must not be aliases. <p>If any of the property names do not exist they will be created (e.g. you do not need to define the property with PropertyNames first).</p> <p>In general, this feature will only be useful when parsing HTML or XML with the libxml2 parser.</p> <p>For example:</p>  <pre>    PropertyNamesMaxLength 1000 swishdescription
    PropertyNameAlias swishdescription body
    </pre> <p>Is somewhat like</p>  <pre>    StoreDescription HTML &lt;body&gt; 1000
    StoreDescription XML &lt;body&gt; 1000
    StoreDescription HTML2 &lt;body&gt; 1000
    StoreDescription XML2 &lt;body&gt; 1000
    </pre> <p>but StoreDescription allows setting the tag for each parser type.</p>  <pre>    PropertyNamesMaxLength 1000 headings
    PropertyNameAlias headings h1 h2 h3 h4
    </pre> <p>collects all the heading text into a single property called &quot;headings&quot;, not to exceed 1000 characters.</p> </dd> 
<dt>PropertyNamesSortKeyLength integer *list of meta names*</dt> 
<dd>Sets the length of the string used when sorting. The default is 100 characters. The -T metanames debugging option will list the current values for an index. <p>This setting is used when sorting during indexing, and perhaps when sorting while searching. It also effects the order when limiting to a range of values with the -L option.</p> </dd> 
<dt>PreSortedIndex *list of property names*</dt> 
<dd>By default Swish-e generates presorted tables while indexing for each property name. This allows faster sorting when generating results. On large document collections this presorting may add to the indexing time, and also adds to the total size of the index. This directive can be used to customize exactly which properties will be presorted. <p>If &quot;PreSortedIndex&quot; it is <i>not</i> present in the config file (default action), all the properties will be presorted at indexing time. If it is present without any parameter, no properties will be presorted. Otherwise, only the property names specified will be presorted.</p> <p>For example, if you only wish to sort results by a property called &quot;title&quot;:</p>  <pre>    PropertyNames title age time
    PreSortedIndex  title
    </pre> </dd> 
<dt>StoreDescription [XML &lt;tag&gt; size⎪HTML &lt;meta&gt; size⎪TXT size]</dt> 
<dd><b>StoreDescription</b> allows you to store a document description in the index file. This description can be returned in your search results when the &quot;-x&quot; switch is used to include the <i>swishdescription</i> for extended results, or by using &quot;-p swishdescription&quot;. <p>The document type (XML, HTML and TXT) must match the document type currently being indexed as set by &quot;IndexContents&quot; or &quot;DefaultContents&quot;. See those directives for possible values. A common problem is using &quot;StoreDescription&quot; yet not setting the document's type with &quot;IndexContents&quot; or &quot;DefaultContents&quot;. Another problem is different types:</p>  <pre>    IndexContents HTML2 .html
    StoreDescription HTML &lt;body&gt;
    </pre> <p>Then .html documents are assigned a type of HTML2 (and parsed by the libxml2 parser), but the description will not be stored since it is type HTML instead of HTML2.</p> <p>For text documents you specify the type TXT (or TXT2 or TXT*) and the number of <i>characters</i> to capture.</p>  <pre>    StoreDescription TXT 20
    </pre> <p>The above stores only the first twenty characters from the text file in the Swish-e index file.</p> <p>For HTML, and XML file types, specify the tag to use for the description, and optionally the number of characters to capture. If not specified will capture the entire contents of the tag.</p>  <pre>    StoreDescription HTML &lt;body&gt; 20000
    StoreDescription XML  &lt;desc&gt; 40
    </pre> <p>Again, note that documents must be assigned a document type with &quot;IndexContents&quot; or &quot;DefaultContents&quot; to use this feature.</p> <p>Swish-e will compress the descriptions (or any other large property) if compiled to use zlib (see INSTALL). This is recommended when using StoreDescription and a large number of documents. Compression of 30% to 50% is not uncommon with HTML files.</p> </dd> 
<dt>PropCompressionLevel [0-9]</dt> 
<dd>This directive sets the compression level used when storing properties to disk. A setting of zero is no compression, and a setting of nine is the most compression. <p>The default depends on the default setting compiled with zlib, but is typically six.</p> <p>This option is useful when using &quot;StoreDescription&quot; to store a large amount text in properties (or if using &quot;PropertyNames&quot; with large property sizes).</p> <p>Properties must be over a value defined in <i>config.h</i> (100 is the default) before compression will be attempted. Swish-e will never store the results of the compression if the compressed data is larger than the original data.</p> <p>This option is only available when Swish-e is compiled with zlib support.</p> </dd> 
<dt>TruncateDocSize *number of characters*</dt> 
<dd>TruncateDocSize limits the size of a document while indexing documents and/or using filters. This config directive truncates the numbers of read bytes of a document to the specified size. This means: if a document is larger, read only the specified numbers of bytes of the document. <p>Example:</p>  <pre>    TruncateDocSize    10000000
    </pre> <p>The default is zero, which means read all data.</p> <p>Warning: If you use TruncateDocSize, use it with care! TruncateDocSize is a safety belt only, to limit e.g. filteroutput, when accessing databases, or to limit &quot;runnaway&quot; filters. Truncating doc input may destroy document structures for Swish-e (e.g. swish may miss closing tags for XML or HTML documents).</p> <p>TruncateDocSize does not currently work with the &quot;prog&quot; input source method.</p> </dd> 
<dt>FuzzyIndexingMode NONE⎪Stemming⎪Soundex⎪Metaphone⎪DoubleMetaphone</dt> 
<dd>Selects the type of index to create. Only one type of index may be created. <p>It's a good idea to create both a normal index and a fuzzy index and allow your search interface select which index to use. Many people find the fuzzy searches to be too fuzzy.</p> <p>The available fuzzy indexing options can be displayed by running</p>  <pre>   swish-e -T LIST_FUZZY_MODES
    </pre> <p>Available options include:</p> </dd>
</dl> <dl> 
<dt>None</dt> 
<dd>Words are stored in the index without any conversion. This is the default.</dd> 
<dt>Stemming_*</dt> 
<dd>This options uses one of the installed Snowball stemmers (http://snowball.tartarus.org/). <p>The installed stemmers can be viewed by running</p>  <pre>   swish-e -T LIST_FUZZY_MODES
    </pre> <p>For example, to use the Spanish stemming module:</p>  <pre>   FuzzyIndexingMode Stemming_es
    </pre> </dd> 
<dt>Stem or Stemming_en</dt> 
<dd><b>**This option is no longer supported.**</b> <p>Selects the legacy Swish-e English stemmer.</p> <p>This is deprecated in favor of the Snowball English stemmer Stemming_en1.</p> <p>Words are converted using the Porter stemming algorithm.</p> <p>From: http://www.tartarus.org/~martin/PorterStemmer/</p>  <pre>    The Porter stemming algorithm (or Porter stemmer) is a
    process for removing the commoner morphological and inflexional
    endings from words in English. Its main use is as part of a
    term normalisation process that is usually done when setting up
    Information Retrieval systems.
    </pre> <p>This will help a search for &quot;running&quot; to also find &quot;run&quot; and &quot;runs&quot;, for example.</p> <p>The stemming function does not convert words to their root, rather programmatically removes endings on words in an attempt to make similar words with different endings stem to the same string of characters. It's not a perfect system, and searches on stemmed indexes often return curious results. For example, two entirely different words may stem to the same word.</p> <p>Stemming also can be confusing when used with a wildcard (truncation). For example, you might expect to find the word &quot;running&quot; by searching for &quot;runn*&quot;. But this fails when using a stemmed index, as &quot;running&quot; stems to &quot;run&quot;, yet searching for &quot;runn*&quot; looks for words that start with &quot;runn&quot;.</p> </dd> 
<dt>Soundex</dt> 
<dd>Soundex was developed in the 1880s so records for people with similar sounding names could be found more readily. Soundex is a coded surname based on the way a surname sounds rather than spelling. Surnames that sound similar, like Smith and Smyth, are filed together under the same Soundex code. This is mostly useful for US English. <p>Soundex should not be used to search for sound-alike words. Metaphone would be more appropriate for generic sound matching of words. Soundex should only be used where you need to search multiple documents for proper names which sound similar. This is primarily used for indexing genealogical records. This may be useful for indexing other collections of data consisting mostly of names. Many common name variations are matched by Soundex. The only notable exception is the first letter of the name. The first letter is not matched for sound.</p> </dd> 
<dt>Metaphone and DoubleMetaphone</dt> 
<dd>Words are transformed into a short series of letters representing the sound of the word (in English). Metaphone algorithms are often used for looking up mis-spelled words in dictionary programs. <p>From: http://aspell.sourceforge.net/metaphone/</p>  <pre>    Lawrence Philips' Metaphone Algorithm is an algorithm which returns
    the rough approximation of how an English word sounds.
    </pre> <p>The &quot;DoubleMetaphone&quot; mode will sometimes generate two different metaphones for the same word. This is supposed to be useful when a word may be pronounced more than one way.</p> <p>A metaphone index should give results somewhere in between Soundex and Stemming.</p> </dd>
</dl> 
<dl> 
<dt>UseStemming [yes⎪NO]</dt> 
<dd>Put yes to apply word stemming algorithm during indexing, else no.  <pre>    UseStemming no
    UseStemming yes
    </pre> <p>When UseStemming is set to &quot;yes&quot; every word is stemmed before placing it in to the index.</p> <p>This option is deprecated. It has been superceded by &quot;FuzzyIndexingMode&quot;.</p> </dd> 
<dt>UseSoundex [yes⎪NO]</dt> 
<dd>When UseSoundex is set to &quot;yes&quot; every word is converted to a Soundex code before placing it in to the index. <p>This option is deprecated. It has been superceded by &quot;FuzzyIndexingMode&quot;.</p> </dd> 
<dt>IgnoreTotalWordCountWhenRanking [YES⎪no]</dt> 
<dd>Put yes to ignore the total number of words in the file when calculating ranking. Often better with merges and small files. Default is yes.  <pre>    IgnoreTotalWordCountWhenRanking no
    </pre> <p>The default was changed from no to yes in version 2.2.</p> <p><b>NOTE:</b> must be set to <b>no</b> if you intend to use the -R 1 option when searching.</p> </dd> 
<dt>MinWordLimit *integer*</dt> 
<dd>Set the minimum length of an word. Shorter words will not be indexed. The default is 1 (as defined in <i>src/config.h</i>).  <pre>    MinWordLimit 5
    </pre> </dd> 
<dt>MaxWordLimit *integer*</dt> 
<dd>Set the maximum length of an indexable word. Every longer word will not be indexed. The Default is 40 (as defined in <i>src/config.h</i>).</dd> 
<dt>WordCharacters *string of characters*</dt> 
 
<dt>IgnoreFirstChar *string of characters*</dt> 
 
<dt>IgnoreLastChar *string of characters*</dt> 
 
<dt>BeginCharacters *string of characters*</dt> 
 
<dt>EndCharacters *string of characters*</dt> 
<dd>These settings define what a word consists of to the Swish-e indexing engine. Compiled in defaults are in <i>src/config.h</i>. <p>When indexing Swish-e uses <b>WordCharacters</b> to split up the document into words. Words are defined by any string of non-blank characters that contain only the characters listed in WordCharacters. If a string of characters includes a character that is not in WordCharacters then the word will be spit into two or more separate words.</p> <p>For example:</p>  <pre>    WordCharacters abde
    </pre> <p>Would turn &quot;abcde&quot; into two words &quot;ab&quot; and &quot;de&quot;.</p> <p>Next, of these words, any characters defined in <b>IgnoreFirstChar</b> are stripped off the start of the word, and <b>IgnoreLastChar</b> characters are stripped off the end of the word. This allows, for example, periods within a word (www.slashdot.com), but not at the end of a word. Characters in IgnoreFirstChar and IgnoreLastChar must be in WordCharacters.</p> <p>Finally, the resulting words MUST begin with one of the characters listed in <b>BeginCharacters</b> and end with one of the characters listed in <b>EndCharacters</b>. BeginCharacters and EndCharacters must be a subset of the characters in WordCharacters. Often, WordCharacters, BeginCharacters and EndCharacters will all be the same.</p> <p>Note that the same process applies to the query while searching.</p> <p>Getting these settings correct will take careful consideration and practice. It's helpful to create an index of a single test file, and then look at the words that are placed in the index (see the &quot;-v 4&quot;, &quot;-D&quot; and &quot;-k&quot; searching switches).</p> <p>Currently there is only support for eight-bit characters.</p> <p>Example:</p>  <pre>    WordCharacters  .abcdefghijklmnopqrstuvwxyz
    BeginCharacters abcdefghijklmnopqrstuvwxyz
    EndCharacters   abcdefghijklmnopqrstuvwxyz
    IgnoreFirstChar .
    IgnoreLastChar  .
    </pre> <p>So the string</p>  <pre>    Please visit http://www.example.com/path/to/file.html.
    </pre> <p>will be indexed as the following words:</p>  <pre>    please
    visit
    http
    www.example.com
    path
    to
    file.html
    </pre> <p>Which means that you can search for &quot;www.example.com&quot; as a single word, but searching for just &quot;example&quot; will not find the document.</p> <p>Note: when indexing HTML documents HTML entities are converted to their character equivalents before being processed with these directives. This is a change from previous versions of Swish-e where you were required to include the characters &quot;0123456789&amp;#;&quot; to index entities. See also &quot;ConvertHTMLEntities&quot;</p> </dd> 
<dt>Buzzwords [*list of buzzwords*⎪File: path]</dt> 
<dd>The Buzzwords option allows you to specify words that will be indexed regardless of WordCharacters, BeginCharacters, EndCharacters, stemming, soundex and many of the other checks done on words while indexing. <p>Buzzwords are case insensitive.</p> <p>Buzzwords should be separated by spaces and may span multiple directives. If the special format &quot;File:filename&quot; is used then the Buzzwords will be read from an external file during indexing.</p> <p>Examples:</p>  <pre>    Buzzwords C++ TCP/IP
    </pre>  <pre>    Buzzwords File: ./buzzwords.lst
    </pre> <p>If a Buzzword contains search operator characters they must be backslashed when searching. For example:</p>  <pre>    Buzzwords C++ TCP/IP web=http
    </pre>  <pre>    ./swish-e -w 'web\=http'
    </pre> <p>Buzzwords are found by splitting the text on whitespace, removing &quot;IgnoreFirstChar&quot; and &quot;IgnoreLastChar&quot; characters from the word, and then comparing with the list of &quot;Buzzwords&quot;. Therefore, if adding &quot;Buzzwords&quot; to an index you will probably want to define &quot;IgnoreFirstChar&quot; and &quot;IgnoreLastChar&quot; settings.</p> <p>Note: Buzzwords specific settings for &quot;IgnoreFirstChar&quot; and &quot;IgnoreLastChar&quot; may be used in the future.</p> </dd> 
<dt>CompressPositions [yes⎪NO]</dt> 
<dd>This option enables zlib compression for individual word data in the index file. The default is NO, that is the index word data is not compressed by default. <p>Enabling this option can reduced the size of the index file, but at the expense of slower wildcard search times.</p> <p>The default changed from YES to NO starting with version 2.4.3.</p> </dd> 
<dt>IgnoreWords [*list of stop words*⎪File: path]</dt> 
<dd>The IgnoreWords option allows you to specify words to ignore, called <i>stopwords</i>. The default is to not use any stopwords. <p>Words should be separated by spaces and may span multiple directives. If the special format &quot;File:filename&quot; is used then the stop words will be read from an external file during indexing.</p> <p>In previous versions of Swish-e you could use the directive</p>  <pre>    IgnoreWords swishdefault - obsolete!
    </pre> <p>to include a default list of compiled in stopwords. This keyword is no longer supported.</p> <p>Examples:</p>  <pre>    IgnoreWords www http a an the of and or
    </pre>  <pre>    IgnoreWords File: ./stopwords.de
    </pre> </dd> 
<dt>UseWords [*list of words*⎪File: path]</dt> 
<dd>UseWords defines the words that Swish-e will index. <b>Only</b> the words listed will be indexed. <p>You can specify a list of words following the directive (you may specify more than one &quot;UseWords&quot; directive in a config file), and/or use the &quot;File:&quot; form to specify a path to a file containing the words:</p>  <pre>    UseWords perl python pascal fortran basic cobal php
    UseWords File: /path/to/my/wordlist
    </pre> <p>Please drop the Swish-e list a note if you actually use this feature. It may be removed from future versions.</p> </dd> 
<dt>IgnoreLimit *integer integer*</dt> 
<dd>This automatically omits words that appear too often in the files (these words are called stopwords). Specify a whole percentage and a number, such as &quot;80 256&quot;. This omits words that occur in over 80% of the files and appear in over 256 files. Comment out to turn off auto-stopwording.  <pre>    IgnoreLimit 50 1000
    </pre> <p>Swish-e must do extra processing to adjust the entire index when this feature is used. It is recommended that instead of using this feature that you decided what words are stopwords and add them to <b>IngoreWords</b> in your configuration file. To do this, use IgnoreLimit one time and note the stop words that are found while indexing. Add this list to IgnoreWords, and then remove IgnoreLimit from the configuration file.</p> </dd> 
<dt>IgnoreMetaTags *list of names*</dt> 
<dd>&quot;IgnoreMetaTags&quot; defines a list of metatags to ignore while indexing XML files (and HTML files if using libxml2 for parsing HTML). All text within the tags will be ignored -- both for indexing (&quot;MetaNames&quot;) and properties (&quot;PropertyNames&quot;). To still parse properties, yet do not index the text, see &quot;UndefinedMetaTags&quot;. <p>This option is useful to avoid indexing specific data from a file. For example:</p>  <pre>    &lt;person&gt;
        &lt;first_name&gt;
            William
        &lt;/first_name&gt; &lt;last_name&gt;
            Shakespeare
        &lt;/last_name&gt; &lt;updated_date&gt;
            April 25, 1999
        &lt;/updated_date&gt;
    &lt;/person&gt;
    </pre> <p>In the above example you might <b>not</b> want to index the updated date, and therefore prevent finding this record by searching</p>  <pre>    -w 'person=(April)'
    </pre> <p>This is solved by:</p>  <pre>    IgnoreMetaTags updated_date
    </pre> <p>See also &quot;UndefinedMetaTags&quot;.</p> </dd> 
<dt>IgnoreNumberChars *list of characters*</dt> 
<dd>Experimental Feature <p>This experimental feature can be used to define a set of characters that describe a number. If a word is found to contain only those characters it will not be indexed. The characters listed must be part of &quot;WordCharacters&quot; settings. In other words, the &quot;word&quot; checked is a word that Swish-e would otherwise index.</p> <p>For example,</p>  <pre>    IgnoreNumberChars 0123456789$.,
    </pre> <p>Then Swish-e would not index the following:</p>  <pre>    123
    123,456.78
    $123.45
    </pre> <p>You might be tempted to avoid indexing hex numbers with:</p>  <pre>    IgnoreNumberChars 0123456789abcdef
    </pre> <p>which will not index 0D31, but will also not index the word &quot;bad&quot;.</p> <p>This is an experimental feature that may change in future versions. One possible change is to use regular expressions instead.</p> </dd> 
<dt>IndexComments [NO⎪yes]</dt> 
<dd>This option allows the user decide if to index the contents of HTML comments. Default is no. Set to yes if comment indexing is required.  <pre>    IndexComments yes
    </pre> <p>Note: This is a change in the default behavior prior to version 2.2.</p> </dd> 
<dt>TranslateCharacters [*string1 string2*⎪:ascii7:]</dt> 
<dd>The TranslateCharacters directive maps the characters in string1 to the characters listed in string2. <p>For example:</p>  <pre>    # This will index a_b as a-b and ámo as amo
    TranslateCharacters _á -a
    </pre> <p>&quot;TranslateCharacters :ascii7:&quot; is a predefined set of characters that will translate eight bit characters to ascii7 characters. Using the :ascii7: rule will translate &quot;Ääç&quot; to &quot;aac&quot;. This means: searching &quot;Çelik&quot;, &quot;çelik&quot; or &quot;celik&quot; will all match the same word.</p> <p>TranslateCharacters is done early in the indexing process, after converting HTML entities but before splitting the input text into words based on <b>WordCharacters</b>. So characters you are translating <i>from</i> do not need to be listed in word characters.</p> <p>The same character translations take place when searching.</p> </dd> 
<dt>BumpPositionCounterCharacters *string*</dt> 
<dd>When indexing Swish-e assigns a word position to each word. This enables phrase searching. There may be cases where you would like to prevent phrase matching. The BumpPositionCounterCharacters directive allows you to specify a set of characters that when found in the text will increment the word position -- effectively preventing phrase matches across that character. <p>For example, if you have a tag:</p>  <pre>    &lt;subjects&gt;
        computer programming ⎪ apple computers
    &lt;/subjects&gt;
    </pre> <p>You might want to prevent matching &quot;programming apple&quot; in that meta name.</p>  <pre>    BumpPositionCounterCharacters ⎪
    </pre> <p>There is no default, and you may list a string of characters.</p> </dd> 
<dt>DontBumpPositionOnEndTags *list of names*</dt> 
 
<dt>DontBumpPositionOnStartTags *list of names*</dt> 
<dd>Since metatags are typically separate data fields, the word position counter is automatically bumped between metatags (actually, bumped when a start tag is found and when an end tag is found). This prevents matching a phrase that spans more than one metaname. &quot;DontBumpPositionOnEndTags&quot; and &quot;DontBumpPositionOnStartTags&quot; disables this feature for the listed metanames. <p>For example,</p>  <pre>    &lt;person&gt;
        &lt;first_name&gt;
            William
        &lt;/first_name&gt;
        &lt;last_name&gt;
            Shakespeare
        &lt;/last_name&gt;
        &lt;updated_date&gt;
            April 25, 1999
        &lt;/updated_date&gt;
    &lt;/person&gt;
    </pre> <p>In the configuration file:</p>  <pre>    DontBumpPositionOnEndTags first_name
    DontBumpPositionOnStartTags last_name
    </pre> <p>This configuration allows this phrase search</p>  <pre>    -w 'person=(&quot;william shakespeare&quot;)'
    </pre> <p>but this phrase search will fail</p>  <pre>    -w 'person=(&quot;shakespeare april&quot;)'
    </pre> </dd>
</dl>
<p><b>Directives for the File Access method only</b></p>
<p>Some directives have different uses depending on the source of the documents. These directives are only valid when using the <b>File system</b> method of indexing.</p>
<dl> 
<dt>IndexOnly *list of file suffixes*</dt> 
<dd>This directive specifies the allowable file suffixes (extensions) while indexing. The default is to index all files specified in <b>IndexDir</b>.  <pre>    # Only index .html .htm and .q files
    IndexOnly .html .htm .q
    </pre> <p>&quot;IndexOnly&quot; checks that the file end in the characters listed. It does not check &quot;extensions&quot;. &quot;IndexOnly&quot; is tested right before &quot;FileRules&quot; is processed.</p> </dd> 
<dt>FollowSymLinks [yes⎪NO]</dt> 
<dd>Put &quot;yes&quot; to follow symbolic links in indexing, else &quot;no&quot;. Default is no.  <pre>    FollowSymLinks no
    FollowSymLinks yes
    </pre> <p>Note that when set to &quot;no&quot; extra <i><a href="/docs/linux/man/2-stat/">stat</a></i>(2) system calls must be made for each file. For large number of files you may see a small reduction in indexing time by setting this to &quot;yes&quot;.</p> <p>See also the &quot;-l&quot; switch in SWISH-RUN.</p> </dd> 
<dt>FileRules [type] [contains⎪is⎪regex] *regular expression*</dt> 
 
<dt>FileMatch [type] [contains⎪is⎪regex] *regular expression*</dt> 
<dd>FileRules and FileMatch are used to, respectively, exclude and include files and directories to index. Since, by default, Swish-e indexes all files and recurses all directories (but see also &quot;FollowSymLinks&quot;) you will typically only use &quot;FileRules&quot; to exclude files or directories. &quot;FileMatch&quot; is useful in a few cases, for example, to override the behavior of &quot;IndexOnly&quot;. Some examples are included below. <p>Except for &quot;FileRules title ...&quot;, this feature is only available for file access method (-S fs), which is the default indexing mode. Also, any pathname modification with &quot;ReplaceRules&quot; happens after the check for &quot;FileRules&quot;. (It's unlikely that you would exclude files with &quot;FileRules&quot; based on text you added with &quot;ReplaceRules&quot;!)</p> <p>The regular expression is a C regex.h extended regular expression. You may supply more than one regular expression per line, or use separate directives. Preceding the regular expression with the word &quot;not&quot; negates the match.</p> <p>The regular expression is compared against <b>[type]</b> as described below.</p> <p>For historical reasons, you can specify &quot;contains&quot; or &quot;is&quot;. &quot;is&quot; simply forces the regular expression to match at the start and end of the string (by internally prepending &quot;^&quot; and appending &quot;$&quot; to the regular expression).</p> <p>The &quot;regex&quot; option requires delimiter characters:</p>  <pre>    FileRules title regex /^private/i
    </pre> <p>The only advantage of &quot;regex&quot; is if you want to do case insensitive matches, or simply like your regular expressions to look like perl regular expressions. You must use matching delimiters; (), {}, and [], are not currently supported for no good reason other than laziness.</p> <p>Use quotes (&quot; or ') around a pattern if it contains any white space. Note that the backslash character becomes the escape character within quotes.</p> <p>For example, these sets generate the same regular expressions.</p>  <pre>    FileRules title is hello
    FileRules title contains ^hello$
    FileRules title regex /^hello$/
    </pre> <p>These all need quotes due to the included space character</p>  <pre>    FileRules title is &quot;hello there&quot;
    FileRules title contains &quot;^hello there$&quot;
    FileRules title regex &quot;!^hello there$!&quot;
    </pre> <p>These show how the backslash must be doubled inside of quotes. Swish-e converts a double-backslash into a single backslash, and then passes that single onto the regular expression compiler.</p>  <pre>    FileRules filename regex /\.pdf/
    FileRules filename regex &quot;/\\.pdf/&quot;
    </pre>  <pre>    FileRules filename regex !hello\\there!     # need double for real backslash 
    FileRules filename regex &quot;!hello\\\\there!&quot; # need double-double inside of quotes
    </pre> <p><b>Matching Types</b></p> <p>The following types of match strings my be supplied:</p>  <pre>    FileRules pathname
    FileRules dirname
    FileRules filename
    FileRules directory
    FileRules title
    </pre>  <pre>    FileMatch pathname
    FileMatch filename
    FileMatch dirname
    FileMatch directory
    </pre> <p><b>pathname</b> matches the regular expression against the current pathname. The pathname may or may not be absolute depending on what you supplied to &quot;IndexDir&quot;.</p> <p>Example:</p>  <pre>    # Don't index paths that contain private or hidden
    FileRules pathname contains (private⎪hidden)
    </pre>  <pre>    # Same thing
    FileRules pathname regex /(private⎪hidden)/
    </pre>  <pre>    # Don't index exe files
    FileRules pathname contains \.exe$
    </pre> <p><b>dirname</b> and <b>filename</b> split the path name by the last delimiter character into a directory name, and a file name. Then these are compared against the patterns supplied. Directory names do <b>not</b> have a trailing slash. All path names use the forward slash as a delimiter within Swish-e.</p> <p>Example:</p>  <pre>    # Same as last example - don't index *.exe files.
    FileRules filename contains \.exe$
    </pre>  <pre>    # Don't index any file called test.html files
    FileRules filename contains ^test\.html$
    </pre>  <pre>    # Same thing
    FileRules filename is test\.html
    </pre>  <pre>    # Don't index any directories that contain &quot;old&quot;  (/usr/local/myold/docs)
    FileRules dirname contains old
    </pre>  <pre>    # Don't index any directories that contain the path segment &quot;old&quot; (/usr/local/old/foo)
    FileRules dirname contains /old/
    </pre>  <pre>    # Index only .htm, .html, plus any all-digit file names
    IndexOnly .htm .html
    FileMatch filename contains ^\d+$
    </pre>  <pre>    # Same as previous, but maybe a little slower
    FileRules filename regex not !\.(htm⎪html)$!
    FileMatch filename contains ^\d+$
    </pre> <p>Swish-e checks these settings in the order of &quot;pathname&quot;, &quot;dirname&quot;, and &quot;filename&quot;, and &quot;FileMatch&quot; patterns are checked before &quot;FileRules&quot;, in general. This allows you to exclude most files with &quot;FileRules&quot;, yet allow in a few special cases with &quot;FileMatch&quot;. For example:</p>  <pre>    # Exclude all files of .exe, .bin, and .bat
    FileRules filename contains \.(exe⎪bin⎪bat)$
    # But, let these two in
    FileMatch filename is baseball\.bat incoming_mail\.bin
    </pre>  <pre>    # Same, but as a single pattern
    FileMatch filename is (baseball\.bat⎪incoming_mail\.bin)
    </pre> <p>The &quot;directory&quot; type is somewhat unique. When Swish-e recurses into a directory it will compare all the <i>files</i> in the directory with the pattern and then decide if that entire directory should or should not be indexed (or recursed). Note that you are matching against file names in a directory -- and some of those names may be directory names.</p> <p>A &quot;FileRules directory&quot; match will cause Swish-e to ignore all files and sub-directories in the current directory.</p> <p>Warning: A match with &quot;FileMatch directory&quot; says to index <b>everything</b> in the *current* directory and <b>ignore</b> any FileRules for this directory.</p> <p>Example:</p>  <pre>    # Don't index any directories (and sub directories) that contain
    # a file (or sub-directory) called &quot;index.skip&quot;
    FileRules directory contains ^index\.skip$
    </pre>  <pre>    # Don't index directories that contain a .htaccess file.
    FileRules directory contains ^\.htaccess
    </pre> <p>Note: While <i>processing</i> directories, Swish-e will ignore any files or directories that begin with a dot (&quot;.&quot;). You may index files or directories that begin with a dot by specifying their name with &quot;IndexDir&quot; or &quot;-i&quot;.</p> <p>&quot;title&quot; checks for a pattern match in an HTML title.</p> <p>Example:</p>  <pre>    FileRules title contains construction example pointers
    </pre>  <pre>    # This example says to ignore case
    FileRules title regex &quot;/^Internal document/i&quot;
    </pre> <p>Note: &quot;FileRules title&quot; works for any input method (fs, prog, or http) that is parsed as HTML, and where a title was found in the document.</p> <p>In case all this seems a bit confusing, processing a directory happens in the following order.</p> <p>First the directory name is checked:</p>  <pre>    FileRules dirname - reject entire directory if matches
    </pre> <p>Next the directory is scanned and each file name (which might be the name of a sub-directory) is checked:</p>  <pre>    FileRules directory - reject entire dir if *any* files match
    FileMatch directory - accept entire dir if *any* files match
    </pre> <p>Then, unless &quot;FileMatch directory&quot; matched, each file is tested with FileMatch. A match says to index the file without further testing (i.e. overrides FileRules and IndexOnly):</p>  <pre>    FileMatch pathname  \
    FileMatch dirname   - file is accepted if any match
    FileMatch filename  /
    </pre> <p>otherwise</p>  <pre>    IndexOnly - file is checked for the correct file extension
    </pre>  <pre>    FileRules pathname  \
    FileRules dirname   - file is rejected if any match
    FileRules filename  /
    </pre> <p>finally, the file is indexed.</p> <p>Files (not directories) listed with &quot;IndexDir&quot; or &quot;-i&quot; are processed in a similar way:</p>  <pre>    FileMatch pathname  \
    FileMatch dirname   - file is accepted if any match
    FileMatch filename  /
    </pre> <p>otherwise, the file is rejected if it doesn't have the correct extension or a FileRules matches.</p>  <pre>    IndexOnly - file is checked for the correct file extension
    </pre>  <pre>    FileRules pathname  \
    FileRules dirname   - file is rejected if any match
    FileRules filename  /
    </pre> <p>Note: If things are not indexing as you expect, create a directory with some test files and use the &quot;-T regex&quot; trace option to see how file names are checked. Start with very simple tests!</p> </dd>
</dl>
<p><b>Directives for the HTTP Access Method Only</b></p>
<p>The HTTP Access method is enabled by the &quot;-S http&quot; switch when indexing. It works by running a Perl program called SwishSpider which fetches documents from a web server.</p>
<p>Only text files (content-type of &quot;text/*&quot;) are indexed with the HTTP Access Method. Other document types (e.g. PDF or MSWord) may be indexed as well. The SwishSpider will attempt to make use of the SWISH::Filter module (included with the Swish-e distribution) to convert documents into a format that Swish-e can index.</p>
<p>Note: The -S prog method of spidering (using spider.pl) can be a replacement for the -S http method. It offers more configuration options and better spidering speed.</p>
<p>These directives below are available when using the HTTP Access Method of indexing.</p>
<dl> 
<dt>MaxDepth *integer*</dt> 
<dd>MaxDepth defines how many links the spider should follow before stopping. A value of 0 configures the spider to traverse all links. The default is MaxDepth 0.  <pre>    MaxDepth 5
    </pre> <p>Note: The default was changed from 5 to 0 in release 2.4.0</p> </dd> 
<dt>Delay *seconds*</dt> 
<dd>The number of seconds to wait between issuing requests to a server. This setting allows for more friendly spidering of remote sites. The default is 5 seconds.  <pre>    Delay 1
    </pre> <p>Note: The default was changed from 60 to 5 seconds in release 2.4.0</p> </dd> 
<dt>TmpDir *path*</dt> 
<dd>The location of a writable temp directory on your system. The HTTP access method tells the Perl helper to place its files in this location, and the &quot;-e&quot; switch causes Swish-e to use this directory while indexing. There is no default.  <pre>    TmpDir /tmp/swish
    </pre> <p>If this directory does not exist or is not writable Swish-e will fail with an error during indexing.</p> <p>Note, the environment variables of &quot;TMPDIR&quot;, &quot;TMP&quot;, and &quot;TEMP&quot; (in that order) will <b>override</b> this setting.</p> </dd> 
<dt>SpiderDirectory *path*</dt> 
<dd>The location of the Perl helper script called <i>swishspider</i>. If you use a relative directory, it is relative to your directory when you run Swish-e, not to the directory that Swish-e is in. The default is the location swishspider was installed. Normally this does not need to be set.  <pre>    SpiderDirectory /usr/local/swish
    </pre> </dd> 
<dt>EquivalentServer *server alias*</dt> 
<dd>Often times the same site may be referred to by different names. A common example is that often http://www.some-server.com and http://some-server.com are the same. Each line should have a list of all the method/names that should be considered equivalent. Multiple EquivalentServer directives may be used. Each directive defines its own set of equivalent servers.  <pre>    EquivalentServer http://library.berkeley.edu http://www.lib.berkeley.edu
    EquivalentServer http://sunsite.berkeley.edu:2000 http://sunsite.berkeley.edu
    </pre> </dd>
</dl>
<p><b>Directives for the prog Access Method Only</b></p>
<p>This section details the directives that are only available for the &quot;prog&quot; document source feature of Swish-e. The &quot;prog&quot; access method runs an external program that &quot;feeds&quot; documents to Swish-e. This allows indexing and filtering of documents from any source.</p>
<p>See prog - general purpose access method in the SWISH-RUN man page for more information.</p>
<p>A number of example programs for use with the &quot;prog&quot; access method are provided in the <i>prog-bin</i> directory. Please see those example if you have questions about implementing a &quot;prog&quot; input program.</p>
<dl> 
<dt>SwishProgParameters *list of parameters*</dt> 
<dd>This is a list of parameters that will be sent to the external program when running with the &quot;prog&quot; document source method.  <pre>    SwishProgParameters /path/to/config hello there
    IndexDir /path/to/program.pl
    </pre> <p>Then running:</p>  <pre>    swish-e -c config -S prog
    </pre> <p>Swish-e will execute &quot;/path/to/program.pl&quot; and pass &quot;/path/to/config hello there&quot; as three command line arguments to the program. This directive makes it easy to pass settings from the Swish-e configuration file to the external program.</p> <p>For example, the &quot;spider.pl&quot; program (included in the &quot;prog-bin&quot; directory) uses the &quot;SwishProgParameters&quot; to specify what file to read for configuration information.</p>  <pre>    SwishProgParameters spider.config
    IndexDir ./spider.pl
    </pre> <p>The &quot;spider.pl&quot; program also has a default action so you can avoid using a configuration file:</p>  <pre>    SwishProgParameters default http://www.swishe.org/ http://some.other.site/
    IndexDir ./spider.pl
    </pre> <p>And the spider program will use default settings for spidering those sites.</p> <p>Swish-e can read documents from standard input, so another way to run an external program with parameters is:</p>  <pre>    ./spider.pl spider.conf ⎪ ./swish-e -S prog -i stdin
    </pre> </dd>
</dl>
<p><b>Notes when using MS Windows</b></p>
<p>You should use unix style path separators to specify your external program. Swish will convert forward slashes to backslashes before calling the external program. This is only true for the program name specified with &quot;IndexDir&quot; or the &quot;-i&quot; command line option.</p>
<p>In addition, Swish-e will make sure the program specified actually exists, which means you need to use the full name of the program.</p>
<p>For example, to run the perl spider program <i>spider.pl</i> you would need a Swish-e configuration file such as:</p>

<pre>    IndexDir e:/perl/bin/perl.exe
    SwishProgParameters prog-bin/spider.pl default http://swish-e.org
</pre>
<p>and run indexing with the command:</p>

<pre>    swish-e -c swish.cfg -S prog -v 9
</pre>
<p>The &quot;IndexDir&quot; command tells Swish-e the name of the program to run. Under unix you can just specify the name of the script, since unix will figure out the program from the first line of the script.</p>
<p>The &quot;SwishProgParameters&quot; are the parameters passed to the program specified by &quot;IndexDir&quot; (perl.exe in this case). The first parameter is the perl script to run (<i>prog-bin/spider.pl</i>). Perl passes the rest of the parameters directly to the perl script. The second parameter <i>default</i> tells the <i>spider.pl</i> program to use default settings for spidering (or you could specify a spider config file -- see &quot;perldoc spider.pl&quot; for details), and lastly, the URL is passed into the spider program. <br/>
</p>
<p><b>Document Filter Directives</b></p>
<p>Internally, Swish-e knows how to parse only text, HTML, and XML documents. With &quot;filters&quot; you can index other types of documents. For example, if all your web pages are in gzip format a filter can uncompress these on the fly for indexing.</p>
<p>You may wish to read the Swish-e FAQ question on filtering before continuing here. How Do I filter documents?</p>
<p>There are two suggested methods for filtering.</p>
<p><i>Filtering with SWISH::Filter</i></p>
<p>The Swish-e distribution includes a Perl module called SWISH::Filter and individual filters located in the <i>filters</i> directory. This system uses plug-in filters to extend the types of documents that Swish-e can index. The plug-in filters do not actually do the filtering, but rather provide a standard interface for accessing programs that can filter or convert documents. The programs that do the filtering are not part of the Swish-e distribution; they must be downloaded and installed separately.</p>
<p>The advantage of this method is that new filtering methods can be installed easily.</p>
<p>This system is designed to work with the -S http and -prog methods, but may also be used with the &quot;FileFilter&quot; feature and -S fs indexing method. See <i>$prefix/share/doc/swish-e/examples/filter-bin/swish_filter.pl</i> for an example.</p>
<p>See the <i>filters/README</i> file for more information.</p>
<p><i>Filtering with the FileFilter feature</i></p>
<p>A filter is an external program that Swish-e executes while processing a document of a given type. Swish-e will execute the filter program for each file that matches the file suffix (extension) set in the <b>FileFilter</b> or <b>FileFilterMatch</b> directives. <b>FileFilterMatch</b> matches using regular expressions and is described below.</p>
<p>Filters may be used with any type of input method (i.e. -S fs, -S http, or -S prog). But because</p>
<p>Swish-e calls the external program passing as <b>default</b> arguments:</p>
<dl> 
<dt>$0</dt> 
<dd>the name of the filter program</dd> 
<dt>$1</dt> 
<dd>the physical path name of the file to read. This may be a temporary file location if indexing by the http method.</dd> 
<dt>$2</dt> 
<dd>When indexing under the file system this will be the same as $1 (the path to the source file), but when indexing under the http method this will be the URL of the source document.</dd>
</dl>
<p>Swish-e can also pass other parameters to the filter program. These parameters can be defined using the <b>FileFilter</b> or <b>FileFilterMatch</b> directives. See Filter Options below.</p>
<p>The filter program must open the file, process its contents, and return it to Swish-e by printing to STDOUT.</p>
<p>Note that this can add a significant amount of time to the indexing process if your external program is a perl or shell script. If you have many files to filter you should consider writing your filter in C instead of a shell or perl script, or using the &quot;prog&quot; Access Method along with SWISH::Filter.</p>
<dl> 
<dt>FilterDir *path-to-directory*</dt> 
<dd>Deprecated. <p>This is the path to a directory where the filter programs are stored. Swish-e looks in this directory to find the filter specified in the <b>FileFilter</b> directive.</p> <p>This directive is not needed if the filter program can be found in your system's path. Even if your filter is not in your system's path you can specify the full path to the filter in the FileFilter or FileFilterMatch directives.</p> <p>Example:</p>  <pre>    FilterDir /usr/local/swish/filters
    </pre> </dd> 
<dt>FileFilter *suffix* &quot;filter-prog&quot; [&quot;filter-options&quot;]</dt> 
<dd>This maps file suffix (extension) to a filter program. If <i>filter-prog</i> starts with a directory delimiter (absolute path), Swish-e doesn't use the FilterDir settings, but uses the given <i>filter-prog</i> path directly. <p>On systems that have a working <i><a href="/docs/linux/man/2-fork/">fork</a></i>(2) system call the filter program is run by forking swish then executing the filter. This mean the shell is not used for running the filter and no arguments are passed through the shell.</p> <p>On other systems (e.g. Windows) the arguments are double-quoted and <i><a href="/docs/linux/man/3-popen/">popen</a></i>(3) is used to run the program. This does pass argument though the shell and may be a security concern depending on the abilities of the shell.</p> <p>Filter options:</p> <p>Filter options are a string passed as arguments to the <i>filter-prog</i>. Filter options can contain variables, replaced by Swish-e. If you omit <i>filter-options</i> Swish-e will use default parameters for the options listed above.</p>  <pre>    Default:      %p %P
    Which means:  pass   &quot;workfile path&quot; and &quot;documentfile path&quot; to filter.
    </pre> <p>Variables in filter options:</p>  <pre>    %%   =  %
    %P   =  Full document pathname (e.g. URL, or path on filesystem)  
    %p   =  Full pathname to work file (maybe a tmpfile or the real document path on filesystem)
    %F   =  Filename stripped from full document pathname
    %f   =  Filename stripped from &quot;work&quot; pathname
    %D   =  Directoryname stripped from full document pathname
    %d   =  Directoryname stripped from full &quot;work&quot; pathname
    </pre> <p>Examples of strings passed:</p>  <pre>    %P =  document pathname:  http://myserver/path1/mydoc.txt
    %p =  work pathname:      /tmp/tmp.1234.mydoc.txt
    %F =     mydoc.txt
    %f =     tmp.1234.mydoc.txt
    %D =     http://myserver/path1
    %d =     /tmp
    </pre> <p><b>Notes when using MS Windows</b></p> <p>Windows uses double quotes to escape shell metacharacters, so if you need to use quotes then use single quotes around the entire option string.</p>  <pre>    FileFiler .mydoc mydocfilter.exe '--title &quot;text with spaces&quot;'
    </pre> <p>You can specify the filter program using forward slashes (unix style). Swish will convert the slashes to backslashes before running your program.</p>  <pre>    FileFilter .mydoc     c:/some/path/mydocfilter.exe  '-d &quot;%d&quot; -example -url &quot;%P&quot; &quot;%f&quot;'
    </pre> <p>Examples of filters:</p>  <pre>    FileFilter .doc       /usr/local/bin/catdoc &quot;-s8859-1 -d8859-1 %p&quot;
    FileFilter .pdf       pdftotext   &quot;%p -&quot;
    FileFilter .html.gz   gzip  &quot;-c %p&quot;
    FileFilter .mydoc     &quot;/some/path/mydocfilter&quot;  &quot;-d %d -example -url %P %f&quot;
    </pre> <p>The above examples are running a <i>binary</i> filter program. For more complicated filtering needs you may use a scripting language such as Perl or a shell script. Here's some examples of calling a shell and perl script:</p>  <pre>    FileFilter .pdf       pdf2html.sh
    FileFilter .ps        ghostscript-filter.pl
    </pre> <p>Using a scripting language (or any language that has a large startup cost) can <b>greatly increase the indexing time</b>. For small indexing jobs, this may not be an issue, but for large collections of files that require processing by a scripting language, you may be better off using the &quot;-S prog&quot; access method where the script will only be compiled once, instead of for each document.</p> <p>Filters are probably easier to write than a &quot;-S prog&quot; program. Which you decide to use depends on your requirements. Examples of filter scripts can be found in the <i>filter-bin</i> directory, and examples of &quot;-S prog&quot; programs can be found in the <i>prog-bin</i> directory.</p> </dd> 
<dt>FileFilterMatch *filter-prog* *filter-options* *regex* [*regex* ...]</dt> 
<dd>This is similar to &quot;FileMatch&quot; except uses regular expressions to match against the file name. *filter-prog* is the path to the program. Unlike &quot;FileFilter&quot; this does <b>not</b> use the &quot;FilterDir&quot; option. Also unlike &quot;FileFilter&quot; you <b>must</b> specify the *filter-options*. <p>Examples:</p>  <pre>    FileFilterMatch ./pdftotext &quot;%p -&quot; /\.pdf$/
    </pre> <p>Note that will also match a file called &quot;.pdf&quot;, so you may want to use something that requires a filename that has more than just an extension. For example:</p>  <pre>    FileFilterMatch ./pdftotext &quot;%p -&quot; /.\.pdf$/
    </pre> <p>To specify more than one extension:</p>  <pre>    FileFilterMatch ./check_title.pl &quot;%p&quot; /\.html$/  /\.htm$/
    </pre> <p>Or a few ways to do the same thing:</p>  <pre>    FileFilterMatch ./check_title.pl %p /\.(html⎪html)$/
    FileFilterMatch ./check_title.pl %p /\.html?$/
    </pre> <p>And to ignore case:</p>  <pre>    FileFilterMatch ./check_title.pl %p /\.html?$/i
    </pre> <p>You may also precede an expression with &quot;not&quot; to negate regular expression that follow. For example, to match files that do not have an extension:</p>  <pre>    FileFilterMatch ./convert &quot;%p %P&quot; not /\..+$/
    </pre> </dd>
</dl> <h2>Document Info</h2>
<p>$Id: SWISH-CONFIG.pod 1846 2006-10-20 20:18:30Z whmoseley $</p>
<p>.</p>
