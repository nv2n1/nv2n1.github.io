---

title: "htsearch(1)"
name: "htsearch"
section: "1"
letter: "h"
url: "/docs/linux/man/1-htsearch/"
description: "htsearch – create document index and word database for the ht://Dig search engine"
---

<p>htsearch – create document index and word database for the ht://Dig search engine</p> <h2>SYNOPSIS</h2>
<pre><code>htsearch [options] [query_string]</code></pre><h2>DESCRIPTION</h2>
<p><i>Htsearch</i> is used to sift through the databases created by <i>htdig</i> for content. It is the actual search engine of the <i>htdig</i> search system. It is a CGI program that is expected to be invoked by an HTML form. It will accept both the GET and POST methods of passing data to the CGI program.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>query_string</b></dt> 
<dd>A CGI-style query string can be given as a single argument, and is only used if the REQUEST_METHOD environment variable is not set. If no query_string is given, and REQUEST_METHOD is not set, htsearch will prompt for the query.</dd> 
<dt><b>-c <i>configfile</i></b></dt> 
<dd>Use the specified <i>configfile</i> instead of the default (for security reasons this option is only available when htsearch is used on the command line).</dd> 
<dt><b>-v -d</b></dt> 
<dd>Run in verbose mode. This increases the verbosity of the program. Using more than 2 is probably only useful for debugging purposes. The default verbose mode gives a progress on what it is doing and where it is.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>/etc/htdig/htdig.conf</b></dt> 
<dd>The default configuration file.</dd> 
<dt><b>/etc/htdig/header.html</b></dt> 
<dd>The default search results header file</dd> 
<dt><b>/etc/htdig/footer.html</b></dt> 
<dd>The default search results footer file</dd> 
<dt><b>/etc/htdig/wrapper.html</b></dt> 
<dd>The default search results wrapper file, that contains the header and footer together in one file</dd> 
<dt><b>/etc/htdig/nomatch.html</b></dt> 
<dd>The default 'no matches found' HTML file</dd> 
<dt><b>/etc/htdig/syntax.html</b></dt> 
<dd>The default file that explains boolean expression syntax errors</dd>
</dl> <h2>SEE ALSO</h2>
<p>Please refer to the HTML pages (in the htdig-doc package) <b>/usr/share/doc/htdig-doc/html/index.html</b> and the manual pages <i><a href="/docs/linux/man/1-htdig/">htdig</a>(1)</i> and <i><a href="/docs/linux/man/1-htmerge/">htmerge</a>(1)</i> for a detailed description of ht://Dig and its commands.</p> <h2>AUTHOR</h2>
<p>This manual page was written by Stijn de Bekker and updated by Robert Ribnitz. It is based on the HTML documentation of ht://Dig.</p>
