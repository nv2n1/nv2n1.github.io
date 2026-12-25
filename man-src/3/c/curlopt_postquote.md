---
title: "curlopt_postquote(3)"
name: "curlopt_postquote"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_postquote/"
description: "curlopt_postquote – (S)FTP commands to run after the transfer"
---

<p>CURLOPT_POSTQUOTE – (S)FTP commands to run after the transfer</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_POSTQUOTE,
                          struct curl_slist *cmds);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a pointer to a linked list of FTP or SFTP commands to pass to the server after your FTP transfer request. The commands are only issued if no error occur. The linked list should be a fully valid list of struct curl_slist structs properly filled in as described for <i><a href="/docs/linux/man/3-curlopt_quote/">CURLOPT_QUOTE</a>(3)</i>.</p>
<p>Using this option multiple times makes the last set list override the previous ones. Set it to NULL to disable its use again.</p>
<p>libcurl does not copy the list, it needs to be kept around until after the transfer has completed.</p> <h2>DEFAULT</h2>
<p>NULL</p> <h2>PROTOCOLS</h2>
<p>This functionality affects ftp and sftp</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  struct curl_slist *cmdlist = NULL;
  cmdlist = curl_slist_append(cmdlist, &quot;RNFR source-name&quot;);
  cmdlist = curl_slist_append(cmdlist, &quot;RNTO new-name&quot;);
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;ftp://example.com/foo.bin&quot;);
    /* pass in the FTP commands to run after the transfer */
    curl_easy_setopt(curl, CURLOPT_POSTQUOTE, cmdlist);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
  curl_slist_free_all(cmdlist);
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.1</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_prequote/">CURLOPT_PREQUOTE</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_quote/">CURLOPT_QUOTE</a></b>(3)</p>
