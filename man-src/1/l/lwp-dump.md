---

title: "lwp-dump(1)"
name: "lwp-dump"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lwp-dump/"
description: "lwp-dump – See what headers and content is returned for a URL"
---

<p>lwp-dump – See what headers and content is returned for a URL</p> <h2>SYNOPSIS</h2>
<pre><code>lwp-dump [ options ] URL</code></pre><h2>DESCRIPTION</h2>
<p>The <b>lwp-dump</b> program will get the resource identified by the URL and then dump the response object to STDOUT. This will display the headers returned and the initial part of the content, escaped so that it's safe to display even binary content. The escapes syntax used is the same as for Perl's double quoted strings. If there is no content the string &quot;(no content)&quot; is shown in its place.</p>
<p>The following options are recognized:</p>
<dl> 
<dt><b>--agent</b> <i>string</i></dt> 
<dd>Override the user agent string passed to the server.</dd> 
<dt><b>--keep-client-headers</b></dt> 
<dd>LWP internally generate various &quot;Client-*&quot; headers that are stripped by <b>lwp-dump</b> in order to show the headers exactly as the server provided them. This option will suppress this.</dd> 
<dt><b>--max-length</b> <i>n</i></dt> 
<dd>How much of the content to show. The default is 512. Set this to 0 for unlimited. <p>If the content is longer then the string is chopped at the limit and the string &quot;...\n(### more bytes not shown)&quot; appended.</p> </dd> 
<dt><b>--method</b> <i>string</i></dt> 
<dd>Use the given method for the request instead of the default &quot;GET&quot;.</dd> 
<dt><b>--parse-head</b></dt> 
<dd>By default <b>lwp-dump</b> will not try to initialize headers by looking at the head section of HTML documents. This option enables this. This corresponds to &quot;parse_head&quot; in LWP::UserAgent.</dd> 
<dt><b>--request</b></dt> 
<dd>Also dump the request sent.</dd>
</dl> <h2>SEE ALSO</h2>
<p>lwp-request, LWP, &quot;dump&quot; in HTTP::Message</p>
