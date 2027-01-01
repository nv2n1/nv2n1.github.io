---

title: "publican(1)"
name: "publican"
section: "1"
letter: "p"
url: "/docs/linux/man/1-publican/"
description: "publican – a DocBook XML publishing tool."
---

<p>publican – a DocBook XML publishing tool.</p> <h2>VERSION</h2>
<p>This document describes publican version 4.0</p> <h2>SYNOPSIS</h2>
<p>publican &lt;command options&gt;</p><p>publican &lt;action&gt; &lt;action options&gt;</p><p>Command Options</p><pre><code>    --help              Display help message
    --man               Display the man page
    --help_actions      Display a list of valid actions
    -v                  Display the version of Publican</code></pre><p>Valid actions are:</p><pre><code>    add_revision  Add an entry to the revision history
    build         Transform XML to other formats (pdf, html, html-single, drupal-book, etc)
    clean         Remove all temporary files and directories
    clean_ids     Run clean ids for source XML
    clean_set     Remove local copies of remote set books
    copy_web_brand  Copy a brand's installed web content to another site
    create        Create a new book, set, or article
    create_brand  Create a new brand
    create_site   Create a new WebSite in the supplied location.
    help_config   Display help text for the configuration file
    install_book  Install a book in to a WebSite.
    install_brand  Install a brand to the supplied location
    lang_stats    report PO statistics
    migrate_site  Migrate a website DataBase from Publican &lt; 3 to Publican 3.
    package       Package a language for shipping
    print_banned  Print a list of banned DocBook tags
    print_known   Print a list of QA'd DocBook tags
    print_tree    Print a tree of the xi:includes
    print_unused  Print a list of unused XML files
    print_unused_images  Print a list of unused Image files
    remove_book   Remove a book from a WebSite.
    rename        Rename a publican book
    report        Print a readability report for the source text.
    site_stats    Report on the contents of a WebSite
    trans_drop    Snapshot the source language for use in translation.
    update_db     Add or remove database entries. Used for processing pre-build books, such as when building packages.
    update_po     Update the PO files
    update_pot    Update the POT files
    update_site   Update an existing sites templates.
    zt_pull       Pull translations from Zanata.
    zt_push       Push translations to Zanata.</code></pre><p>Run: 'bin/publican &lt;action&gt; --help' for details on action usage</p><h2>INTERFACE</h2>
<p>add_revision <br/> Add an entry to the revision history</p>

<pre>        Options:
        --help                    Display help message
        --config=s                Use a nonstandard config file
        --common_config=s         Override path to Common_Config directory
        --common_content=s        Override path to Common_Content directory
        --nocolours               Disable ANSI colourisation of logging.
        --quiet                   Disable all logging.
        --brand_dir=s             Directory to source brand files from.
        --lang=&lt;LANG&gt;             The language the XML will be written in
        --revnumber=&lt;REVNUMBER&gt;    Revision number to use for a revision.
        --date=&lt;DATE&gt;             Date to use for a revision.
        --member=&lt;MEMBER&gt;         An entry to be added to the revision. Can be specified multiple times.
        --firstname=&lt;FIRSTNAME&gt;    firstname to use for a revision.
        --surname=&lt;SURNAME&gt;       surname to use for a revision.
        --email=&lt;EMAIL&gt;           email to use for a revision.
</pre>
<p>build <br/> Transform XML to other formats (pdf, html, html-single, drupal-book, etc)</p>

