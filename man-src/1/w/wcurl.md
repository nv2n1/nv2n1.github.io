---
title: "wcurl(1)"
name: "wcurl"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wcurl/"
description: "wcurl – a simple wrapper around curl to easily download files."
---

<p><b>wcurl</b> - a simple wrapper around curl to easily download files.</p> <h2>SYNOPSIS</h2>
<p>wcurl &lt;URL&gt;...</p><p>wcurl [--curl-options &lt;CURL_OPTIONS&gt;]... [--dry-run] [--no-decode-filename] [-o|-O|--output &lt;PATH&gt;] [--] &lt;URL&gt;...</p><p>wcurl [--curl-options=&lt;CURL_OPTIONS&gt;]... [--dry-run] [--no-decode-filename] [--output=&lt;PATH&gt;] [--] &lt;URL&gt;...</p><p>wcurl -V|--version</p><p>wcurl -h|--help</p><h2>DESCRIPTION</h2>
<p><b>wcurl</b> is a simple curl wrapper which lets you use curl to download files without having to remember any parameters.</p>
<p>Call <b>wcurl</b> with a list of URLs you want to download and <b>wcurl</b> picks sane defaults.</p>
<p>If you need anything more complex, you can provide any of curl's supported parameters via the <b>--curl-options</b> option. Beware that you likely should be using curl directly if your use case is not covered.</p>
<p>By default, <b>wcurl</b> does:</p>
<dl> 
<dt>* Percent-encode whitespace in URLs;</dt> 
<dd></dd> 
<dt>* Download multiple URLs in parallel</dt> 
<dd> <pre>if the installed curl's version is &gt;= 7.66.0 (--parallel);</pre> </dd> 
<dt>* Use a total number of 5 parallel connections to the same protocol + hostname + port number target</dt> 
<dd> <pre>if the installed curl's version is &gt;= 8.16.0 (--parallel-max-host);</pre> </dd> 
<dt>* Follow redirects;</dt> 
<dd></dd> 
<dt>* Automatically choose a filename as output;</dt> 
<dd></dd> 
<dt>* Avoid overwriting files</dt> 
<dd> <pre>if the installed curl's version is &gt;= 7.83.0 (--no-clobber);</pre> </dd> 
<dt>* Perform retries;</dt> 
<dd></dd> 
<dt>* Set the downloaded file timestamp</dt> 
<dd> <pre>to the value provided by the server, if available;</pre> </dd> 
<dt>* Default to https</dt> 
<dd> <pre>if the URL does not contain any scheme;</pre> </dd> 
<dt>* Disable curl's URL globbing parser</dt> 
<dd> <pre>so {} and [] characters in URLs are not treated specially;</pre> </dd> 
<dt>* Percent-decode the resulting filename;</dt> 
<dd></dd> 
<dt>* Use 'index.html' as the default filename</dt> 
<dd> <pre>if there is none in the URL.</pre> </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt>--curl-options, --curl-options=&lt;CURL_OPTIONS&gt;...</dt> 
<dd>Specify extra options to be passed when invoking curl. May be specified more than once.</dd> 
<dt>-o, -O, --output, --output=&lt;PATH&gt;</dt> 
<dd>Use the provided output path instead of getting it from the URL. If multiple URLs are provided, resulting files share the same name with a number appended to the end (curl &gt;= 7.83.0). If this option is provided multiple times, only the last value is considered.</dd> 
<dt>--no-decode-filename</dt> 
<dd>Do not percent-decode the output filename, even if the percent-encoding in the URL was done by <b>wcurl</b>, e.g.: The URL contained whitespace.</dd> 
<dt>--dry-run</dt> 
<dd>Do not actually execute curl, print what would be invoked.</dd> 
<dt>-V, --version</dt> 
<dd>Print version information.</dd> 
<dt>-h, --help</dt> 
<dd>Print help message.</dd>
</dl> <h2>CURL_OPTIONS</h2>
<p>Any option supported by curl can be set here. This is not used by <b>wcurl</b>; it is instead forwarded to the curl invocation.</p> <h2>URL</h2>
<p>URL to be downloaded. Anything that is not a parameter is considered an URL. Whitespace is percent-encoded and the URL is passed to curl, which then performs the parsing. May be specified more than once.</p> <h2>EXAMPLES</h2>
<p>Download a single file:</p>
<p><b>wcurl example.com/filename.txt</b></p>
<p>Download two files in parallel:</p>
<p><b>wcurl example.com/filename1.txt example.com/filename2.txt</b></p>
<p>Download a file passing the <b>--progress-bar</b> and <b>--http2</b> flags to curl:</p>
<p><b>wcurl --curl-options=&quot;--progress-bar --http2&quot; example.com/filename.txt</b></p>
<p>Resume from an interrupted download. The options necessary to resume the download (<i>--clobber --continue-at -</i>) must be the <b>last</b> options specified in <i>--curl-options</i>. Note that the only way to resume interrupted downloads is to allow wcurl to overwrite the destination file:</p>
<p><b>wcurl --curl-options=&quot;--clobber --continue-at -&quot; example.com/filename.txt</b></p>
<p>Download multiple files without a limit of concurrent connections per host (the default limit is 5):</p>
<p><b>wcurl --curl-options=&quot;--parallel-max-host 0&quot; example.com/filename1.txt example.com/filename2.txt</b></p> <h2>AUTHORS</h2>
<pre>Samuel Henrique &lt;samueloph@debian.org&gt;
Sergio Durigan Junior &lt;sergiodj@debian.org&gt;
and many contributors, see the AUTHORS file.</pre> <h2>REPORTING BUGS</h2>
<p>If you experience any problems with <b>wcurl</b> that you do not experience with curl, submit an issue on GitHub: https://github.com/curl/wcurl</p> <h2>COPYRIGHT</h2>
<p><b>wcurl</b> is licensed under the curl license</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-curl/">curl</a></b>(1), <b>trurl</b>(1)</p>
