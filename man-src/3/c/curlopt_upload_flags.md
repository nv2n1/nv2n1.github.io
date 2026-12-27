---
title: "CURLOPT_UPLOAD_FLAGS(3)"
name: "curlopt_upload_flags"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_upload_flags/"
description: "CURLOPT_UPLOAD_FLAGS – upload flags for IMAP"
---

<p>CURLOPT_UPLOAD_FLAGS – upload flags for IMAP</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_UPLOAD_FLAGS, long bitmask);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a long as parameter, which is set to a bitmask, to tell libcurl which flags to send the server relating to uploaded files. The currently supported flags are:</p>
<dl> 
<dt>CURLULFLAG_ANSWERED</dt> 
<dd>Sets the <b>Answered</b> flag for IMAP uploads. Indicates that the message has been replied to.</dd> 
<dt>CURLULFLAG_DELETED</dt> 
<dd>Sets the <b>Deleted</b> flag for IMAP uploads. Marks the message for deletion rather than immediately removing it.</dd> 
<dt>CURLULFLAG_DRAFT</dt> 
<dd>Sets the <b>Draft</b> flag for IMAP uploads. Marks the message as an uncompleted composition.</dd> 
<dt>CURLULFLAG_FLAGGED</dt> 
<dd>Sets the <b>Flagged</b> flag for IMAP uploads. Marks the message for special attention.</dd> 
<dt>CURLULFLAG_SEEN</dt> 
<dd>Sets the <b>Seen</b> flag for IMAP uploads. Marks the message as read.</dd>
</dl> <h2>DEFAULT</h2>
<p>A bitmask with only the <b>CURLULFLAG_SEEN</b> flag set.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects imap and imaps</p> <h2>EXAMPLE</h2>
<pre>static size_t read_cb(char *ptr, size_t size, size_t nmemb, void *userdata)
{
  FILE *src = userdata;
  /* copy as much data as possible into the 'ptr' buffer, but no more than
     'size' * 'nmemb' bytes */
  size_t retcode = fread(ptr, size, nmemb, src);
  return retcode;
}
int main(void)
{
  CURL *curl;
  FILE *src = fopen(&quot;local-file&quot;, &quot;r&quot;);
  if(!src)
    return 1;
  curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_off_t fsize = 9876; /* set this to the size of the input file */
    /* we want to use our own read function */
    curl_easy_setopt(curl, CURLOPT_READFUNCTION, read_cb);
    /* enable uploading */
    curl_easy_setopt(curl, CURLOPT_UPLOAD, 1L);
    /* specify target */
    curl_easy_setopt(curl, CURLOPT_URL, &quot;imap://example.com:993/mailbox&quot;);
    /* provide username */
    curl_easy_setopt(curl, CURLOPT_USERNAME, &quot;user@example.com&quot;);
    /* provide password */
    curl_easy_setopt(curl, CURLOPT_PASSWORD, &quot;password&quot;);
    /* specify that uploaded mail should be considered flagged */
    curl_easy_setopt(curl, CURLOPT_UPLOAD_FLAGS, CURLULFLAG_FLAGGED);
    /* now specify which pointer to pass to our callback */
    curl_easy_setopt(curl, CURLOPT_READDATA, src);
    /* Set the size of the file to upload */
    curl_easy_setopt(curl, CURLOPT_INFILESIZE_LARGE, (curl_off_t)fsize);
    /* perform the upload */
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
  fclose(src);
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 8.13.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_upload/">CURLOPT_UPLOAD</a></b>(3)</p>