<pre>        Options:
        --help                    Display help message
        --config=s                Use a nonstandard config file
        --common_config=s         Override path to Common_Config directory
        --common_content=s        Override path to Common_Content directory
        --nocolours               Disable ANSI colourisation of logging.
        --quiet                   Disable all logging.
        --brand_dir=s             Directory to source brand files from.
        --formats=&lt;FORMATS&gt;       Comma-separated list of formats, for example: html,pdf,html-single,html-desktop,txt,epub
        --langs=&lt;LANGS&gt;           Comma-separated list of languages, for example: en-US,de-DE,all
        --publish                 Set up built content for publishing
        --embedtoc                Embed the web site TOC object in the generated HTML
        --distributed_set         This flag tells publican the data being processed is a distributed set. Note: do not use distributed_set on the command line. Publican uses this flag when calling itself to process distributed sets. This is the only safe way this flag can be used.
        --novalid                 Do not run the DTD validation
        --src_dir=&lt;SRC_DIR&gt;       Directory to source publican files from.
        --pdftool=&lt;PDFTOOL&gt;       Override the tool to use when creating PDFs. Valid options are wkhtmltopdf and fop.
        --pub_dir=&lt;PUB_DIR&gt;       Directory to publish files to. Defaults to publish.
</pre>
<p>clean <br/> Remove all temporary files and directories</p>

<pre>        Options:
        --help                    Display help message
        --config=s                Use a nonstandard config file
        --common_config=s         Override path to Common_Config directory
        --common_content=s        Override path to Common_Content directory
        --nocolours               Disable ANSI colourisation of logging.
        --quiet                   Disable all logging.
        --brand_dir=s             Directory to source brand files from.
        --pub_dir=&lt;PUB_DIR&gt;       Directory to publish files to. Defaults to publish.
</pre>
<p>clean_ids <br/> Run clean ids for source XML</p>

<pre>        Options:
        --help                    Display help message
        --config=s                Use a nonstandard config file
        --common_config=s         Override path to Common_Config directory
        --common_content=s        Override path to Common_Content directory
        --nocolours               Disable ANSI colourisation of logging.
        --quiet                   Disable all logging.
        --brand_dir=s             Directory to source brand files from.
</pre>
<p>clean_set <br/> Remove local copies of remote set books</p>

<pre>        Options:
        --help                    Display help message
        --config=s                Use a nonstandard config file
        --common_config=s         Override path to Common_Config directory
        --common_content=s        Override path to Common_Content directory
        --nocolours               Disable ANSI colourisation of logging.
        --quiet                   Disable all logging.
        --brand_dir=s             Directory to source brand files from.
</pre>
<p>copy_web_brand <br/> Copy a brand's installed web content to another site</p>

<pre>        Options:
        --help                    Display help message
        --config=s                Use a nonstandard config file
        --common_config=s         Override path to Common_Config directory
        --common_content=s        Override path to Common_Content directory
        --nocolours               Disable ANSI colourisation of logging.
        --quiet                   Disable all logging.
        --brand_dir=s             Directory to source brand files from.
        --brand=&lt;BRAND&gt;           The brand to use
        --site_config=&lt;SITE_CONFIG&gt;    WebSite configuration file to use or create.
        --old_site_config=&lt;OLD_SITE_CONFIG&gt;    WebSite configuration file to use when copying content between sites.
</pre>
<p>create <br/> Create a new book, set, or article</p>

<pre>        Options:
        --help                    Display help message
        --config=s                Use a nonstandard config file
        --common_config=s         Override path to Common_Config directory
        --common_content=s        Override path to Common_Content directory
        --nocolours               Disable ANSI colourisation of logging.
        --quiet                   Disable all logging.
        --brand_dir=s             Directory to source brand files from.
        --name=&lt;NAME&gt;             The name of the book, article, set, or brand
        --version=&lt;VERSION&gt;       The version of the product
        --edition=&lt;EDITION&gt;       The edition of the book, article, or set
        --product=&lt;PRODUCT&gt;       The name of the product
        --brand=&lt;BRAND&gt;           The brand to use
        --lang=&lt;LANG&gt;             The language the XML will be written in
        --type=&lt;TYPE&gt;             The type (book, article, or set)
        --dtdver=&lt;DTDVER&gt;         The version of the DocBook DTD to use
</pre>
<p>create_brand <br/> Create a new brand</p>

