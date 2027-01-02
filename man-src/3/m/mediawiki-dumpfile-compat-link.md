---
title: "MediaWiki::DumpFile::Compat::link(3)"
name: "mediawiki-dumpfile-compat-link"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mediawiki-dumpfile-compat-link/"
description: "Parse::MediaWikiDump::link – Object representing a link from one article to another"
---

<p>Parse::MediaWikiDump::link – Object representing a link from one article to another</p> <h2>ABOUT</h2>
<p>This object is used to access the data associated with each individual link between articles in a MediaWiki instance.</p> <h2>METHODS</h2>
<dl> 
<dt>$link-&gt;from</dt> 
<dd>Returns the article id (not the name) that the link orginiates from.</dd> 
<dt>$link-&gt;namespace</dt> 
<dd>Returns the namespace id (not the name) that the link points to</dd> 
<dt>$link-&gt;to</dt> 
<dd>Returns the article title (not the id and not including the namespace) that the link points to</dd>
</dl>
