---
title: "MediaWiki::DumpFile::Pages(3)"
name: "mediawiki-dumpfile-pages"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mediawiki-dumpfile-pages/"
description: "MediaWiki::DumpFile::Pages – Process an XML dump file of pages from a MediaWiki instance"
---

<p>MediaWiki::DumpFile::Pages – Process an XML dump file of pages from a MediaWiki instance</p> <h2>SYNOPSIS</h2>
<pre><code>  use MediaWiki::DumpFile::Pages;
  
  #dump files up to version 0.5 are tested 
  $input = 'file-name.xml';
  #many supported compression formats
  $input = 'file-name.xml.bz2';
  $input = 'file-name.xml.gz';
  $input = \*FH;
  
  $pages = MediaWiki::DumpFile::Pages-&gt;new($input);
  
  #default values
  %opts = (
    input =&gt; $input, 
    fast_mode =&gt; 0,
    version_ignore =&gt; 1
  );
  
  #override configuration options passed to constructor
  $ENV{MEDIAWIKI_DUMPFILE_VERSION_IGNORE} = 0;
  $ENV{MEDIAWIKI_DUMPFILE_FAST_MODE} = 1;
  
  $pages = MediaWiki::DumpFile::Pages-&gt;new(%opts);
  $version = $pages-&gt;version; 
  
  #version 0.3 and later dump files only
  $sitename = $pages-&gt;sitename; 
  $base = $pages-&gt;base;
  $generator = $pages-&gt;generator;
  $case = $pages-&gt;case;
  %namespaces = $pages-&gt;namespaces;
  
  #all versions
  while(defined($page = $pages-&gt;next) {
    print 'Title: ', $page-&gt;title, "\n";
  }
  
  $title = $page-&gt;title; 
  $id = $page-&gt;id; 
  $revision = $page-&gt;revision; 
  @revisions = $page-&gt;revision; 
  
  $text = $revision-&gt;text; 
  $id = $revision-&gt;id; 
  $timestamp = $revision-&gt;timestamp; 
  $comment = $revision-&gt;comment; 
  $contributor = $revision-&gt;contributor;
  #version 0.4 and later dump files only
  $bool = $revision-&gt;redirect;
  
  $username = $contributor-&gt;username;
  $id = $contributor-&gt;id;
  $ip = $contributor-&gt;ip;
  $username_or_ip = $contributor-&gt;astext;
  $username_or_ip = "$contributor";</code></pre><h2>METHODS</h2> <h3>new</h3>
<p>This is the constructor for this package. If it is called with a single parameter it must be the input to use for parsing. The input is specified as either the location of a MediaWiki pages dump file or a reference to an already open file handle.</p>
<p>If more than one argument is passed to new it must be a hash of options. The keys are named</p>
<dl> 
<dt>input</dt> 
<dd>This is the input to parse as documented earlier.</dd> 
<dt>fast_mode</dt> 
<dd>Have the iterator run in fast mode by default; defaults to false. See the section on fast mode below.</dd> 
<dt>version_ignore</dt> 
<dd>Do not enforce parsing of only tested schemas in the XML document; defaults to true</dd>
</dl> <h3>version</h3>
<p>Returns the version of the dump file.</p> <h3>sitename</h3>
<p>Returns the sitename from the MediaWiki instance. Requires a dump file of at least version 0.3.</p> <h3>base</h3>
<p>Returns the URL used to access the MediaWiki instance. Requires a dump file of at least version 0.3.</p> <h3>generator</h3>
<p>Returns the version of MediaWiki that generated the dump file. Requires a dump file of at least version 0.3.</p> <h3>case</h3>
<p>Returns the case sensitivity configuration of the MediaWiki instance. Requires a dump file of at least version 0.3.</p> <h3>namespaces</h3>
<p>Returns a hash where the key is the numerical namespace id and the value is the plain text namespace name. The main namespace has an id of 0 and an empty string value. Requires a dump file of at least version 0.3.</p> <h3>next</h3>
<p>Accepts an optional boolean argument to control fast mode. If the argument is specified it forces fast mode on or off. Otherwise the mode is controlled by the fast_mode configuration option. See the section below on fast mode for more information.</p>
<p>It is safe to intermix calls between fast and normal mode in one parsing session.</p>
<p>In all modes undef is returned if there is no more data to parse.</p>
<p>In normal mode an instance of MediaWiki::DumpFile::Pages::Page is returned and the full API is available.</p>
<p>In fast mode an instance of MediaWiki::DumpFile::Pages::FastPage is returned; the only methods supported are title, text, and revision. This class can act as a stand-in for MediaWiki::DumpFile::Pages::Page except it will throw an error if any attempt is made to access any other part of the API.</p> <h3>size</h3>
<p>Returns the size of the input file in bytes or if the input specified is a reference to a file handle it returns undef.</p> <h3>current_byte</h3>
<p>Returns the number of bytes of XML that have been successfully parsed.</p> <h2>FAST MODE</h2>
<p>Fast mode is a way to get increased parsing performance while dropping some of the features available in the parser. If you only require the titles and text from a page then fast mode will decrease the amount of time required just to parse the XML file; some times drastically.</p>
<p>When fast mode is used on a dump file that has more than one revision of a single article in it only the text of the first article in the dump file will be returned; the other revisions of the article will be silently skipped over.</p> <h2>MediaWiki::DumpFile::Pages::Page</h2>
<p>This object represents a distinct Mediawiki page and is used to access the page data and metadata. The following methods are available:</p>
<dl> 
<dt>title</dt> 
<dd>Returns a string of the page title</dd> 
<dt>id</dt> 
<dd>Returns a numerical page identification</dd> 
<dt>revision</dt> 
<dd>In scalar context returns the last revision in the dump for this page; in array context returns a list of all revisions made available for the page in the same order as the dump file. All returned data is an instance of MediaWiki::DumpFile::Pages::Revision</dd>
</dl> <h2>MediaWiki::DumpFile::Pages::Page::Revision</h2>
<p>This object represents a distinct revision of a page from the Mediawiki dump file. The standard dump files contain only the most specific revision of each page and the comprehensive dump files contain all revisions for each page. The following methods are available:</p>
<dl> 
<dt>text</dt> 
<dd>Returns the page text for this specific revision of the page.</dd> 
<dt>id</dt> 
<dd>Returns the numerical revision id for this specific revision - this is independent of the page id.</dd> 
<dt>timestamp</dt> 
<dd>Returns a string value representing the time the revision was created. The string is in the format of &quot;2008-07-09T18:41:10Z&quot;.</dd> 
<dt>comment</dt> 
<dd>Returns the comment made about the revision when it was created.</dd> 
<dt>contributor</dt> 
<dd>Returns an instance of MediaWiki::DumpFile::Pages::Page::Revision::Contributor</dd> 
<dt>minor</dt> 
<dd>Returns true if the edit was marked as being minor or false otherwise</dd> 
<dt>redirect</dt> 
<dd>Returns true if the page is a redirect to another page or false otherwise. Requires a dump file of at least version 0.4.</dd>
</dl> <h2>MediaWiki::DumpFile::Pages::Page::Revision::Contributor</h2>
<p>This object provides access to the contributor of a specific revision of a page. When used in a scalar context it will return the username of the editor if the editor was logged in or the IP address of the editor if the edit was anonymous.</p>
<dl> 
<dt>username</dt> 
<dd>Returns the username of the editor if the editor was logged in when the edit was made or undef otherwise.</dd> 
<dt>id</dt> 
<dd>Returns the numerical id of the editor if the editor was logged in or undef otherwise.</dd> 
<dt>ip</dt> 
<dd>Returns the IP address of the editor if the editor was anonymous or undef otherwise.</dd> 
<dt>astext</dt> 
<dd>Returns the username of the editor if they were logged in or the IP address if the editor was anonymous.</dd>
</dl> <h2>ERRORS</h2> <h3>E_XML_CREATE_FAILED Error creating XML parser object</h3>
<p>While trying to build the XML::TreePuller object a fatal error occurred; the error message from the parser was included in the generated error output you saw. At the time of writing this document the error messages are not very helpful but for some reason the XML parser rejected the document; here's a list of things to check:</p>
<dl> 
<dt>Make sure the file exists and is readable</dt> 
 
<dt>Make sure the file is actually an XML file and is not compressed</dt> 

</dl> <h3>E_XML_PARSE_FAILED XML parser failed during parsing</h3>
<p>Something went wrong with the XML parser - the error from the parser was included in the generated error message. This happens when there is a severe error parsing the document such as a syntax error.</p> <h3>E_UNTESTED_DUMP_VERSION Untested dump file versions</h3>
<p>The dump files created by Mediawiki include a versioned XML schema. This software is tested with the most recent known schema versions and can be configured to enforce a specific tested schema. MediaWiki::DumpFile::Pages no longer enforces the versions by default but the software author using this library has indicated that it should. When this happens it dies with an error like the following:</p>
<p>E_UNTESTED_DUMP_VERSION Version 0.4 dump file &quot;t/simpleenglish-wikipedia.xml&quot; has not been tested with MediaWiki::DumpFile::Pages version 0.1.9; see the ERRORS section of the MediaWiki::DumpFile::Pages Perl module documentation for what to do at lib/MediaWiki/DumpFile/Pages.pm line 148.</p>
<p>If you encounter this condition you can do the following:</p>
<dl> 
<dt>Check your module version</dt> 
<dd>The error message should have the version number of this module in it. Check CPAN and see if there is a newer version with official support. The web page  <pre>  http://search.cpan.org/dist/MediaWiki-DumpFile/lib/MediaWiki/DumpFile/Pages.pm
    </pre> <p>will show the highest supported version dump files near the top of the SYNOPSIS.</p> </dd> 
<dt>Check the bug database</dt> 
<dd>It is possible the issue has been resolved already but the update has not made it onto CPAN yet. See this web page  <pre>  http://rt.cpan.org/Public/Dist/Display.html?Name=mediawiki-dumpfile
    </pre> <p>and check for an open bug report relating to the version number changing.</p> </dd> 
<dt>Be adventurous</dt> 
<dd>If you just want to have the software run anyway and see what happens you can set the environment variable MEDIAWIKI_DUMPFILE_VERSION_IGNORE to a true value which will cause the module to silently ignore the case and continue parsing the document. You can set the environment and run your program at the same time with a command like this:  <pre>  MEDIAWIKI_DUMPFILE_VERSION_IGNORE=1 ./wikiscript.pl
    </pre> <p>This may work fine or it may fail in subtle ways silently - there is no way to know for sure with out studying the schema to see if the changes are backwards compatible.</p> </dd> 
<dt>Open a bug report</dt> 
<dd>You can use the same URL for rt.cpan.org above to create a new ticket in MediaWiki-DumpFile or just send an email to &quot;bug-mediawiki-dumpfile at rt.cpan.org&quot;. Be sure to use a title for the bug that others will be able to use to find this case as well and to include the full text from the error message. Please also specify if you were adventurous or not and if it was successful for you.</dd>
</dl> <h2>AUTHOR</h2>
<p>Tyler Riddle, &quot;&lt;triddle at gmail.com&gt;&quot;</p> <h2>BUGS</h2>
<p>Please see MediaWiki::DumpFile for information on how to report bugs in this software.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2009 &quot;Tyler Riddle&quot;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