<pre>        Options:
        --help                    Display help message
        --config=s                Use a nonstandard config file
        --common_config=s         Override path to Common_Config directory
        --common_content=s        Override path to Common_Content directory
        --nocolours               Disable ANSI colourisation of logging.
        --quiet                   Disable all logging.
        --brand_dir=s             Directory to source brand files from.
        --name=&lt;NAME&gt;             The name of the book, article, set, or brand
        --lang=&lt;LANG&gt;             The language the XML will be written in
</pre>
<p>create_site <br/> Create a new WebSite in the supplied location.</p>

<pre>        Options:
        --help                    Display help message
        --config=s                Use a nonstandard config file
        --common_config=s         Override path to Common_Config directory
        --common_content=s        Override path to Common_Content directory
        --nocolours               Disable ANSI colourisation of logging.
        --quiet                   Disable all logging.
        --brand_dir=s             Directory to source brand files from.
        --site_config=&lt;SITE_CONFIG&gt;    WebSite configuration file to use or create.
        --db_file=&lt;DB_FILE&gt;       Override default database file.
        --toc_path=&lt;TOC_PATH&gt;     Override the default TOC path.
        --tmpl_path=&lt;TMPL_PATH&gt;    Override the default template path.
        --lang=&lt;LANG&gt;             The language the XML will be written in
</pre>
<p>help_config <br/> Display help text for the configuration file</p>

<pre>        Options:
        --help                    Display help message
        --config=s                Use a nonstandard config file
        --common_config=s         Override path to Common_Config directory
        --common_content=s        Override path to Common_Content directory
        --nocolours               Disable ANSI colourisation of logging.
        --quiet                   Disable all logging.
        --brand_dir=s             Directory to source brand files from.
</pre>
<p>install_book <br/> Install a book in to a WebSite.</p>

<pre>        Options:
        --help                    Display help message
        --config=s                Use a nonstandard config file
        --common_config=s         Override path to Common_Config directory
        --common_content=s        Override path to Common_Content directory
        --nocolours               Disable ANSI colourisation of logging.
        --quiet                   Disable all logging.
        --brand_dir=s             Directory to source brand files from.
        --site_config=&lt;SITE_CONFIG&gt;    WebSite configuration file to use or create.
        --lang=&lt;LANG&gt;             The language the XML will be written in
</pre>
<p>install_brand <br/> Install a brand to the supplied location</p>

<pre>        Options:
        --help                    Display help message
        --config=s                Use a nonstandard config file
        --common_config=s         Override path to Common_Config directory
        --common_content=s        Override path to Common_Content directory
        --nocolours               Disable ANSI colourisation of logging.
        --quiet                   Disable all logging.
        --brand_dir=s             Directory to source brand files from.
        --path=&lt;PATH&gt;             /path/to/install/to
        --web                     Install the web content for a brand.
        --pub_dir=&lt;PUB_DIR&gt;       Directory to publish files to. Defaults to publish.
</pre>
<p>lang_stats <br/> report PO statistics</p>

<pre>        Options:
        --help                    Display help message
        --config=s                Use a nonstandard config file
        --common_config=s         Override path to Common_Config directory
        --common_content=s        Override path to Common_Content directory
        --nocolours               Disable ANSI colourisation of logging.
        --quiet                   Disable all logging.
        --brand_dir=s             Directory to source brand files from.
        --lang=&lt;LANG&gt;             The language the XML will be written in
</pre>
<p>migrate_site <br/> Migrate a website DataBase from Publican &lt; 3 to Publican 3.</p>

<pre>        Options:
        --help                    Display help message
        --config=s                Use a nonstandard config file
        --common_config=s         Override path to Common_Config directory
        --common_content=s        Override path to Common_Content directory
        --nocolours               Disable ANSI colourisation of logging.
        --quiet                   Disable all logging.
        --brand_dir=s             Directory to source brand files from.
        --site_config=&lt;SITE_CONFIG&gt;    WebSite configuration file to use or create.
