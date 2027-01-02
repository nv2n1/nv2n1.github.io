---
title: "SWISH-RUN(1)"
name: "swish-run"
section: "1"
letter: "s"
url: "/docs/linux/man/1-swish-run/"
description: "SWISH-RUN – Running Swish-e and Command Line Switches"
---

<p>SWISH-RUN – Running Swish-e and Command Line Switches</p> <h2>OVERVIEW</h2>
<p>The Swish-e program is controlled by command line arguments (called <i>switches</i>). Often, it is run manually from a shell (command prompt), or from a program such as a CGI script that passes the command line arguments to swish.</p>
<p>Note: A number of the command line switches may be specified in the Swish-e configuration file specified with the &quot;-c&quot; command line argument. Please see SWISH-CONFIG for a complete description of available configuration file directives.</p>
<p>There are two basic operating modes of Swish-e: indexing and searching. There are command line arguments that are unique to each mode, and others that apply to both (yet may have different meaning depending on the operating mode). These command line arguments are listed below, grouped by:</p>
<p>INDEXING -- describes the command line arguments used while indexing.</p>
<p>SEARCHING -- lists the command line arguments used while searching.</p>
<p>OTHER SWITCHES -- lists switches that don't apply to searching or indexing.</p>
<p>Beginning with Swish-e version 2.1, you may embed its search engine into your applications. Please see SWISH-LIBRARY.</p> <h2>INDEXING</h2>
<p>Swish-e indexing is initiated by passing <i>command line arguments</i> to swish. The command line arguments used for <i>searching</i> are described in SEARCHING. Also, see SWISH-SEARCH for examples of searching with Swish-e.</p>
<p>Swish-e usage:</p>

<pre>    swish-e [-i dir file ... ] [-c file] [-f file] [-l] \
            [-v (num)] [-S method(fs⎪http⎪prog)] [-N path]
</pre>
<p>The &quot;-h&quot; switch (help) will list the available Swish-e command line arguments:</p>

<pre>    swish-e -h
</pre>
<p>Typically, most if not all indexing settings are placed in a configuration file (specified with the &quot;-c&quot; switch). Once the configuration file is setup indexing is initiated as:</p>

<pre>    swish-e -c /path/to/config/file
</pre>
<p>See SWISH-CONFIG for information on the configuration file.</p>
<p>Security Note: If the swish binary is named <i>swish-search</i> then swish will not allow any operation that would cause swish to write to the index file.</p>
<p>When indexing it may be advisable to index to a temporary file, and then after indexing has successfully completed rename the file to the final location. This is especially important when replacing an index that is currently in use.</p>

<pre>    swish-e -c swish.config -f index.tmp
    [check return code from swish or look for err: output]
    mv index.tmp index.swish-e
