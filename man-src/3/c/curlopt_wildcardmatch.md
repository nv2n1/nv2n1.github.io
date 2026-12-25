---
title: "curlopt_wildcardmatch(3)"
name: "curlopt_wildcardmatch"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_wildcardmatch/"
description: "curlopt_wildcardmatch – directory wildcard transfers"
---

<p>CURLOPT_WILDCARDMATCH – directory wildcard transfers</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_WILDCARDMATCH, long onoff);</code></pre><h2>DESCRIPTION</h2>
<p>Set <i>onoff</i> to 1 if you want to transfer multiple files according to a filename pattern. The pattern can be specified as part of the <i><a href="/docs/linux/man/3-curlopt_url/">CURLOPT_URL</a>(3)</i> option, using an <b>fnmatch</b>-like pattern (Shell Pattern Matching) in the last part of URL (filename).</p>
<p>By default, libcurl uses its internal wildcard matching implementation. You can provide your own matching function by the <i><a href="/docs/linux/man/3-curlopt_fnmatch_function/">CURLOPT_FNMATCH_FUNCTION</a>(3)</i> option.</p>
<p>A brief introduction of its syntax follows:</p>
<dl> 
<dt>* - ASTERISK</dt> 
<dd> <pre>ftp://example.com/some/path/*.txt</pre> <p>matches all <i>.txt</i> files in the root directory. Only two asterisks are allowed within the same pattern string.</p> </dd> 
<dt>? - QUESTION MARK</dt> 
<dd>Question mark matches any (exactly one) character.  <pre>ftp://example.com/some/path/photo?.jpg</pre> </dd> 
<dt>[ - BRACKET EXPRESSION</dt> 
<dd>The left bracket opens a bracket expression. The question mark and asterisk have no special meaning in a bracket expression. Each bracket expression ends by the right bracket and matches exactly one character. Some examples follow: <p><b>[a-zA-Z0-9]</b> or <b>[f-gF-G]</b> - character interval</p> <p><b>[abc]</b> - character enumeration</p> <p><b>[^abc]</b> or <b>[!abc]</b> - negation</p> <p><b>[[:name:]]</b> class expression. Supported classes are <b>alnum</b>,<b>lower</b>, <b>space</b>, <b>alpha</b>, <b>digit</b>, <b>print</b>, <b>upper</b>, <b>blank</b>, <b>graph</b>, <b>xdigit</b>.</p> <p><b>[][-!^]</b> - special case - matches only '-', ']', '[', '!' or '^'. These characters have no special purpose.</p> <p><b>[[]]</b> - escape syntax. Matches '[', ']' or 'e'.</p> <p>Using the rules above, a filename pattern can be constructed:</p>  <pre>ftp://example.com/some/path/[a-z[:upper:]\].jpg</pre> </dd>
</dl> <h2>PROTOCOLS</h2>
<p>This functionality affects ftp only</p> <h2>EXAMPLE</h2>
<pre>extern long begin_cb(struct curl_fileinfo *, void *, int);
extern long end_cb(void *ptr);
int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    /* turn on wildcard matching */
    curl_easy_setopt(curl, CURLOPT_WILDCARDMATCH, 1L);
    /* callback is called before download of concrete file started */
    curl_easy_setopt(curl, CURLOPT_CHUNK_BGN_FUNCTION, begin_cb);
    /* callback is called after data from the file have been transferred */
    curl_easy_setopt(curl, CURLOPT_CHUNK_END_FUNCTION, end_cb);
    /* See more on https://curl.se/libcurl/c/ftp-wildcard.html */
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.21.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_chunk_bgn_function/">CURLOPT_CHUNK_BGN_FUNCTION</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_chunk_end_function/">CURLOPT_CHUNK_END_FUNCTION</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_fnmatch_function/">CURLOPT_FNMATCH_FUNCTION</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_url/">CURLOPT_URL</a></b>(3)</p>
