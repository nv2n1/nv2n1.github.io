---
title: "MediaWiki::DumpFile::Compat(3)"
name: "mediawiki-dumpfile-compat"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mediawiki-dumpfile-compat/"
description: "MediaWiki::DumpFile::Compat – Compatibility with Parse::MediaWikiDump"
---

<p>MediaWiki::DumpFile::Compat – Compatibility with Parse::MediaWikiDump</p> <h2>SYNOPSIS</h2>
<pre><code>  use MediaWiki::DumpFile::Compat;
  $pmwd = Parse::MediaWikiDump-&gt;new;
  $pages = $pmwd-&gt;pages('pages-articles.xml');
  $revisions = $pmwd-&gt;revisions('pages-articles.xml');
  $links = $pmwd-&gt;links('links.sql');</code></pre><h2>ABOUT</h2>
<p>This software suite provides the tools needed to process the contents of the XML page dump files and the SQL based links dump file from a Mediawiki instance. This is a compatibility layer between MediaWiki::Dumpfile and Parse::MediaWikiDump; instead of &quot;use Parse::MediaWikiDump;&quot; you &quot;use MediaWiki::DumpFile::Compat;&quot;. The benefit of using the new compatibility module is an increased processing speed - see the MediaWiki::DumpFile::Benchmarks documentation for benchmark results.</p> <h2>MORE DOCUMENTATION</h2>
<p>The original Parse::MediaWikiDump documentation is also available in this package; it has been updated to include new features introduced by MediaWiki::DumpFile. You can find the documentation in the following locations:</p>
<dl> 
<dt>MediaWiki::DumpFile::Compat::Pages</dt> 
 
<dt>MediaWiki::DumpFile::Compat::Revisions</dt> 
 
<dt>MediaWiki::DumpFile::Compat::page</dt> 
 
<dt>MediaWiki::DumpFile::Compat::Links</dt> 
 
<dt>MediaWiki::DumpFile::Compat::link</dt> 

</dl> <h2>USAGE</h2>
<p>This module is a factory class that allows you to create instances of the individual parser objects.</p>
<dl> 
<dt>$pmwd-&gt;pages</dt> 
<dd>Returns a Parse::MediaWikiDump::Pages object capable of parsing an article XML dump file with one revision per each article.</dd> 
<dt>$pmwd-&gt;revisions</dt> 
<dd>Returns a Parse::MediaWikiDump::Revisions object capable of parsing an article XML dump file with multiple revisions per each article.</dd> 
<dt>$pmwd-&gt;links</dt> 
<dd>Returns a Parse::MediaWikiDump::Links object capable of parsing an article links SQL dump file.</dd>
</dl> <h3>General</h3>
<p>All parser creation invocations require a location of source data to parse; this argument can be either a filename or a reference to an already open filehandle. This entire software suite will <b>die()</b> upon errors in the file or if internal inconsistencies have been detected. If this concerns you then you can wrap the portion of your code that uses these calls with <b>eval()</b>.</p> <h2>COMPATIBILITY</h2>
<p>Any deviation of the behavior of MediaWiki::DumpFile::Compat from Parse::MediaWikiDump that is not listed below is a bug. Please report it so that this package can act as a near perfect standin for the original. Compatibility is verified by using the existing Parse::MediaWikiDump test suite with the following adjustments:</p> <h3>Parse::MediaWikiDump::Pages</h3>
<ul> <li>Parse::MediaWikiDump did not need to load all revisions of an article into memory when processing dump files that contain more than one revision but this compatibility module does. The API does not change but the memory requirements for parsing those dump files certainly do. It is, however, highly unlikely that you will notice this as most of the documents with many revisions per article are so large that Parse::MediaWikiDump would not have been able to parse them in any reasonable timeframe.</li> <li>The order of the results from <b>namespaces()</b> is now sorted by the namespace ID instead of being in document order</li>
</ul> <h3>Parse::MediaWikiDump::Links</h3>
<dl> 
<dt>•</dt> 
<dd>Order of values from <b>next()</b> is now in identical order as SQL file.</dd>
</dl> <h2>BUGS</h2>
<dl> 
<dt>•</dt> 
<dd>The value of <b>current_byte()</b> wraps at around 2 gigabytes of input XML; see http://rt.cpan.org/Public/Bug/Display.html?id=56843</dd>
</dl> <h2>LIMITATIONS</h2>
<dl> 
<dt>•</dt> 
<dd>This compatibility layer is not yet well tested.</dd>
</dl>