</pre>
<p>package <br/> Package a language for shipping</p>

<pre>        Options:
        --help                    Display help message
        --config=s                Use a nonstandard config file
        --common_config=s         Override path to Common_Config directory
        --common_content=s        Override path to Common_Content directory
        --nocolours               Disable ANSI colourisation of logging.
        --quiet                   Disable all logging.
        --brand_dir=s             Directory to source brand files from.
        --lang=&lt;LANG&gt;             The language the XML will be written in
        --desktop                 Create desktop instead of web package
        --brew                    Push SRPM to brew
        --scratch                 Use scratch instead of tag build
        --short_sighted           Create package without using version in package name
        --binary                  Build binary rpm when running package
        --wait                    Wait for brew to finish building
        --pub_dir=&lt;PUB_DIR&gt;       Directory to publish files to. Defaults to publish.
</pre>
<p>print_banned <br/> Print a list of banned DocBook tags</p>

<pre>        Options:
        --help                    Display help message
        --config=s                Use a nonstandard config file
        --common_config=s         Override path to Common_Config directory
        --common_content=s        Override path to Common_Content directory
        --nocolours               Disable ANSI colourisation of logging.
        --quiet                   Disable all logging.
        --brand_dir=s             Directory to source brand files from.
</pre>
<p>print_known <br/> Print a list of QA'd DocBook tags</p>

<pre>        Options:
        --help                    Display help message
        --config=s                Use a nonstandard config file
        --common_config=s         Override path to Common_Config directory
        --common_content=s        Override path to Common_Content directory
        --nocolours               Disable ANSI colourisation of logging.
        --quiet                   Disable all logging.
        --brand_dir=s             Directory to source brand files from.
</pre>
<p>print_tree <br/> Print a tree of the xi:includes</p>

<pre>        Options:
        --help                    Display help message
        --config=s                Use a nonstandard config file
        --common_config=s         Override path to Common_Config directory
        --common_content=s        Override path to Common_Content directory
        --nocolours               Disable ANSI colourisation of logging.
        --quiet                   Disable all logging.
        --brand_dir=s             Directory to source brand files from.
</pre>
<p>print_unused <br/> Print a list of unused XML files</p>

<pre>        Options:
        --help                    Display help message
        --config=s                Use a nonstandard config file
        --common_config=s         Override path to Common_Config directory
        --common_content=s        Override path to Common_Content directory
        --nocolours               Disable ANSI colourisation of logging.
        --quiet                   Disable all logging.
        --brand_dir=s             Directory to source brand files from.
</pre>
<p>print_unused_images <br/> Print a list of unused Image files</p>

<pre>        Options:
        --help                    Display help message
        --config=s                Use a nonstandard config file
        --common_config=s         Override path to Common_Config directory
        --common_content=s        Override path to Common_Content directory
        --nocolours               Disable ANSI colourisation of logging.
        --quiet                   Disable all logging.
        --brand_dir=s             Directory to source brand files from.
</pre>
<p>remove_book <br/> Remove a book from a WebSite.</p>

<pre>        Options:
        --help                    Display help message
        --config=s                Use a nonstandard config file
        --common_config=s         Override path to Common_Config directory
        --common_content=s        Override path to Common_Content directory
        --nocolours               Disable ANSI colourisation of logging.
        --quiet                   Disable all logging.
        --brand_dir=s             Directory to source brand files from.
        --site_config=&lt;SITE_CONFIG&gt;    WebSite configuration file to use or create.
        --lang=&lt;LANG&gt;             The language the XML will be written in
</pre>
<p>rename <br/> Rename a publican book</p>

