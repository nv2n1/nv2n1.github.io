---
title: "opensearch-discover(1)"
name: "opensearch-discover"
section: "1"
letter: "o"
url: "/docs/linux/man/1-opensearch-discover/"
description: "opensearch-discover – Find an OpenSearch link from a given URL."
---

<p>opensearch-discover – Find an OpenSearch link from a given URL.</p> <h2>SYNOPSIS</h2>
<pre><code>opensearch-discover [-q] [-v] [-t TITLE] [-1|-a] [-h] [URL]</code></pre><h2>DESCRIPTION</h2>
<p>Loads the given URL, searches it for a link to an OpenSearch description URL, and prints that URL.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Give no output on errors. In this case, consult the exit code to determine errors (See &quot;DIAGNOSTICS&quot;).</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Verbose: display titles with links. Combine with <b>-a</b> to see all available searches</dd> 
<dt><b>-t</b> <i>TITLE</i>, <b>--title</b>=<i>TITLE</i></dt> 
<dd>Only display links matching <b>TITLE</b>, a case-insensitive perl regular expression. For example, <b>-t book</b> would match <i>Book Search</i>, and <b>-t b.*k</b> would match <i>Book Search</i> or <i>Baby Springbok</i>.</dd> 
<dt><b>-1</b>, <b>--first</b></dt> 
<dd>Only display first (matching) link. This is the default.</dd> 
<dt><b>-a</b>, <b>--all</b></dt> 
<dd>Display all (matching) links.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display a short help message.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>On success, prints the address of the OpenSearch description file and returns 0.</p>
<p>If it cannot load the given URL, it returns 1.</p>
<p>If the given URL does not contain a link to an OpenSearch description file, it returns 2.</p>
<p>If required perl modules are missing, it returns 3.</p> <h2>DEPENDENCIES</h2>
<p>Requires modules from libwww-perl and HTML::Parser (Debian package libhtml-parser-perl).</p> <h2>BUGS</h2>
<p>None known. Please report any found to ianb@erislabs.net</p> <h2>SEE ALSO</h2>
<p><b>opensearch</b>(1), <b>opensearch-genquery</b>(1), <b><a href="/docs/linux/man/1-surfraw/">surfraw</a></b>(1), <b>WWW::OpenSearch</b>(3pm), &lt;http://www.opensearch.org/&gt;</p> <h2>AUTHOR</h2>
<p>Ian Beckwith &lt;ianb@erislabs.net&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2006 Ian Beckwith &lt;ianb@erislabs.net&gt;</p>
<p>Licensed under the same terms as surfraw.</p>
