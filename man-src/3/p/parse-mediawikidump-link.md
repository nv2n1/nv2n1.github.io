---
title: "Parse::MediaWikiDump::link(3)"
name: "parse-mediawikidump-link"
section: "3"
letter: "p"
url: "/docs/linux/man/3-parse-mediawikidump-link/"
description: "Parse::MediaWikiDump::link – Object representing a link from one article to another"
---

<p>Parse::MediaWikiDump::link – Object representing a link from one article to another</p> <h2>ABOUT</h2>
<p>This object is used to access the data associated with each individual link between articles in a MediaWiki instance.</p> <h2>STATUS</h2>
<p>This software is being RETIRED - MediaWiki::DumpFile is the official successor to Parse::MediaWikiDump and includes a compatibility library called MediaWiki::DumpFile::Compat that is 100% API compatible and is a near perfect standin for this module. It is faster in all instances where it counts and is actively maintained. Any undocumented deviation of MediaWiki::DumpFile::Compat from Parse::MediaWikiDump is considered a bug and will be fixed.</p> <h2>METHODS</h2>
<dl> 
<dt>$link-&gt;from</dt> 
<dd>Returns the article id (not the name) that the link orginiates from.</dd> 
<dt>$link-&gt;namespace</dt> 
<dd>Returns the namespace id (not the name) that the link points to</dd> 
<dt>$link-&gt;to</dt> 
<dd>Returns the article title (not the id and not including the namespace) that the link points to</dd>
</dl>