<pre>        Options:
        --help                    Display help message
        --config=s                Use a nonstandard config file
        --common_config=s         Override path to Common_Config directory
        --common_content=s        Override path to Common_Content directory
        --nocolours               Disable ANSI colourisation of logging.
        --quiet                   Disable all logging.
        --brand_dir=s             Directory to source brand files from.
        --name=&lt;NAME&gt;             The name of the book, article, set, or brand
        --product=&lt;PRODUCT&gt;       The name of the product
        --version=&lt;VERSION&gt;       The version of the product
</pre>
<p>report <br/> Print a readability report for the source text.</p>

<pre>        Options:
        --help                    Display help message
        --config=s                Use a nonstandard config file
        --common_config=s         Override path to Common_Config directory
        --common_content=s        Override path to Common_Content directory
        --nocolours               Disable ANSI colourisation of logging.
        --quiet                   Disable all logging.
        --brand_dir=s             Directory to source brand files from.
</pre>
<p>site_stats <br/> Report on the contents of a WebSite</p>

<pre>        Options:
        --help                    Display help message
        --config=s                Use a nonstandard config file
        --common_config=s         Override path to Common_Config directory
        --common_content=s        Override path to Common_Content directory
        --nocolours               Disable ANSI colourisation of logging.
        --quiet                   Disable all logging.
        --brand_dir=s             Directory to source brand files from.
        --site_config=&lt;SITE_CONFIG&gt;    WebSite configuration file to use or create.
</pre>
<p>trans_drop <br/> Snapshot the source language for use in translation.</p>

<pre>        Options:
        --help                    Display help message
        --config=s                Use a nonstandard config file
        --common_config=s         Override path to Common_Config directory
        --common_content=s        Override path to Common_Content directory
        --nocolours               Disable ANSI colourisation of logging.
        --quiet                   Disable all logging.
        --brand_dir=s             Directory to source brand files from.
</pre>
<p>update_db <br/> Add or remove database entries. Used for processing pre-build books, such as when building packages.</p>

<pre>        Options:
        --help                    Display help message
        --config=s                Use a nonstandard config file
        --common_config=s         Override path to Common_Config directory
        --common_content=s        Override path to Common_Content directory
        --nocolours               Disable ANSI colourisation of logging.
        --quiet                   Disable all logging.
        --brand_dir=s             Directory to source brand files from.
        --site_config=&lt;SITE_CONFIG&gt;    WebSite configuration file to use or create.
        --add                     Add a database entry
        --del                     Delete a database entry
        --lang=&lt;LANG&gt;             The language the XML will be written in
        --product=&lt;PRODUCT&gt;       The name of the product
        --version=&lt;VERSION&gt;       The version of the product
        --name=&lt;NAME&gt;             The name of the book, article, set, or brand
        --formats=&lt;FORMATS&gt;       Comma-separated list of formats, for example: html,pdf,html-single,html-desktop,txt,epub
        --subtitle=&lt;SUBTITLE&gt;     Sub title for a book
        --abstract=&lt;ABSTRACT&gt;     Abstract for a book
        --product_label=&lt;PRODUCT_LABEL&gt;    product label for a book
        --version_label=&lt;VERSION_LABEL&gt;    version label for a book
        --name_label=&lt;NAME_LABEL&gt;    name label for a book
        --sort_order=&lt;SORT_ORDER&gt;    Order to sort a book
        --book_version=&lt;BOOK_VERSION&gt;    The version number of the book being installed.
        --book_src_lang=&lt;BOOK_SRC_LANG&gt;    The language this translation is based on.
</pre>
<p>update_po <br/> Update the PO files</p>

<pre>        Options:
        --help                    Display help message
        --config=s                Use a nonstandard config file
        --common_config=s         Override path to Common_Config directory
        --common_content=s        Override path to Common_Content directory
        --nocolours               Disable ANSI colourisation of logging.
        --quiet                   Disable all logging.
        --brand_dir=s             Directory to source brand files from.
        --langs=&lt;LANGS&gt;           Comma-separated list of languages, for example: en-US,de-DE,all
        --msgmerge                Use gettext's msgmerge for POT/PO merging.
        --firstname=&lt;FIRSTNAME&gt;    firstname to use for a revision.
        --surname=&lt;SURNAME&gt;       surname to use for a revision.
        --email=&lt;EMAIL&gt;           email to use for a revision.
        --previous                Keep previous msgid when fuzzy matches are detected in PO updates.
