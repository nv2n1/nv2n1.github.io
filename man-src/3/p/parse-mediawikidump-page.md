---
title: "Parse::MediaWikiDump::page(3)"
name: "parse-mediawikidump-page"
section: "3"
letter: "p"
url: "/docs/linux/man/3-parse-mediawikidump-page/"
description: "Parse::MediaWikiDump::page – Object representing a specific revision of a MediaWiki page"
---

<p>Parse::MediaWikiDump::page – Object representing a specific revision of a MediaWiki page</p> <h2>ABOUT</h2>
<p>This object is returned from the &quot;next&quot; method of Parse::MediaWikiDump::Pages and Parse::MediaWikiDump::Revisions. You most likely will not be creating instances of this particular object yourself instead you use this object to access the information about a page in a MediaWiki instance.</p> <h2>SYNOPSIS</h2>
<pre><code>  $pages = Parse::MediaWikiDump::Pages-&gt;new('pages-articles.xml');
  
  #get all the records from the dump files, one record at a time
  while(defined($page = $pages-&gt;next)) {
    print "title '", $page-&gt;title, "' id ", $page-&gt;id, "\n";
  }</code></pre><h2>STATUS</h2>
<p>This software is being RETIRED - MediaWiki::DumpFile is the official successor to Parse::MediaWikiDump and includes a compatibility library called MediaWiki::DumpFile::Compat that is 100% API compatible and is a near perfect standin for this module. It is faster in all instances where it counts and is actively maintained. Any undocumented deviation of MediaWiki::DumpFile::Compat from Parse::MediaWikiDump is considered a bug and will be fixed.</p> <h2>METHODS</h2>
<dl> 
<dt>$page-&gt;redirect</dt> 
<dd>Returns an empty string (such as '') for the main namespace or a string containing the name of the namespace.</dd> 
<dt>$page-&gt;categories</dt> 
<dd>Returns a reference to an array that contains a list of categories or undef if there are no categories. This method does not understand templates and may not return all the categories the article actually belongs in.</dd> 
<dt>$page-&gt;title</dt> 
<dd>Returns a string of the full article title including the namespace if present</dd> 
<dt>$page-&gt;namespace</dt> 
<dd>Returns a string of the namespace of the article or an empty string if the article is in the default namespace</dd> 
<dt>$page-&gt;id</dt> 
<dd>Returns a number that is the id for the page in the MediaWiki instance</dd> 
<dt>$page-&gt;revision_id</dt> 
<dd>Returns a number that is the revision id for the page in the MediaWiki instance</dd> 
<dt>$page-&gt;timestamp</dt> 
<dd>Returns a string in the following format: 2005-07-09T18:41:10Z</dd> 
<dt>$page-&gt;username</dt> 
<dd>Returns a string of the username responsible for this specific revision of the article or undef if the editor was anonymous</dd> 
<dt>$page-&gt;userid</dt> 
<dd>Returns a number that is the id for the user returned by $page-&gt;username or undef if the editor was anonymous</dd> 
<dt>$page-&gt;userip</dt> 
<dd>Returns a string of the IP of the editor if the edit was anonymous or undef otherwise</dd> 
<dt>$page-&gt;minor</dt> 
<dd>Returns 1 if this article was flaged as a minor edit otherwise returns 0</dd> 
<dt>$page-&gt;text</dt> 
<dd>Returns a reference to a string that contains the article title text</dd>
</dl>