</pre><p><b>Indexing Command Line Arguments</b></p>
<dl> 
<dt>-i *directories and/or files* (input file)</dt> 
<dd>This specifies the directories and/or files to index. Directories will be indexed recursively. This is typically specified in the configuration file with the <b>IndexDir</b> directive instead of on the command line. Use of this switch overrides the configuration file settings.</dd> 
<dt>-S [fs⎪http⎪prog] (document source/access mode)</dt> 
<dd>This specifies the method to use for accessing documents to index. Can be either &quot;fs&quot; for local indexing via the file system (the default), &quot;http&quot; for spidering, or &quot;prog&quot; for reading documents from an external program. <p>Located in the &quot;conf&quot; directory are example configuration files that demonstrate indexing with the different document source methods.</p> <p>See the SWISH-FAQ for a discussion on the different indexing methods, and the difference between spidering with the http method vs. using the file system method.</p> </dd>
</dl> <dl> 
<dt>fs - file system</dt> 
<dd>The &quot;fs&quot; method simply reads files from a local (or networked) drive. This is the default method if the &quot;-S&quot; switch is not specified. See SWISH-CONFIG for configuration directives specific to the &quot;fs&quot; method.</dd> 
<dt>http - spider a web server</dt> 
<dd>The &quot;http&quot; method is used to spider web servers. It uses an included helper program called <i>swishspider</i>. See SWISH-CONFIG for configuration directives specific to the &quot;http&quot; method. <p>Security Note: Under Windows swish passes the URLs fetched from remote documents through the shell (swish uses the <i>system()</i> command for running <i>swishspider</i> under Windows), and this may be considered an additional security risk.</p> <p>The &quot;http&quot; method is deprecated (or at least not very well appreciated). Consider using the &quot;prog&quot; method described below for spidering. There's a spider program available in the <i>prog-bin</i> directory for use with the &quot;prog&quot; method. Here's a number of limitation with this method that are solved with the &quot;prog&quot; method:</p> </dd>
</dl> <ul> <li>swishspider only spiders standard &lt;a href=&quot;...&quot;&gt; links. Frames and other links are not followed.</li> <li>By default, this method of spidering only indexes files that have a content type of &quot;text/*&quot; (e.g. text/plain, text/html, text/xml). You should use &quot;DefaultContents&quot; and &quot;IndexContents&quot; to map file extensions to parsers used by swish (e.g. &quot;IndexContents HTML* .html .htm&quot;), but this will fail where a document does not have a file extension.</li> <li>Swish-e's &quot;FileFilter&quot; directive can be used with the &quot;http&quot; access method, although it requires a separate process (in addition to the swsihspider process) for each document filtered.</li> <li>The SWISH::Filter modules can be used with the swishspider program. SWISH::Filter provides a general purpose filtering system (see SWISH::Filter documentation). To use SWISH::Filter set PERL5LIB to point to the location of the SWISH module name space (typically /usr/local/lib/swish-e under Unix). For example:  <pre>   export PERL5LIB=/usr/local/lib/swish-e  # bash, bourne shells
   setenv PERL5LIB /usr/local/lib/swish-e  # csh, tcsh
    </pre> <p>or under Windows</p>  <pre>   set PERL5LIB=c:\program files\swish-e2.4\lib\swish-e
    </pre> <p>SWISH::Filter is not enabled by default due to the overhead of loading the modules for every document fetched.</p> <p>The Swish-e distribution includes perl modules in the SWISH::Filters::* namespace to make converting non-text documents into a format that Swish-e can parse easy. As mentioned above, the helper script <i>swishspider</i> will use these modules if can be found via PERL5LIB. These modules only provide an interface to programs that do the conversion. For example, you will need to download and install the &quot;catdoc&quot; program to convert MSWord documents into text for indexing. Please see <i>filters/README</i> to see how to use this filter system.</p> </li>
</ul> 
<dl> 
<dt>prog - general purpose access method</dt> 
<dd>The &quot;prog&quot; method is new to Swish-e version 2.2. It's designed as a general purpose method to feed documents to swish from an external program. <p>For example, the external program can read a database (e.g. MySQL), spider a web server, or convert documents from one format to another (e.g. pdf to html). Or, you can simply use it to read the files of the file system (like &quot;-S fs&quot;), yet provide you with full control of what files are indexed.</p> <p>The external program name to run is passed to swish either by the IndexDir directive, or via the &quot;-i&quot; option.</p> <p>The program specified should be an absolute path as swish-e will attempt to <i>stat()</i> the program to make sure it exists. Swish does this to help in error reporting.</p> <p>If the program specified with -i or IndexDir is not an absolute path (i.e. does not include &quot;/&quot; ) then swish-e will append the &quot;libexecdir&quot; directory defined during configuration. Typically, libexecdir is set to &quot;$prefix/lib/swish-e&quot; (/usr/local/lib/swish-e), but is platform and installation dependent. Running swish-e -h will report the directory.</p> <p>For example, the -S prog program &quot;spider.pl&quot; is a Perl helper program for use with -S prog and is installed in libexecdir.</p>  <pre>    IndexDir spider.pl
    SwishProgParameters default http://localhost/index.html
    </pre> <p>and swish-e will find spider.pl in libexecdir.</p> <p>Additional parameters may be passed to the external program via the SwishProgParameters directive. In the example above swish-e will pass two parameters to spider.pl, &quot;default&quot; and &quot;http://localhost/index.html&quot;.</p> <p>A special name &quot;stdin&quot; may be used with &quot;-i&quot; or IndexDir which tells swish to read from standard input instead of from an external program. See example below.</p> <p>The external program prints to standard output (which swish captures) a set of headers followed by the content of the file to index. The output looks similar to an email message or a HTTP document returned by a web server in that it includes name/value pairs of headers, a blank line, and the content.</p> <p>The content length is determined by a content-length header supplied to swish by the program; there is no &quot;end of record&quot; character or flag sent between documents. Therefore, it is critical that the content-length header is correct. This is a common source of errors.</p> <p>One advantage of this method (over using filters, for example) is that the external program is run only once for the entire indexing job, instead of once for every document. This avoids forking and creating a new process for every document, and makes a huge difference when your external program is something like perl that has a large startup cost.</p> <p>Here's a simple example written in Perl:</p>  <pre>    #!/usr/local/bin/perl -w
    use strict;
    </pre>  <pre>    # Build a document
    my $doc = &lt;&lt;EOF;
    &lt;html&gt;
    &lt;head&gt;
        &lt;title&gt;Document Title&lt;/title&gt;
    &lt;/head&gt;
        &lt;body&gt;
            This is the text.
        &lt;/body&gt;
    &lt;/html&gt;
    EOF
    </pre>  <pre>    # Prepare the headers for swish
    my $path = 'Example.file';
    my $size = length $doc;
    my $mtime = time;
    </pre>  <pre>    # Output the document (to swish)
    print &lt;&lt;EOF;
    Path-Name: $path
    Content-Length: $size
    Last-Mtime: $mtime
    Document-Type: HTML*
    </pre>  <pre>    EOF
    </pre>  <pre>        print $doc;
    </pre> <p>The external program passes to swish a header. The header is separated from the body of the document with a blank line. The available headers are:</p> </dd>
</dl> <dl> 
<dt>Path-Name:</dt> 
<dd>This is the name of the file you are indexing. This can be any string, so for example it could be an ID of a record in a database, a URL or a simple file name. <p>This header is required.</p> </dd> 
<dt>Content-Length:</dt> 
<dd>This header specifies the length in bytes of the document that follows the header. This length must be exactly the length of the document -- do not make the mistake of adding an extra line feed at the end of the document. <p>This header is required.</p> </dd> 
<dt>Last-Mtime:</dt> 
<dd>Thi parameter is the last modification time of the file, and must be a time stamp (seconds since the Epoch on your platform). <p>This header is not required.</p> </dd> 
<dt>Document-Type:</dt> 
<dd>You may override swish's determination of document type (&quot;Indexcontents&quot;) by using the &quot;Document-Type:&quot; header. The document type is used to select which parser Swish-e uses to parse the document's contents. <p>For example, a spider program might map the content-type returned from a web server to one of the types Swish-e understands. For example,</p>  <pre>    my $doc_type = 'HTML*' if $response-&gt;content_type =~ m!text/html!'
    </pre> <p>This header is not required.</p> </dd> 
<dt>Update-Mode:</dt> 
<dd>When updating an incremental index this header can be used to select the mode for updating the index. There are three possible values:  <pre>    Update
    Remove
    Index
    </pre> <p>&quot;Update&quot; will update the index with the given file if the date of the given file is newer than the date of the file already in the index. Setting to &quot;Update&quot; is the same as using -u on the command line.</p> <p>&quot;Remove&quot; mode will remove the file specified by the Path-Name header. Setting &quot;Remove&quot; is the same as using -r on the command line.</p> <p>&quot;Index&quot; will add the file to the index. NOTE: swish-e will not check to see if the file already exists.</p> <p>If this header is not specified, the default is the mode specified on the command line (-u, -r, or none).</p> <p>This option is still experimental and is subject to change in the future. Ask on the Swish-e list before using.</p> </dd>
</dl> <p>The above example program only returns one document and exits, which is not very useful. Normally, your program would read data from some source, such as files or a database, format as XML, HTML, or text, and pass them to swish, one after another. The &quot;Content-Length:&quot; header tells swish where each document ends -- there is not any special &quot;end of record&quot; character or marker.</p>
<p>To index with the above example you need to make sure that the program is executable (and that the path to perl is correct), and then call swish telling to run in &quot;prog&quot; mode, and the name of the program to use for input.</p>

<pre>    % chmod 755 example.pl
    % ./swish-e -S prog -i ./example.pl
</pre>
<p>Programs can and should be tested prior to running swish. For example:</p>

<pre>    % ./example.pl &gt; test.out
</pre>
<p>A few more useful example programs are provided in the swish-e distribution located in the <i>prog-bin</i> directory. Some include documentation:</p>

<pre>    % cd prog-bin
    % perldoc spider.pl
</pre>
<p>Others are small examples that include comments:</p>

<pre>    % cd prog-bin
    % less DirTree.pl
</pre>
<p>The <i>spider.pl</i> program can be used as a replacement for the <i>-S http</i> method. It is far more feature-rich and offers much more control over indexing.</p>
<p>If you use the special program name &quot;stdin&quot; with &quot;-i&quot; or IndexDir then swish-e will read from standard input instead of from a program. For example:</p>

<pre>    % ./example.pl --count=1000 /path/to/data ⎪ ./swish-e -S prog -i stdin
</pre>
<p>This is basically the same as using a swish-e configuration file of:</p>

<pre>    SwishProgParameters --count=1000 /path/to/data
    IndexDir ./example.pl
</pre>
<p>in a config file and running</p>

<pre>    % ./swish-e -S prog -c swish.conf
</pre>
<p>This gives an easy way to run swish without a configuration file with a &quot;-S prog&quot; program that requires parameters. It also means you can capture data to a file and then index more once with the same data:</p>

<pre>    % ./example.pl /path/to/data --count=1000 &gt; docs.txt
    % cat docs.txt ⎪ ./swish-e -S prog -i stdin -c normal_index
    % cat docs.txt ⎪ ./swish-e -S prog -i stdin -c fuzzy_index
</pre>
<p>Using &quot;stdin&quot; might also be useful for programs that call swish (instead of swish calling the program).</p>
<p>(The reason &quot;stdin&quot; is used instead of the more common &quot;-&quot; dash is due to the rotten way swish parses the command line. This should be fixed in the future.)</p>
<p>The &quot;prog&quot; method bypasses some of the configuration parameters available to the file system method -- settings such as &quot;IndexOnly&quot;, &quot;FileRules&quot;, &quot;FileMatch&quot; and &quot;FollowSymLinks&quot; are ignored when using the &quot;prog&quot; method. It's expected that these operations are better accomplished in the external program before passing the document onto swish. In other words, when using the &quot;prog&quot; method, only send the documents to swish that you want indexed.</p>
<p>You may use swish's filter feature with the &quot;prog&quot; method, but performance will be better if you run filtering programs from within your external program. See also <i>filters/README</i> for an example how to easily add document converstion and filtering into your Perl-based programs.</p>
<p><b>Notes when using -S prog on MS Windows</b></p>
<p>Windows does not use the shebang (#!) line of a program to determine the program to run. So, when running, for example, a perl program you may need to specify the perl.exe binary as the program, and use the &quot;SwishProgParameters&quot; to name the file.</p>

<pre>    IndexDir e:/perl/bin/perl.exe
    SwishProgParameters read_database.pl
</pre>
<p>Swish will replace the forward slashes with backslashes before running the command specified with &quot;IndexDir&quot;. Swish uses the <i><a href="/docs/linux/man/3-popen/">popen</a></i>(3) command which passes the command through the shell.</p> 
<dl> 
<dt>-f *indexfile* (index file)</dt> 
<dd>If you are indexing, this specifies the file to save the generated index in, and you can only specify one file. See also <b>IndexFile</b> in the configuration file. <p>If you are searching, this specifies the index files (one or more) to search from. The default index file is index.swish-e in the current directory.</p> </dd> 
<dt>-c *file ...* (configuration files)</dt> 
<dd>Specify the configuration file(s) to use for indexing. This file contains many directives that control how Swish-e proceeds. See SWISH-CONFIG for a complete listing of configuration file directives. <p>Example:</p>  <pre>    swish-e -c docs.conf
    </pre> <p>If you specify a directory to index, an index file, or the verbose option on the command-line, these values will override any specified in the configuration file.</p> <p>You can specify multiple configuration files. For example, you may have one configuration file that has common site-wide settings, and another for a specific index.</p> <p>Examples:</p>  <pre>    1) swish-e -c swish-e.conf
    2) swish-e -i /usr/local/www -f index.swish-e -v -c swish-e.conf
    3) swish-e -c swish-e.conf stopwords.conf
    </pre> </dd>
</dl> <dl> 
<dt>1</dt> 
<dd>The settings in the configuration file will be used to index a site.</dd> 
<dt>2</dt> 
<dd>These command-line options will override anything in the configuration file.</dd> 
<dt>3</dt> 
<dd>The variables in swish-e.conf will be read, then the variable in stopwords.conf will be read. Note that if the same variables occur in both files, older values may be written over.</dd>
</dl> 
<dl> 
<dt>-e (economy mode)</dt> 
<dd>For large sites indexing may require more RAM than is available. The &quot;-e&quot; switch tells swish to use disk space to store data structures while indexing, saving memory. This option is recommended if swish uses so much RAM that the computer begins to swap excessively, and you cannot increase available memory. The trade-off is slightly longer indexing times, and a busy disk drive.</dd> 
<dt>-l (symbolic links)</dt> 
<dd>Specifying this option tells swish to follow symbolic links when indexing. The configuration file value <b>FollowSymLinks</b> will override the command-line value. <p>The default is not to follow symlinks. A small improvement in indexing time my result from enabling FollowSymLinks since swish does not need to stat every directory and file processed to determine if it is a symbolic link.</p> </dd> 
<dt>-N path (index only newer files)</dt> 
<dd>The &quot;-N&quot; option takes a path to a file, and only files <i>newer</i> than the specified file will be indexed. This is helpful for creating incremental indexes -- that is, indexes that contain just files added since the last full index was created of all files. <p>Example (bad example)</p>  <pre>    swish-e -c config.file -N index.swish-e -f index.new
    </pre> <p>This will index as normal, but only files with a modified date newer than <i>index.swish-e</i> will be indexed.</p> <p>This is a bad example because it uses <i>index.swish-e</i> which one might assume was the date of last indexing. The problem is that files might have been added between the time indexing read the directory and when the <i>index.swish-e</i> file was created -- which can be quite a bit of time for very large indexing jobs.</p> <p>The only solution is to prevent any new file additions while full indexing is running. If this is impossible then it will be slightly better to do this:</p> <p>Full indexing:</p>  <pre>    touch indexing_time.file
    swish-e -c config.file -f index.tmp
    mv index.tmp index.full
    </pre> <p>Incremental indexing:</p>  <pre>    swish-e -c config.file -N indexing_time.file -f index.tmp
    mv index.tmp index.incremental
    </pre> <p>Then search with</p>  <pre>    swish-e -w foo -f index.full index.incremental
    </pre> <p>or merge the indexes</p>  <pre>    swish-e -M index.full index.incremental index.tmp
    mv index.tmp index.swish-e
    swish-e -w foo
    </pre> </dd> 
<dt>-r</dt> 
<dd><b>**incremental index format only**</b> The &quot;-r&quot; option puts swish-e into &quot;removal&quot; mode. Any input files (given with &quot;-i&quot; or the &quot;IndexDir&quot; parameter) are removed from an existing index. <p>Example:</p>  <pre>  swish-e -r -i file.html
    </pre> <p>would remove <i>file.html</i> from the existing index.</p> </dd> 
<dt>-u</dt> 
<dd><b>**incremental index format only**</b> The &quot;-u&quot; option puts swish-e into &quot;update&quot; mode. The timestamp of each input file is compared against the corresponding file in the existing index. If swish-e encounters an input file that either does not exist yet in the index or exists with a timestamp older than the input file, the input file is updated in the index. Any words in the input file that have been added or removed are reflected as such in the index. <p>Example:</p>  <pre>  swish-e -i file.html -u
    </pre> <p>would update the index.swish-e index with the contents of file.html. If file.html was new, it would be added. If file.html already existed in the index, its contents would be updated in the index.</p> </dd> 
<dt>-v [0⎪1⎪2⎪3] (verbosity level)</dt> 
<dd>The &quot;-v&quot; option can take a numerical value from 0 to 3. Specify 0 for completely silent operation and 3 for detailed reports. <p>If no value is given then 1 is assumed. See also <b>IndexReport</b> in the configuration file.</p> <p>Warnings and errors are reported regardless of the verbosity level. In addition, all error and warnings are written to standard out. This is for historical reasons (many scripts exist that parse standard out for error messages).</p> </dd> 
<dt>-W (0⎪1⎪2⎪3) (parser warning level)</dt> 
<dd>If using the libxml2 parser, the default parser warning level is set at 2. Use the &quot;-W&quot; option to override that default. Most often, you might want to turn it off altogether:  <pre>  swish-e -W0 -i path/to/files
    </pre> <p>would fail silently if the parser encountered any errors.</p> </dd>
</dl> <h2>SEARCHING</h2>
<p>The following command line arguments are available when searching with Swish-e. These switches are used to select the index to search, what fields to search, and how and what to print as results.</p>
<p>This section just lists the available command line arguments and their usage. Please see SWISH-SEARCH for detailed searching instructions.</p>
<p><b>Warning</b>: If using Swish-e via a CGI interface, please see CGI Danger!</p>
<p>Security Note: If the swish binary is named <i>swish-search</i> then swish will not allow any operation that would cause swish to write to the index file. <br/>
</p>
<p><b>Searching Command Line Arguments</b></p>
<dl> 
<dt>-w *word1 word2 ...* (query words)</dt> 
<dd>This performs a case-insensitive search using a number of keywords. If no index file to search is specified (via the &quot;-f&quot; switch), swish-e will try to search a file called index.swish-e in the current directory.  <pre>    swish-e -w word
    </pre> <p>Phrase searching is accomplished by placing the quote delimiter (a double-quote by default) around the search phrase.</p>  <pre>    swish-e -w 'word or &quot;this phrase&quot;'
    </pre> <p>Search would should be protected from the shell by quotes. Typically, this is single quotes when running under Unix.</p> <p>Under Windows <i>command.com</i> you may not need to use quotes, but you will need to backslash the quotes used to delimit phrases:</p>  <pre>    swish-e -w \&quot;a phrase\&quot;
    </pre> <p>The phrase delimiter can be set with the &quot;-P&quot; switch.</p> <p>The search may be limited to a <i>MetaName</i>. For example:</p>  <pre>    swish-e -w meta1=(foo or baz)
    </pre> <p>will only search within the <b>meta1</b> tag.</p> <p>Please see SWISH-SEARCH for a description of MetaNames</p> </dd> 
<dt>-f *file1 file2 ...* (index files)</dt> 
<dd>Specifies the index file(s) used while searching. More than one file may be listed, and each file will be searched. If no &quot;-f&quot; switch is specified then the file <i>index.swish-e</i> in the current directory will be used as the index file.</dd> 
<dt>-m *number* (max results)</dt> 
<dd>While searching, this specifies the maximum number of results to return. The default is to return all results. <p>This switch is often used in conjunction with the &quot;-b&quot; switch to return results one page at a time (strongly recommended for large indexes).</p> </dd> 
<dt>-b *number* (beginning result)</dt> 
<dd>Sets the <i>begining</i> search result to return (records are numbered from 1). This switch can be used with the &quot;-m&quot; switch to return results in groups or pages. <p>Example:</p>  <pre>    swish-e -w 'word' -b 1 -m 20    # first 'page'
    swish-e -w 'word' -b 21 -m 20   # second 'page'
    </pre> </dd> 
<dt>-t HBthec (context searching)</dt> 
<dd>The &quot;-t&quot; option allows you to search for words that exist only in specific HTML tags. Each character in the string you specify in the argument to this option represents a different tag in which to search for the word. H means all HEAD tags, B stands for BODY tags, t is all TITLE tags, h is H1 to H6 (header) tags, e is emphasized tags (this may be B, I, EM, or STRONG), and c is HTML comment tags <p>search only in header (&lt;H*&gt;) tags</p>  <pre>    swish-e -w word -t h
    </pre> </dd> 
<dt>-d *string* (delimiter)</dt> 
<dd>Set the delimiter used when printing results. By default, Swish-e separates the output fields by a space, and places double-quotes around the document title. This output may be hard to parse, so it is recommended to use &quot;-d&quot; to specify a character or string used as a separator between fields. <p>The string &quot;dq&quot; means &quot;double-quotes&quot;.</p>  <pre>    swish-e -w word -d ,    # single char
    swish-e -w word -d ::   # string
    swish-e -w word -d '&quot;'  # double quotes under Unix
    swish-e -w word -d \&quot;   # double quotes under Windows
    swish-e -w word -d dq   # double quotes
    </pre> <p>The following control characters may also be specified: &quot;\t \r \n \f&quot;.</p> <p>Warning: This string is passed directly to <i>sprintf()</i> and therefore exposes a securty hole. Do not allow user data to set -d format strings directly.</p> </dd> 
<dt>-P *character*</dt> 
<dd>Sets the delimiter used for phrase searches. The default is double quotes &quot;&quot;&quot;. <p>Some examples under bash: (be careful about you shell metacharacters)</p>  <pre>    swish-e -P ^ -w 'title=^words in a phrase^'
    swish-e -P \' -w &quot;title='words in a pharse&quot;'
    </pre> </dd> 
<dt>-p *property1 property2 ...* (display properties)</dt> 
<dd>This causes swish to print the listed property in the search results. The properties are returned in the order they are listed in the &quot;-p&quot; argument. <p>Properties are defined by the <b>ProperNames</b> directive in the configuration file (see SWISH-CONFIG) and properties must also be defined in <b>MetaNames</b>. Swish stores the text of the meta name as a <i>property</i>, and then will return this text while searching if this option is used.</p> <p>Properties are very useful for returning data included in a source documnet without having to re-read the source document while searching. For example, this could be used to return a short document description. See also see <b>Document Summeries</b> and PropertyNames in SWISH-CONFIG.</p> <p>To return the subject and category properties while indexing.</p>  <pre>    swish-e -w word -p subject category
    </pre> <p>Properties are returned in double quotes. If a property contains a double quote it is HTML escaped (&amp;quot;). See the &quot;-x&quot; switch for a more advanced method of returning a list of properties.</p> <p>NOTE: it is necessary to have indexed with the proper PropertyNames directive in the user config file in order to use this option.</p> </dd> 
<dt>-s *property [asc⎪desc] ...* (sort)</dt> 
<dd>Normally, search results are printed out in order of relevancy, with the most relevant listed first. The &quot;-s&quot; sort switch allows you to sort results in order of a specified <i>property</i>, where a <i>property</i> was defined using the <b>MetaNames</b> and <b>PropertyNames</b> directives during indexing (see SWISH-CONFIG). <p>The string passed can include the strings &quot;asc&quot; and &quot;desc&quot; to specify the sort order, and more than one property may be specified to sort on more than one key.</p> <p>Examples:</p> <p>sort by title property ascending order</p>  <pre>    -s title
    </pre> <p>sort descending by title, ascending by name</p>  <pre>    -s title desc name asc
    </pre> <p>Note: Swish limits sort keys to 100 characters. This limit can be changed by changing MAX_SORT_STRING_LEN in src/config.h and rebuilding swish-e.</p> </dd> 
<dt>-L limit to a range of property values (Limit)</dt> 
<dd><b>This is an experimental feature!</b> <p>The &quot;-L&quot; switch can be used to limit search results to a range of property values</p> <p>Example:</p>  <pre>    swish-e -w foo -L swishtitle a m
    </pre> <p>finds all documents that contain the word &quot;foo&quot;, and where the document's title is in the range of &quot;a&quot; to &quot;m&quot;, inclusive. By default, the case of the property is ignored, but this can be changed by using PropertyNamesCompareCase configuation directive.</p> <p>Limiting may be done with user-defined properties, as well.</p> <p>For example, if you indexed documents that contain a created timestamp in a meta tag:</p>  <pre>    &lt;meta name=&quot;created_on&quot; content=&quot;982648324&quot;&gt;
    </pre> <p>Then you tell Swish that you have a property called &quot;created_on&quot;, and that it's a timestamp.</p>  <pre>    PropertyNamesDate created_on
    </pre> <p>After indexing you will be able to limit documents to a range of timestamps:</p>  <pre>    -w foo -L created_on  946684800 949363199
    </pre> <p>will find documents containing the word foo and that have a created_on date from the start of Jan 1, 2000 to the end of Jan 31, 2000.</p> <p>Note: swish currently does not parse dates; Unix timestamps must be used.</p> <p>Two special formats can be used:</p>  <pre>    -L swishtitle &lt;= m
    -L swishtitle &gt;= m
    </pre> <p>Finds titles less than or equal, or grater than or equal to the letter &quot;m&quot;.</p> <p>This feature will not work with &quot;swishrank&quot; or &quot;swishdbfile&quot; properties.</p> <p>This feature takes advantages of the pre-sorted tables built by swish during indexing to make this feature fast while searching. You should see in the indexing output a line such as:</p>  <pre>   6 properties sorted.
    </pre> <p>That indicates that six pre-sorted tables were built during indexing. By default, all properties are presorted while indexing. What properties are pre-sorted can be controlled by the configuration parameter &quot;PreSortedIndex&quot;.</p> <p>Using the &quot;-L&quot; switch on a property that was not pre-sorted will still work, but may be <i>much</i> slower during searching.</p> <p>Note that the PropertyNamesSortKeyLength setting is used for sorting properties. Using too small a PropertyNamesSortKeyLength could result in -L selecting the wrong properties due to incomplete sorting.</p> <p>This is an experimental feature, and its use and interface are subject to change.</p> </dd> 
<dt>-x formatstring (extended output format)</dt> 
<dd>The &quot;-x&quot; switch defines the output format string. The format string can contain plain text and property names (including swish-defined internal property names) and is used to generate the output for every result. In addition, the output format of the property name can be controlled with C-like printf format strings. This feature overrides the cmdline switches &quot;-d&quot; and &quot;-p&quot;, and a warning will be generated if &quot;-d&quot; or &quot;-p&quot; are used with &quot;-x&quot;. <p>Warning: The format string (fmt) is passed directly to <i>sprintf()</i> and therefore exposes a securty hole. Do not allow user data to set -x format strings directly.</p> <p>For example, to return just the title, one per line, in the search results:</p>  <pre>    swish-e  -w ...   -x '&lt;swishtitle&gt;\n' ...
    </pre> <p>Note: the &quot;\n&quot; may need to be protected from your shell.</p> <p>See also ResultExtFormatName for a way to define <i>named</i> format strings in the swish configuration file.</p> <p><b>Format of &quot;formatstring&quot;:</b></p>  <pre>    &quot;text&lt;propertyname&gt;text&lt;propertyname fmt=propfmtstr&gt;text...&quot;
    </pre> <p>Where <b>propertyname</b> is:</p> </dd>
</dl> <ul> <li>the name of a user property as specified with the config file directive &quot;PropertyNames&quot;</li> <li>the name of a swish Auto property (see below). These properties are defined automatically by swish -- you do not need to specify them with PropertyNames directive. (This may change in the future.)</li>
</ul> <p>propertynames must be placed within &quot;&lt;&quot; and &quot;&gt;&quot;.</p>
<p><b>User properties:</b></p>
<p>Swish-e allows you to specify certain META tags within your documents that can be used as <b>document properties</b>. The contents of any META tag that has been identified as a document property can be returned as part of the search results. Doucment properties must be defined while indexing using the <b>PropertyNames</b> configuration directive (see SWISH-CONFIG).</p>
<p>Examples of user-defined PropertyNames:</p>

<pre>    &lt;keywords&gt;
    &lt;author&gt;
    &lt;deliveredby&gt;
    &lt;reference&gt;
    &lt;id&gt;
</pre>
<p><b>Auto properties:</b></p>
<p>Swish defines a number of &quot;Auto&quot; properties for each document indexed. These are available for output when using the &quot;-x&quot; format.</p>

<pre>    Name               Type     Contents
    --------------     -------  ----------------------------------------------
    swishreccount      Integer  Result record counter
    swishtitle         String   Document title
    swishrank          Integer  Result rank for this hit
    swishdocpath       String   URL or filepath to document
    swishdocsize       Integer  Document size in bytes
    swishlastmodified  Date     Last modified date of document
    swishdescription   String   Description of document (see:StoreDescription)
    swishdbfile        String   Path of swish database indexfile
</pre>
<p>The Auto properties can also be specified using shortcuts:</p>

<pre>    Shortcut    Property Name        
    --------    --------------
      %c        swishreccount
      %d        swishdescription
      %D        swishlastmodified
      %I        swishdbfile
      %p        swishdocpath
      %r        swishrank
      %l        swishdocsize
      %t        swishtitle
</pre>
<p>For example, these are equivalent:</p>

<pre>   -x '&lt;swishrank&gt;:&lt;swishdocpath&gt;:&lt;swishtitle&gt;\n'
   -x '%r:%p:%t\n'
</pre>
<p>Use a double percent sign &quot;%%&quot; to enter a literal percent sign in the output.</p>
<p><b>Formatstrings of properties:</b></p>
<p>Properties listed in an &quot;-x&quot; format string can include format control strings. These &quot;propertyformats&quot; are used to control how the contents of the associated property are printed. Property formats are used like C-language printf formats. The property format is specified by including the attribute &quot;fmt&quot; within the property tag.</p>
<p>Format strings cannot be used with the &quot;%&quot; shortcuts described above.</p>
<p>General syntax:</p>

<pre>    -x '&lt;propertyname fmt=&quot;propfmtstr&quot;&gt;'
</pre>
<p>where &quot;subfmt&quot; controls the output format of &quot;propertyname&quot;.</p>
<p>Examples of property format strings:</p>

<pre>        date type:    &lt;swishlastmodified fmt=&quot;%d.%m.%Y&quot;&gt;
        string type:  &lt;swishtitle fmt=&quot;%-40.35s&quot;&gt;
        integer type: &lt;swishreccount fmt=/%8.8d/&gt;
</pre>
<p>Please see the manual pages for <i><a href="/docs/linux/man/3-strftime/">strftime</a></i>(3) and <i><a href="/docs/linux/man/3-sprintf/">sprintf</a></i>(3) for an explanation of format strings. Note: some versions of strftime do not offer the %s format string (number of seconds since the Epoch), so swish provides a special format string &quot;%ld&quot; to display the number of seconds since the Epoch.</p>
<p>The first character of a property format string defines the delimiter for the format string. For example,</p>

<pre>    -x  &quot;&lt;author  fmt=[%20s]&gt; ...\n&quot;
    -x  &quot;&lt;author  fmt='%20s'&gt; ...\n&quot;
    -x  &quot;&lt;author  fmt=/%20s/&gt; ...\n&quot;
</pre>
<p><b>Standard predefined formats:</b></p>
<p>If you ommit the sub-format, the following formats are used:</p>

<pre>    String type:       &quot;%s&quot;  (like printf char *)
    Integer type:      &quot;%d&quot;  (like printf int)
    Float type:        &quot;%f&quot;  (like printf double) 
    Date type:         &quot;%Y-%m-%d %H:%M:%S&quot; (like strftime)
</pre>
<p><b>Text in &quot;formatstring&quot; or &quot;propfmtstr&quot;:</b></p>
<p>Text will be output as-is in format strings (and property format strings). Special characters can be escaped with a backslash. To get a new line for each result hit, you have to include the Newline-Character &quot;\n&quot; at the end of &quot;fmtstr&quot;.</p>

<pre>    -x &quot;&lt;swishreccount&gt;⎪&lt;swishrank&gt;⎪&lt;swishdocpath&gt;\n&quot;
    -x &quot;Count=&lt;swishreccount&gt;, Rank=&lt;swishrank&gt;\n&quot;
    -x &quot;Title=\&lt;b\&gt;&lt;swishtitle&gt;\&lt;/b\&gt;&quot;
    -x 'Date: &lt;swishlastmodified fmt=&quot;%m/%d/%Y&quot;&gt;\n'
    -x 'Date in seconds: &lt;swishlastmodified fmt=/%ld/&gt;\n'
</pre>
<p><b>Control/Escape charcters:</b></p>
<p>you can use C-like control escapes in the format string:</p>

<pre>   known controls:      \a, \b, \f, \n, \r, \t, \v,
   digit escapes:       \xhexdigits   \0octaldigits
   character escapes:   \anychar
</pre>
<p>Example,</p>

<pre>    swish -x &quot;%c\t%r\t%p\t\&quot;&lt;swishtitle fmt=/%40s/&gt;\&quot;\n&quot;
</pre>
<p><b>Examples of -x format strings:</b></p>

<pre>    -x &quot;%c⎪%r⎪%p⎪%t⎪%D⎪%d\n&quot;
    -x &quot;%c⎪%r⎪%p⎪%t⎪&lt;swishdate fmt=/%A, %d. %B %Y/&gt;⎪%d\n&quot;
    -x &quot;&lt;swishrank&gt;\t&lt;swishdocpath&gt;\t&lt;swishtitle&gt;\t&lt;keywords&gt;\n
    -x &quot;xml_out: \&lt;title\&gt;&lt;swishtitle&gt;\&gt;\&lt;/title\&gt;\n&quot;
    -x &quot;xml_out: &lt;swishtitle fmt='&lt;title&gt;%s&lt;/title&gt;'&gt;\n&quot;
</pre> <dl> 
<dt>-H [0⎪1⎪2⎪3⎪&lt;n&gt;] (header output verbosity)</dt> 
<dd>The &quot;-H n&quot; switch generates extened <i>header</i> output. This is most useful when searching more than one index file at a time by specifying more than one index file with the &quot;-f&quot; switch. &quot;-H 2&quot; will generate a set of headers specific to each index file. This gives access to the settings used to generate each index file. <p>Even when searching a single index file, &quot;-H n&quot; will provided additional information about the index file, how it was indexed, and how swish is interperting the query.</p>  <pre>    -H 0 : print no header information, output only search result entries.
    -H 1 : print standard result header (default).
    -H 2 : print additional header information for each searched index file.
    -H 3 : enhanced header output (e.g. print stopwords).
    -H 9 : print diagnostic information in the header of the results (changed from: C&lt;-v 4&gt;)
    </pre> </dd> 
<dt>-R [0⎪1] (Ranking Scheme)</dt> 
<dd><b>This is an experimental feature!</b> <p>The default ranking scheme in SWISH-E evaluates each word in a query in terms of its frequency and position in each document. The default scheme is 0.</p> <p>New in version 2.4.3 you may optionally select an experimental ranking scheme that, in addition to document frequency and position, uses Inverse Document Frequency (IDF), or the relative frequency of each word across all the indexes being searched, and Relative Density, or the normalization of the frequency of a word in relationship to the number of words in the document.</p> <p><b>NOTE:</b> IgnoreTotalWordCountWhenRanking must be set to <b>no</b> or <b>0</b> in your index(es) for -R 1 to work.</p> <p>Specify -R 1 to turn on IDF ranking. See the API documentation for how to set the ranking scheme in your Perl or C program.</p> </dd>
</dl> <h2>OTHER SWITCHES</h2>
<dl> 
<dt>-V (version)</dt> 
<dd>Print the current version.</dd> 
<dt>-k *letter* (print out keywords)</dt> 
<dd>The &quot;-k&quot; switch is used for testing and will cause swish to print out all keywords in the index beginning with that letter. You may enter &quot;-k '*'&quot; to generate a list of all words indexed by swish.</dd> 
<dt>-D *index file* (debug index)</dt> 
<dd>The -D option is no longer supported in version 2.2.</dd> 
<dt>-T *options* (trace/debug swish)</dt> 
<dd>The -T option is used to print out information that may be helpful when debugging swish-e's operation. This option replaced the &quot;-D&quot; option of previous versions. <p>Running &quot;-T help&quot; will print out a list of available *options*</p> </dd>
</dl> <h2>Merging Index Files</h2>
<p>In previous versions of Swish-e indexing would require a very large amount of memory and the indexing process could be very slow. Merging provided a way to index in chunks and then combine the indexes together into a single index.</p>
<p>Indexing is much faster now and uses much less memory, and with the &quot;-e&quot; switch very little memory is needed to index a large site.</p>
<p>Still, at times it can be useful to merge different index files into one file for searching. This could be because you want to keep separate site indexes and a common one for a global search, or you have separate collections of documents that you wish to search all at one time, but manage separately.</p>
<dl> 
<dt>-M *index1 index2 ... indexN out_index</dt> 
<dd>Merges the indexes specified on the command line -- the last file name entered is the output file. The output index must not exist (otherwise merge will not proceed). <p>Only indexes that were indexed with common settings may be merged. (e.g. don't mix stemming and non-stemming indexes, or indexes with different WordCharacter settings, etc.).</p> <p>Use the &quot;-e&quot; switch while merging to reduce memory usage.</p> <p>Merge generates progress messages regardless of the setting of &quot;-v&quot;.</p> </dd> 
<dt>-c *configuration file*</dt> 
<dd>Specify a configuration file while indexing to add administrative information to the output index file.</dd>
</dl> <h2>Document Info</h2>
<p>$Id: SWISH-RUN.pod 1741 2005-05-17 02:22:40Z karman $</p>
<p>.</p>
