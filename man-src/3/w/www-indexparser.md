---
title: "WWW::IndexParser(3)"
name: "www-indexparser"
section: "3"
letter: "w"
url: "/docs/linux/man/3-www-indexparser/"
description: "WWW::IndexParser – Fetch and parse the directory index from a web server"
---

<p>WWW::IndexParser – Fetch and parse the directory index from a web server</p> <h2>SYNOPSIS</h2>
<pre><code> use WWW::IndexParser;
 my @files = WWW::IndexParser-&gt;new(url =&gt; 'http://www.example.com/dir/');
 foreach my $entry (@files) {
   printf "%s %s\n", $entry-&gt;filename, 
        scalar(localtime($entry-&gt;time)||'');
 }</code></pre><h2>DESCRIPTION</h2>
<p><b>WWW::IndexParser</b> is a module that uses LWP to fetch a URL from a web server. It then atempts to parse this page as if it were an auto generated index page. It returns an array of <b>WWW::IndexParser::Entry</b> objects, one per entry in the directory index that it has found. Each Entry has a set of methods: <b>filename()</b>, <b>time()</b>, <b>size()</b>, and others if supported by the autoindex generated: <b>type()</b> and <b>size_units()</b>.</p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>new ( url =&gt; $url, timeout =&gt; $seconds, proxy =&gt; $proxy_url, debug =&gt; 1 )</dt> 
<dd>When called with a URL to examine, this method does not return an object, but an array of WWW::IndexParser::Entry obects, one per entry in the directory listing that was accessed. <p>The options to this are:</p> </dd>
</dl> <dl> 
<dt>url</dt> 
<dd>The complete URL of the index to fetch.</dd> 
<dt>timeout</dt> 
<dd>The timeout for the request to fetch data, default 10 seconds.</dd> 
<dt>proxy</dt> 
<dd>A proxy server URL, eg, 'http://proxy:3128/'.</dd> 
<dt>debug</dt> 
<dd>Decide if to print parsing debug information. Set to 0 (the default) to disable, or anything non-false to print. Recommended you use a digit (ie, 1) as this may become a numeric 'level' of debug in the future.</dd>
</dl>  <h2>METHODS</h2>
<p>All methods are private in this module. Pass only a URL to the constructor, and it does everything for you itself.</p> <h2>PREREQUISUTES</h2>
<p>This modile depends upon &quot;LWP&quot;, &quot;HTML::Parser&quot;, &quot;Time::Local&quot;.</p> <h2>OSNAMES</h2>
<p>any</p> <h2>BUGS</h2>
<p>Currently only supports Apache, IIS and Tomcat style auto indexes. Send suggestions for new Auto-Indexes to support to the author (along with sample HTML)!</p> <h2>AUTHOR</h2>
<p>James Bromberger &lt;james@rcpt.to&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2006 James Bromberger. All rights reserved. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
