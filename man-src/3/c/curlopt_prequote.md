---
title: "curlopt_prequote(3)"
name: "curlopt_prequote"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_prequote/"
description: "curlopt_prequote – commands to run before an FTP transfer"
---

<p>CURLOPT_PREQUOTE – commands to run before an FTP transfer</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_PREQUOTE,
                          struct curl_slist *cmds);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a pointer to a linked list of FTP commands to pass to the server after the transfer type is set. The linked list should be a fully valid list of struct curl_slist structs properly filled in as described for <i><a href="/docs/linux/man/3-curlopt_quote/">CURLOPT_QUOTE</a>(3)</i>.</p>
<p>Using this option multiple times makes the last set string override the previous ones. Set it to NULL to disable its use again.</p>
<p>libcurl does not copy the list, it needs to be kept around until after the transfer has completed.</p>
<p>While <i><a href="/docs/linux/man/3-curlopt_quote/">CURLOPT_QUOTE</a>(3)</i> and <i><a href="/docs/linux/man/3-curlopt_postquote/">CURLOPT_POSTQUOTE</a>(3)</i> work for SFTP, this option does not.</p> <h2>DEFAULT</h2>
<p>NULL</p> <h2>PROTOCOLS</h2>
<p>This functionality affects ftp only</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  struct curl_slist *cmdlist = NULL;
  cmdlist = curl_slist_append(cmdlist, &quot;SYST&quot;);
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;ftp://example.com/foo.bin&quot;);
    /* pass in the FTP commands to run */
    curl_easy_setopt(curl, CURLOPT_PREQUOTE, cmdlist);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
  curl_slist_free_all(cmdlist);
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.9.5</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_postquote/">CURLOPT_POSTQUOTE</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_quote/">CURLOPT_QUOTE</a></b>(3)</p>
