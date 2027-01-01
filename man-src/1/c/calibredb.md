---
title: "calibredb(1)"
name: "calibredb"
section: "1"
letter: "c"
url: "/docs/linux/man/1-calibredb/"
description: "calibredb – calibredb"
---

<p>calibredb – calibredb</p> 
<pre>calibredb command [options] [arguments]
</pre>
<p><b>calibredb</b> is the command line interface to the calibre database. It has several sub-commands, documented below.</p>
<p><b>calibredb</b> can be used to manipulate either a calibre database specified by path or a calibre Content server running either on the local machine or over the internet. You can start a calibre Content server using either the <b>calibre-server</b> program or in the main calibre program click Connect/share  →  Start Content server. Since <b>calibredb</b> can make changes to your calibre libraries, you must setup authentication on the server first. There are two ways to do that:</p> <ul> <li>If you plan to connect only to a server running on the same computer, you can simply use the <b>--enable-local-write</b> option of the Content server, to allow any program, including calibredb, running on the local computer to make changes to your calibre data. When running the server from the main calibre program, this option is in Preferences → Sharing over the net → Advanced. Be careful though, because some browsers, primarily Firefox, allow arbitrary websites to also access local servers. If you use Firefox, it is better to setup username and password, as described below. Local Network Access restriction has still not been implemented as of Firefox v149.</li> <li>If you want to enable access over the internet, then you should setup user accounts on the server and use the <b>--username</b> and <b>--password</b> options to <b>calibredb</b> to give it access. You can setup user authentication for <b>calibre-server</b> by using the <b>--enable-auth</b> option and using <b>--manage-users</b> to create the user accounts. If you are running the server from the main calibre program, use Preferences → Sharing over the net → Require username/password.</li>
</ul>
<p>To connect to a running Content server, pass the URL of the server to the <b>--with-library</b> option, see the documentation of that option for details and examples.</p> <ul> <li>Global Options</li> <li>list</li> <li>add</li>
</ul> <dl> 
<dt>•</dt> 
<dd>Adding From Folders</dd>
</dl>
<ul> <li>remove</li> <li>add_format</li> <li>remove_format</li> <li>show_metadata</li> <li>set_metadata</li> <li>export</li> <li>catalog</li>
</ul> <dl> 
<dt>•</dt> 
<dd>Epub Options</dd>
</dl>
<ul> <li>saved_searches</li> <li>add_custom_column</li> <li>custom_columns</li> <li>remove_custom_column</li> <li>set_custom</li> <li>restore_database</li> <li>check_library</li> <li>list_categories</li> <li>backup_metadata</li> <li>clone</li> <li>embed_metadata</li> <li>search</li> <li>fts_index</li> <li>fts_search</li>
</ul><h2>GLOBAL OPTIONS</h2> <dl> 
<dt><b>--help, -h</b></dt> 
<dd>show this help message and exit</dd>
</dl><dl> 
<dt><b>--library-path, --with-library</b></dt> 
<dd>Path to the calibre library. Default is to use the path stored in the settings. You can also connect to a calibre Content server to perform actions on remote libraries. To do so use a URL of the form: &lt;http://hostname:port/#library_id&gt; for example, &lt;http://localhost:8080/#mylibrary&gt;. library_id is the library id of the library you want to connect to on the Content server. You can use the special library_id value of - to get a list of library ids available on the server. For details on how to setup access via a Content server, see &lt;https://manual.calibre-ebook.com/generated/en/calibredb.html&gt;.</dd>
</dl><dl> 
<dt><b>--password</b></dt> 
<dd>Password for connecting to a calibre Content server. To read the password from standard input, use the special value: &lt;stdin&gt;. To read the password from a file, use: &lt;f:/path/to/file&gt; (i.e. &lt;f: followed by the full path to the file and a trailing &gt;). The angle brackets in the above are required, remember to escape them or use quotes for your shell.</dd>
</dl><dl> 
<dt><b>--timeout</b></dt> 
<dd>The timeout, in seconds, when connecting to a calibre library over the network. The default is two minutes.</dd>
</dl><dl> 
<dt><b>--username</b></dt> 
<dd>Username for connecting to a calibre Content server</dd>
</dl><dl> 
<dt><b>--version</b></dt> 
<dd>show program<b>'</b>s version number and exit</dd>
</dl><h2>LIST</h2> 
<pre>calibredb list [options]
</pre>
<p>List the books available in the calibre database.</p>
<p>Whenever you pass arguments to calibredb that have spaces in them, enclose the arguments in quotation marks. For example: &quot;/some path/with spaces&quot;</p> <dl> 
<dt><b>--ascending</b></dt> 
<dd>Sort results in ascending order</dd>
</dl><dl> 
<dt><b>--fields, -f</b></dt> 
<dd>The fields to display when listing books in the database. Should be a comma separated list of fields. Available fields: author_sort, authors, comments, cover, formats, identifiers, isbn, languages, last_modified, pubdate, publisher, rating, series, series_index, size, tags, template, timestamp, title, uuid Default: title,authors. The special field <b>&quot;</b>all<b>&quot;</b> can be used to select all fields. In addition to the builtin fields above, custom fields are also available as *field_name, for example, for a custom field #rating, use the name: *rating</dd>
</dl><dl> 
<dt><b>--for-machine</b></dt> 
<dd>Generate output in JSON format, which is more suitable for machine parsing. Causes the line width and separator options to be ignored.</dd>
</dl><dl> 
<dt><b>--limit</b></dt> 
<dd>The maximum number of results to display. Default: all</dd>
</dl><dl> 
<dt><b>--line-width, -w</b></dt> 
<dd>The maximum width of a single line in the output. Defaults to detecting screen size.</dd>
</dl><dl> 
<dt><b>--prefix</b></dt> 
<dd>The prefix for all file paths. Default is the absolute path to the library folder.</dd>
</dl><dl> 
<dt><b>--search, -s</b></dt> 
<dd>Filter the results by the search query. For the format of the search query, please see the search related documentation in the User Manual. Default is to do no filtering.</dd>
</dl><dl> 
<dt><b>--separator</b></dt> 
<dd>The string used to separate fields. Default is a space.</dd>
</dl><dl> 
<dt><b>--sort-by</b></dt> 
<dd>The field by which to sort the results. You can specify multiple fields by separating them with commas. Available fields: author_sort, authors, comments, cover, formats, identifiers, isbn, languages, last_modified, pubdate, publisher, rating, series, series_index, size, tags, template, timestamp, title, uuid Default: id. In addition to the builtin fields above, custom fields are also available as *field_name, for example, for a custom field #rating, use the name: *rating</dd>
</dl><dl> 
<dt><b>--template</b></dt> 
<dd>The template to run if <b>&quot;</b>template<b>&quot;</b> is in the field list. Note that templates are ignored while connecting to a calibre server. Default: None</dd>
</dl><dl> 
<dt><b>--template_file, -t</b></dt> 
<dd>Path to a file containing the template to run if <b>&quot;</b>template<b>&quot;</b> is in the field list. Default: None</dd>
</dl><dl> 
<dt><b>--template_heading</b></dt> 
<dd>Heading for the template column. Default: template. This option is ignored if the option <b>--for-machine</b> is set</dd>
</dl><h2>ADD</h2> 
<pre>calibredb add [options] file1 file2 file3 ...
</pre>
<p>Add the specified files as books to the database. You can also specify folders, see the folder related options below.</p>
<p>Whenever you pass arguments to calibredb that have spaces in them, enclose the arguments in quotation marks. For example: &quot;/some path/with spaces&quot;</p> <dl> 
<dt><b>--authors, -a</b></dt> 
<dd>Set the authors of the added book(s)</dd>
</dl><dl> 
<dt><b>--automerge, -m</b></dt> 
<dd>If books with similar titles and authors are found, merge the incoming formats (files) automatically into existing book records. A value of <b>&quot;</b>ignore<b>&quot;</b> means duplicate formats are discarded. A value of <b>&quot;</b>overwrite<b>&quot;</b> means duplicate formats in the library are overwritten with the newly added files. A value of <b>&quot;</b>new_record<b>&quot;</b> means duplicate formats are placed into a new book record.</dd>
</dl><dl> 
<dt><b>--cover, -c</b></dt> 
<dd>Path to the cover to use for the added book</dd>
</dl><dl> 
<dt><b>--duplicates, -d</b></dt> 
<dd>Add books to database even if they already exist. Comparison is done based on book titles and authors. Note that the <b>--automerge</b> option takes precedence.</dd>
</dl><dl> 
<dt><b>--empty, -e</b></dt> 
<dd>Add an empty book (a book with no formats)</dd>
</dl><dl> 
<dt><b>--identifier, -I</b></dt> 
<dd>Set the identifiers for this book, e.g. -I asin:XXX -I isbn:YYY</dd>
</dl><dl> 
<dt><b>--isbn, -i</b></dt> 
<dd>Set the ISBN of the added book(s)</dd>
</dl><dl> 
<dt><b>--languages, -l</b></dt> 
<dd>A comma separated list of languages (best to use ISO639 language codes, though some language names may also be recognized)</dd>
</dl><dl> 
<dt><b>--series, -s</b></dt> 
<dd>Set the series of the added book(s)</dd>
</dl><dl> 
<dt><b>--series-index, -S</b></dt> 
<dd>Set the series number of the added book(s)</dd>
</dl><dl> 
<dt><b>--tags, -T</b></dt> 
<dd>Set the tags of the added book(s)</dd>
</dl><dl> 
<dt><b>--title, -t</b></dt> 
<dd>Set the title of the added book(s)</dd>
</dl><h3>Adding From Folders</h3>
<p>Options to control the adding of books from folders. By default only files that have extensions of known e-book file types are added.</p> <dl> 
<dt><b>--add</b></dt> 
<dd>A filename (glob) pattern, files matching this pattern will be added when scanning folders for files, even if they are not of a known e-book file type. Can be specified multiple times for multiple patterns.</dd>
</dl><dl> 
<dt><b>--ignore</b></dt> 
<dd>A filename (glob) pattern, files matching this pattern will be ignored when scanning folders for files. Can be specified multiple times for multiple patterns. For example: *.pdf will ignore all PDF files</dd>
</dl><dl> 
<dt><b>--one-book-per-directory, -1</b></dt> 
<dd>Assume that each folder has only a single logical book and that all files in it are different e-book formats of that book</dd>
</dl><dl> 
<dt><b>--recurse, -r</b></dt> 
<dd>Process folders recursively</dd>
</dl><h2>REMOVE</h2> 
<pre>calibredb remove ids
</pre>
<p>Remove the books identified by ids from the database. ids should be a comma separated list of id numbers (you can get id numbers by using the search command). For example, 23,34,57-85 (when specifying a range, the last number in the range is not included).</p>
<p>Whenever you pass arguments to calibredb that have spaces in them, enclose the arguments in quotation marks. For example: &quot;/some path/with spaces&quot;</p> <dl> 
<dt><b>--permanent</b></dt> 
<dd>Do not use the Recycle Bin</dd>
</dl><h2>ADD_FORMAT</h2> 
<pre>calibredb add_format [options] id ebook_file
</pre>
<p>Add the e-book in ebook_file to the available formats for the logical book identified by id. You can get id by using the search command. If the format already exists, it is replaced, unless the do not replace option is specified.</p>
<p>Whenever you pass arguments to calibredb that have spaces in them, enclose the arguments in quotation marks. For example: &quot;/some path/with spaces&quot;</p> <dl> 
<dt><b>--as-extra-data-file</b></dt> 
<dd>Add the file as an extra data file to the book, not an ebook format</dd>
</dl><dl> 
<dt><b>--dont-replace</b></dt> 
<dd>Do not replace the format if it already exists</dd>
</dl><h2>REMOVE_FORMAT</h2> 
<pre>calibredb remove_format [options] id fmt
</pre>
<p>Remove the format fmt from the logical book identified by id. You can get id by using the search command. fmt should be a file extension like LRF or TXT or EPUB. If the logical book does not have fmt available, do nothing.</p>
<p>Whenever you pass arguments to calibredb that have spaces in them, enclose the arguments in quotation marks. For example: &quot;/some path/with spaces&quot;</p> <h2>SHOW_METADATA</h2> 
<pre>calibredb show_metadata [options] id
</pre>
<p>Show the metadata stored in the calibre database for the book identified by id. id is an id number from the search command.</p>
<p>Whenever you pass arguments to calibredb that have spaces in them, enclose the arguments in quotation marks. For example: &quot;/some path/with spaces&quot;</p> <dl> 
<dt><b>--as-opf</b></dt> 
<dd>Print metadata in OPF form (XML)</dd>
</dl><h2>SET_METADATA</h2> 
<pre>calibredb set_metadata [options] book_id [/path/to/metadata.opf]
</pre>
<p>Set the metadata stored in the calibre database for the book identified by book_id from the OPF file metadata.opf. book_id is a book id number from the search command. You can get a quick feel for the OPF format by using the --as-opf switch to the show_metadata command. You can also set the metadata of individual fields with the --field option. If you use the --field option, there is no need to specify an OPF file.</p>
<p>Whenever you pass arguments to calibredb that have spaces in them, enclose the arguments in quotation marks. For example: &quot;/some path/with spaces&quot;</p> <dl> 
<dt><b>--field, -f</b></dt> 
<dd>The field to set. Format is field_name:value, for example: <b>--field</b> tags:tag1,tag2. Use <b>--list-fields</b> to get a list of all field names. You can specify this option multiple times to set multiple fields. Note: For languages you must use the ISO639 language codes (e.g. en for English, fr for French and so on). For identifiers, the syntax is <b>--field</b> identifiers:isbn:XXXX,doi:YYYYY. For boolean (yes/no) fields use true and false or yes and no.</dd>
</dl><dl> 
<dt><b>--list-fields, -l</b></dt> 
<dd>List the metadata field names that can be used with the <b>--field</b> option</dd>
</dl><h2>EXPORT</h2> 
<pre>calibredb export [options] ids
</pre>
<p>Export the books specified by ids (a comma separated list) to the filesystem. The <b>export</b> operation saves all formats of the book, its cover and metadata (in an OPF file). Any extra data files associated with the book are also saved. You can get id numbers from the search command.</p>
<p>Whenever you pass arguments to calibredb that have spaces in them, enclose the arguments in quotation marks. For example: &quot;/some path/with spaces&quot;</p> <dl> 
<dt><b>--all</b></dt> 
<dd>Export all books in database, ignoring the list of ids.</dd>
</dl><dl> 
<dt><b>--dont-asciiize</b></dt> 
<dd>Have calibre convert all non English characters into English equivalents for the file names. This is useful if saving to a legacy filesystem without full support for Unicode filenames. Specifying this switch will turn this behavior off.</dd>
</dl><dl> 
<dt><b>--dont-save-cover</b></dt> 
<dd>Normally, calibre will save the cover in a separate file along with the actual e-book files. Specifying this switch will turn this behavior off.</dd>
</dl><dl> 
<dt><b>--dont-save-extra-files</b></dt> 
<dd>Save any data files associated with the book when saving the book Specifying this switch will turn this behavior off.</dd>
</dl><dl> 
<dt><b>--dont-update-metadata</b></dt> 
<dd>Normally, calibre will update the metadata in the saved files from what is in the calibre library. Makes saving to disk slower. Specifying this switch will turn this behavior off.</dd>
</dl><dl> 
<dt><b>--dont-write-opf</b></dt> 
<dd>Normally, calibre will write the metadata into a separate OPF file along with the actual e-book files. Specifying this switch will turn this behavior off.</dd>
</dl><dl> 
<dt><b>--formats</b></dt> 
<dd>Comma separated list of formats to save for each book. By default all available formats are saved.</dd>
</dl><dl> 
<dt><b>--progress</b></dt> 
<dd>Report progress</dd>
</dl><dl> 
<dt><b>--replace-whitespace</b></dt> 
<dd>Replace whitespace with underscores.</dd>
</dl><dl> 
<dt><b>--single-dir</b></dt> 
<dd>Export all books into a single folder</dd>
</dl><dl> 
<dt><b>--template</b></dt> 
<dd>The template to control the filename and folder structure of the saved files. Default is <b>&quot;</b>{author_sort}/{title}/{title} - {authors}<b>&quot;</b> which will save books into a per-author subfolder with filenames containing title and author. Available controls are: {author_sort, authors, id, isbn, languages, last_modified, pages, pubdate, publisher, rating, series, series_index, tags, timestamp, title}</dd>
</dl><dl> 
<dt><b>--timefmt</b></dt> 
<dd>The format in which to display dates. %d - day, %b - month, %m - month number, %Y - year. Default is: %b, %Y</dd>
</dl><dl> 
<dt><b>--to-dir</b></dt> 
<dd>Export books to the specified folder. Default is .</dd>
</dl><dl> 
<dt><b>--to-lowercase</b></dt> 
<dd>Convert paths to lowercase.</dd>
</dl><h2>CATALOG</h2> 
<pre>calibredb catalog /path/to/destination.(csv|epub|mobi|xml...) [options]
</pre>
<p>Export a <b>catalog</b> in format specified by path/to/destination extension. Options control how entries are displayed in the generated <b>catalog</b> output. Note that different <b>catalog</b> formats support different sets of options. To see the different options, specify the name of the output file and then the --help option.</p>
<p>Whenever you pass arguments to calibredb that have spaces in them, enclose the arguments in quotation marks. For example: &quot;/some path/with spaces&quot;</p> <dl> 
<dt><b>--ids, -i</b></dt> 
<dd>Comma-separated list of database IDs to catalog. If declared, <b>--search</b> is ignored. Default: all</dd>
</dl><dl> 
<dt><b>--search, -s</b></dt> 
<dd>Filter the results by the search query. For the format of the search query, please see the search-related documentation in the User Manual. Default: no filtering</dd>
</dl><dl> 
<dt><b>--verbose, -v</b></dt> 
<dd>Show detailed output information. Useful for debugging</dd>
</dl><h3>Epub Options</h3> <dl> 
<dt><b>--catalog-title</b></dt> 
<dd>Title of generated catalog used as title in metadata. Default: <b>'</b>My Books<b>'</b> Applies to: AZW3, EPUB, MOBI output formats</dd>
</dl><dl> 
<dt><b>--cross-reference-authors</b></dt> 
<dd>Create cross-references in Authors section for books with multiple authors. Default: <b>'</b>False<b>'</b> Applies to: AZW3, EPUB, MOBI output formats</dd>
</dl><dl> 
<dt><b>--debug-pipeline</b></dt> 
<dd>Save the output from different stages of the conversion pipeline to the specified folder. Useful if you are unsure at which stage of the conversion process a bug is occurring. Default: <b>'</b>None<b>'</b> Applies to: AZW3, EPUB, MOBI output formats</dd>
</dl><dl> 
<dt><b>--exclude-genre</b></dt> 
<dd>Regex describing tags to exclude as genres. Default: <b>'</b>[.+]|^+$<b>'</b> excludes bracketed tags, e.g. <b>'</b>[Project Gutenberg]<b>'</b>, and <b>'</b>+<b>'</b>, the default tag for read books. Applies to: AZW3, EPUB, MOBI output formats</dd>
</dl><dl> 
<dt><b>--exclusion-rules</b></dt> 
<dd>Specifies the rules used to exclude books from the generated catalog. The model for an exclusion rule is either (<b>'</b>&lt;rule name&gt;<b>'</b>,<b>'</b>Tags<b>'</b>,<b>'</b>&lt;comma-separated list of tags&gt;<b>'</b>) or (<b>'</b>&lt;rule name&gt;<b>'</b>,<b>'</b>&lt;custom column&gt;<b>'</b>,<b>'</b>&lt;pattern&gt;<b>'</b>). For example: ((<b>'</b>Archived books<b>'</b>,<b>'</b>#status<b>'</b>,<b>'</b>Archived<b>'</b>),) will exclude a book with a value of <b>'</b>Archived<b>'</b> in the custom column <b>'</b>status<b>'</b>. When multiple rules are defined, all rules will be applied. Default: <b>&quot;</b>((<b>'</b>Catalogs<b>'</b>,<b>'</b>Tags<b>'</b>,<b>'</b>Catalog<b>'</b>),)<b>&quot;</b> Applies to: AZW3, EPUB, MOBI output formats</dd>
</dl><dl> 
<dt><b>--generate-authors</b></dt> 
<dd>Include <b>'</b>Authors<b>'</b> section in catalog. Default: <b>'</b>False<b>'</b> Applies to: AZW3, EPUB, MOBI output formats</dd>
</dl><dl> 
<dt><b>--generate-descriptions</b></dt> 
<dd>Include <b>'</b>Descriptions<b>'</b> section in catalog. Default: <b>'</b>False<b>'</b> Applies to: AZW3, EPUB, MOBI output formats</dd>
</dl><dl> 
<dt><b>--generate-genres</b></dt> 
<dd>Include <b>'</b>Genres<b>'</b> section in catalog. Default: <b>'</b>False<b>'</b> Applies to: AZW3, EPUB, MOBI output formats</dd>
</dl><dl> 
<dt><b>--generate-recently-added</b></dt> 
<dd>Include <b>'</b>Recently Added<b>'</b> section in catalog. Default: <b>'</b>False<b>'</b> Applies to: AZW3, EPUB, MOBI output formats</dd>
</dl><dl> 
<dt><b>--generate-series</b></dt> 
<dd>Include <b>'</b>Series<b>'</b> section in catalog. Default: <b>'</b>False<b>'</b> Applies to: AZW3, EPUB, MOBI output formats</dd>
</dl><dl> 
<dt><b>--generate-titles</b></dt> 
<dd>Include <b>'</b>Titles<b>'</b> section in catalog. Default: <b>'</b>False<b>'</b> Applies to: AZW3, EPUB, MOBI output formats</dd>
</dl><dl> 
<dt><b>--genre-source-field</b></dt> 
<dd>Source field for <b>'</b>Genres<b>'</b> section. Default: <b>'</b>Tags<b>'</b> Applies to: AZW3, EPUB, MOBI output formats</dd>
</dl><dl> 
<dt><b>--header-note-source-field</b></dt> 
<dd>Custom field containing note text to insert in Description header. Default: <b>'</b><b>'</b> Applies to: AZW3, EPUB, MOBI output formats</dd>
</dl><dl> 
<dt><b>--merge-comments-rule</b></dt> 
<dd>#&lt;custom field&gt;:[before|after]:[True|False] specifying: &lt;custom field&gt; Custom field containing notes to merge with comments [before|after] Placement of notes with respect to comments [True|False] - A horizontal rule is inserted between notes and comments Default: <b>'</b>::<b>'</b> Applies to: AZW3, EPUB, MOBI output formats</dd>
</dl><dl> 
<dt><b>--output-profile</b></dt> 
<dd>Specifies the output profile. In some cases, an output profile is required to optimize the catalog for the device. For example, <b>'</b>kindle<b>'</b> or <b>'</b>kindle_dx<b>'</b> creates a structured Table of Contents with Sections and Articles. Default: <b>'</b>None<b>'</b> Applies to: AZW3, EPUB, MOBI output formats</dd>
</dl><dl> 
<dt><b>--prefix-rules</b></dt> 
<dd>Specifies the rules used to include prefixes indicating read books, wishlist items and other user-specified prefixes. The model for a prefix rule is (<b>'</b>&lt;rule name&gt;<b>'</b>,<b>'</b>&lt;source field&gt;<b>'</b>,<b>'</b>&lt;pattern&gt;<b>'</b>,<b>'</b>&lt;prefix&gt;<b>'</b>). When multiple rules are defined, the first matching rule will be used. Default: <b>&quot;</b>((<b>'</b>Read books<b>'</b>,<b>'</b>tags<b>'</b>,<b>'</b>+<b>'</b>,<b>'</b>✓<b>'</b>),(<b>'</b>Wishlist item<b>'</b>,<b>'</b>tags<b>'</b>,<b>'</b>Wishlist<b>'</b>,<b>'</b>×<b>'</b>))<b>&quot;</b> Applies to: AZW3, EPUB, MOBI output formats</dd>
</dl><dl> 
<dt><b>--preset</b></dt> 
<dd>Use a named preset created with the GUI catalog builder. A preset specifies all settings for building a catalog. Default: <b>'</b>None<b>'</b> Applies to: AZW3, EPUB, MOBI output formats</dd>
</dl><dl> 
<dt><b>--thumb-width</b></dt> 
<dd>Size hint (in inches) for book covers in catalog. Range: 1.0 - 2.0 Default: <b>'</b>1.0<b>'</b> Applies to: AZW3, EPUB, MOBI output formats</dd>
</dl><dl> 
<dt><b>--use-existing-cover</b></dt> 
<dd>Replace existing cover when generating the catalog. Default: <b>'</b>False<b>'</b> Applies to: AZW3, EPUB, MOBI output formats</dd>
</dl><h2>SAVED_SEARCHES</h2> 
<pre>calibredb saved_searches [options] (list|add|remove)
</pre>
<p>Manage the saved searches stored in this database. If you try to add a query with a name that already exists, it will be replaced.</p>
<p>Syntax for adding:</p>
<p>calibredb <b>saved_searches</b> add search_name search_expression</p>
<p>Syntax for removing:</p>
<p>calibredb <b>saved_searches</b> remove search_name</p>
<p>Whenever you pass arguments to calibredb that have spaces in them, enclose the arguments in quotation marks. For example: &quot;/some path/with spaces&quot;</p> <h2>ADD_CUSTOM_COLUMN</h2> 
<pre>calibredb add_custom_column [options] label name datatype
</pre>
<p>Create a custom column. label is the machine friendly name of the column. Should not contain spaces or colons. name is the human friendly name of the column. datatype is one of: bool, comments, composite, datetime, enumeration, float, int, rating, series, text</p>
<p>Whenever you pass arguments to calibredb that have spaces in them, enclose the arguments in quotation marks. For example: &quot;/some path/with spaces&quot;</p> <dl> 
<dt><b>--display</b></dt> 
<dd>A dictionary of options to customize how the data in this column will be interpreted. This is a JSON string. For enumeration columns, use <b>--display</b><b>&quot;</b>{\ <b>&quot;</b>enum_values\ <b>&quot;</b>:[\ <b>&quot;</b>val1\ <b>&quot;</b>, \ <b>&quot;</b>val2\ <b>&quot;</b>]}<b>&quot;</b> There are many options that can go into the display variable.The options by column type are: composite: composite_template, composite_sort, make_category,contains_html, use_decorations datetime: date_format enumeration: enum_values, enum_colors, use_decorations int, float: number_format text: is_names, use_decorations The best way to find legal combinations is to create a custom column of the appropriate type in the GUI then look at the backup OPF for a book (ensure that a new OPF has been created since the column was added). You will see the JSON for the <b>&quot;</b>display<b>&quot;</b> for the new column in the OPF.</dd>
</dl><dl> 
<dt><b>--is-multiple</b></dt> 
<dd>This column stores tag like data (i.e. multiple comma separated values). Only applies if datatype is text.</dd>
</dl><h2>CUSTOM_COLUMNS</h2> 
<pre>calibredb custom_columns [options]
</pre>
<p>List available custom columns. Shows column labels and ids.</p>
<p>Whenever you pass arguments to calibredb that have spaces in them, enclose the arguments in quotation marks. For example: &quot;/some path/with spaces&quot;</p> <dl> 
<dt><b>--details, -d</b></dt> 
<dd>Show details for each column.</dd>
</dl><h2>REMOVE_CUSTOM_COLUMN</h2> 
<pre>calibredb remove_custom_column [options] label
</pre>
<p>Remove the custom column identified by label. You can see available columns with the custom_columns command.</p>
<p>Whenever you pass arguments to calibredb that have spaces in them, enclose the arguments in quotation marks. For example: &quot;/some path/with spaces&quot;</p> <dl> 
<dt><b>--force, -f</b></dt> 
<dd>Do not ask for confirmation</dd>
</dl><h2>SET_CUSTOM</h2> 
<pre>calibredb set_custom [options] column id value
</pre>
<p>Set the value of a custom column for the book identified by id. You can get a list of ids using the search command. You can get a list of custom column names using the custom_columns command.</p>
<p>Whenever you pass arguments to calibredb that have spaces in them, enclose the arguments in quotation marks. For example: &quot;/some path/with spaces&quot;</p> <dl> 
<dt><b>--append, -a</b></dt> 
<dd>If the column stores multiple values, append the specified values to the existing ones, instead of replacing them.</dd>
</dl><h2>RESTORE_DATABASE</h2> 
<pre>calibredb restore_database [options]
</pre>
<p>Restore this database from the metadata stored in OPF files in each folder of the calibre library. This is useful if your metadata.db file has been corrupted.</p>
<p>WARNING: This command completely regenerates your database. You will lose all saved searches, user categories, plugboards, stored per-book conversion settings, and custom recipes. Restored metadata will only be as accurate as what is found in the OPF files.</p>
<p>Whenever you pass arguments to calibredb that have spaces in them, enclose the arguments in quotation marks. For example: &quot;/some path/with spaces&quot;</p> <dl> 
<dt><b>--really-do-it, -r</b></dt> 
<dd>Really do the recovery. The command will not run unless this option is specified.</dd>
</dl><h2>CHECK_LIBRARY</h2> 
<pre>calibredb check_library [options]
</pre>
<p>Perform some checks on the filesystem representing a library. Reports are invalid_titles, extra_titles, invalid_authors, extra_authors, missing_formats, extra_formats, extra_files, missing_covers, extra_covers, malformed_formats, malformed_paths, failed_folders</p>
<p>Whenever you pass arguments to calibredb that have spaces in them, enclose the arguments in quotation marks. For example: &quot;/some path/with spaces&quot;</p> <dl> 
<dt><b>--csv, -c</b></dt> 
<dd>Output in CSV</dd>
</dl><dl> 
<dt><b>--ignore_extensions, -e</b></dt> 
<dd>Comma-separated list of extensions to ignore. Default: all</dd>
</dl><dl> 
<dt><b>--ignore_names, -n</b></dt> 
<dd>Comma-separated list of names to ignore. Default: all</dd>
</dl><dl> 
<dt><b>--report, -r</b></dt> 
<dd>Comma-separated list of reports. Default: all</dd>
</dl><dl> 
<dt><b>--vacuum-fts-db</b></dt> 
<dd>Vacuum the full text search database. This can be very slow and memory intensive, depending on the size of the database.</dd>
</dl><h2>LIST_CATEGORIES</h2> 
<pre>calibredb list_categories [options]
</pre>
<p>Produce a report of the category information in the database. The information is the equivalent of what is shown in the Tag browser.</p>
<p>Whenever you pass arguments to calibredb that have spaces in them, enclose the arguments in quotation marks. For example: &quot;/some path/with spaces&quot;</p> <dl> 
<dt><b>--categories, -r</b></dt> 
<dd>Comma-separated list of category lookup names. Default: all</dd>
</dl><dl> 
<dt><b>--csv, -c</b></dt> 
<dd>Output in CSV</dd>
</dl><dl> 
<dt><b>--dialect</b></dt> 
<dd>The type of CSV file to produce. Choices: excel, excel-tab, unix</dd>
</dl><dl> 
<dt><b>--item_count, -i</b></dt> 
<dd>Output only the number of items in a category instead of the counts per item within the category</dd>
</dl><dl> 
<dt><b>--width, -w</b></dt> 
<dd>The maximum width of a single line in the output. Defaults to detecting screen size.</dd>
</dl><h2>BACKUP_METADATA</h2> 
<pre>calibredb backup_metadata [options]
</pre>
<p>Backup the metadata stored in the database into individual OPF files in each books folder. This normally happens automatically, but you can run this command to force re-generation of the OPF files, with the --all option.</p>
<p>Note that there is normally no need to do this, as the OPF files are backed up automatically, every time metadata is changed.</p>
<p>Whenever you pass arguments to calibredb that have spaces in them, enclose the arguments in quotation marks. For example: &quot;/some path/with spaces&quot;</p> <dl> 
<dt><b>--all</b></dt> 
<dd>Normally, this command only operates on books that have out of date OPF files. This option makes it operate on all books.</dd>
</dl><h2>CLONE</h2> 
<pre>calibredb clone path/to/new/library
</pre>
<p>Create a <b>clone</b> of the current library. This creates a new, empty library that has all the same custom columns, Virtual libraries and other settings as the current library.</p>
<p>The cloned library will contain no books. If you want to create a full duplicate, including all books, then simply use your filesystem tools to copy the library folder.</p>
<p>Whenever you pass arguments to calibredb that have spaces in them, enclose the arguments in quotation marks. For example: &quot;/some path/with spaces&quot;</p> <h2>EMBED_METADATA</h2> 
<pre>calibredb embed_metadata [options] book_id
</pre>
<p>Update the metadata in the actual book files stored in the calibre library from the metadata in the calibre database. Normally, metadata is updated only when exporting files from calibre, this command is useful if you want the files to be updated in place. Note that different file formats support different amounts of metadata. You can use the special value 'all' for book_id to update metadata in all books. You can also specify many book ids separated by spaces and id ranges separated by hyphens. For example: calibredb <b>embed_metadata</b> 1 2 10-15 23</p>
<p>Whenever you pass arguments to calibredb that have spaces in them, enclose the arguments in quotation marks. For example: &quot;/some path/with spaces&quot;</p> <dl> 
<dt><b>--only-formats, -f</b></dt> 
<dd>Only update metadata in files of the specified format. Specify it multiple times for multiple formats. By default, all formats are updated.</dd>
</dl><h2>SEARCH</h2> 
<pre>calibredb search [options] search expression
</pre>
<p>Search the library for the specified <b>search</b> term, returning a comma separated list of book ids matching the <b>search</b> expression. The output format is useful to feed into other commands that accept a list of ids as input.</p>
<p>The <b>search</b> expression can be anything from calibre's powerful <b>search</b> query language, for example: calibredb <b>search</b> author:asimov 'title:&quot;i robot&quot;'</p>
<p>Whenever you pass arguments to calibredb that have spaces in them, enclose the arguments in quotation marks. For example: &quot;/some path/with spaces&quot;</p> <dl> 
<dt><b>--limit, -l</b></dt> 
<dd>The maximum number of results to return. Default is all results.</dd>
</dl><h2>FTS_INDEX</h2> 
<pre>calibredb fts_index [options] enable/disable/status/reindex
</pre>
<p>Control the Full text search indexing process.</p> <dl> 
<dt><b>enable</b></dt> 
<dd>Turns on FTS indexing for this library</dd> 
<dt><b>disable</b></dt> 
<dd>Turns off FTS indexing for this library</dd> 
<dt><b>status</b></dt> 
<dd>Shows the current indexing status</dd> 
<dt><b>reindex</b></dt> 
<dd>Can be used to re-index either particular books or the entire library. To re-index particular books specify the book ids as additional arguments after the reindex command. If no book ids are specified the entire library is re-indexed.</dd>
</dl><p>Whenever you pass arguments to calibredb that have spaces in them, enclose the arguments in quotation marks. For example: &quot;/some path/with spaces&quot;</p> <dl> 
<dt><b>--indexing-speed</b></dt> 
<dd>The speed of indexing. Use fast for fast indexing using all your computers resources and slow for less resource intensive indexing. Note that the speed is reset to slow after every invocation.</dd>
</dl><dl> 
<dt><b>--wait-for-completion</b></dt> 
<dd>Wait till all books are indexed, showing indexing progress periodically</dd>
</dl><h2>FTS_SEARCH</h2> 
<pre>calibredb fts_search [options] search expression
</pre>
<p>Do a full text search on the entire library or a subset of it.</p>
<p>Whenever you pass arguments to calibredb that have spaces in them, enclose the arguments in quotation marks. For example: &quot;/some path/with spaces&quot;</p> <dl> 
<dt><b>--do-not-match-on-related-words</b></dt> 
<dd>Only match on exact words not related words. So correction will not match correcting.</dd>
</dl><dl> 
<dt><b>--include-snippets</b></dt> 
<dd>Include snippets of the text surrounding each match. Note that this makes searching much slower.</dd>
</dl><dl> 
<dt><b>--indexing-threshold</b></dt> 
<dd>How much of the library must be indexed before searching is allowed, as a percentage. Defaults to 90</dd>
</dl><dl> 
<dt><b>--match-end-marker</b></dt> 
<dd>The marker used to indicate the end of a matched word inside a snippet</dd>
</dl><dl> 
<dt><b>--match-start-marker</b></dt> 
<dd>The marker used to indicate the start of a matched word inside a snippet</dd>
</dl><dl> 
<dt><b>--output-format</b></dt> 
<dd>The format to output the search results in. Either <b>&quot;</b>text<b>&quot;</b> for plain text or <b>&quot;</b>json<b>&quot;</b> for JSON output.</dd>
</dl><dl> 
<dt><b>--restrict-to</b></dt> 
<dd>Restrict the searched books, either using a search expression or ids. For example: ids:1,2,3 to restrict by ids or search:tag:foo to restrict to books having the tag foo.</dd>
</dl><h2>Author</h2>
<p>Kovid Goyal</p> <h2>Copyright</h2>
<p>Kovid Goyal</p>