</pre>
<p>update_pot <br/> Update the POT files</p>

<pre>        Options:
        --help                    Display help message
        --config=s                Use a nonstandard config file
        --common_config=s         Override path to Common_Config directory
        --common_content=s        Override path to Common_Content directory
        --nocolours               Disable ANSI colourisation of logging.
        --quiet                   Disable all logging.
        --brand_dir=s             Directory to source brand files from.
</pre>
<p>update_site <br/> Update an existing sites templates.</p>

<pre>        Options:
        --help                    Display help message
        --config=s                Use a nonstandard config file
        --common_config=s         Override path to Common_Config directory
        --common_content=s        Override path to Common_Content directory
        --nocolours               Disable ANSI colourisation of logging.
        --quiet                   Disable all logging.
        --brand_dir=s             Directory to source brand files from.
        --site_config=&lt;SITE_CONFIG&gt;    WebSite configuration file to use or create.
</pre>
<p>zt_pull <br/> Pull translations from Zanata.</p>

<pre>        Options:
        --help                    Display help message
        --config=s                Use a nonstandard config file
        --common_config=s         Override path to Common_Config directory
        --common_content=s        Override path to Common_Content directory
        --nocolours               Disable ANSI colourisation of logging.
        --quiet                   Disable all logging.
        --brand_dir=s             Directory to source brand files from.
</pre>
<p>zt_push <br/> Push translations to Zanata.</p>

<pre>        Options:
        --help                    Display help message
        --config=s                Use a nonstandard config file
        --common_config=s         Override path to Common_Config directory
        --common_content=s        Override path to Common_Content directory
        --nocolours               Disable ANSI colourisation of logging.
        --quiet                   Disable all logging.
        --brand_dir=s             Directory to source brand files from.
</pre> <h2>CONFIGURATION AND ENVIRONMENT</h2>
<p>Publican requires access to wkhtmltopdf or Apache FOP for creating PDF files.</p> <h2>DEPENDENCIES</h2>
<p>Archive::Tar Archive::Zip Carp Config::Simple Cwd DBI DateTime DateTime::Format::DateParse Devel::Cover Encode File::Basename File::Copy::Recursive File::Find File::Find::Rule File::HomeDir File::Inplace File::Path File::Spec File::Which File::pushd Getopt::Long HTML::FormatText HTML::FormatText::WithLinks HTML::FormatText::WithLinks::AndTables HTML::TreeBuilder I18N::LangTags::List IO::String Lingua::EN::Fathom List::MoreUtils List::Util Locale::Language Locale::Maketext::Gettext Locale::Maketext::Lexicon Locale::Msgfmt Locale::PO Module::Build Pod::Usage Sort::Versions String::Similarity Syntax::Highlight::Engine::Kate Template Template::Constants Term::ANSIColor Test::More Test::Pod Test::Pod::Coverage Text::CSV_XS Text::Wrap Time::localtime XML::LibXML XML::LibXSLT XML::Simple XML::TreeBuilder version</p> <h2>INCOMPATIBILITIES</h2>
<p>None reported.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>Bug list at &lt;https://bugzilla.redhat.com/buglist.cgi?product=Publican&amp;query_format=advanced&amp;resolution=---&gt;.</p>
<p>Please report any bugs or feature requests to &quot;publican-list@redhat.com&quot;, or through the web interface at &lt;https://bugzilla.redhat.com/bugzilla/enter_bug.cgi?product=Publican&amp;component=publican&amp;version=$version&gt;.</p> <h2>AUTHOR</h2>
<p>Jeff Fearn &quot;&lt;jfearn@redhat.com&gt;&quot;</p>
