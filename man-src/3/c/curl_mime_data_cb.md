---
title: "curl_mime_data_cb(3)"
name: "curl_mime_data_cb"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curl_mime_data_cb/"
description: "curl_mime_data_cb – set a callback-based data source for a mime part's body"
---

<p>curl_mime_data_cb – set a callback-based data source for a mime part's body</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
size_t readfunc(char *buffer, size_t size, size_t nitems, void *arg);
int seekfunc(void *arg, curl_off_t offset, int origin);
void freefunc(void *arg);
CURLcode curl_mime_data_cb(curl_mimepart *part, curl_off_t datasize,
                           curl_read_callback readfunc,
                           curl_seek_callback seekfunc,
                           curl_free_callback freefunc, void *arg);</code></pre><h2>DESCRIPTION</h2>
<p><i>curl_mime_data_cb(3)</i> sets the data source of a mime part's body content from a data read callback function.</p>
<p><i>part</i> is the part's to assign contents to.</p>
<p><i>datasize</i> is the number of bytes the read callback is expected to provide.</p>
<p><i>readfunc</i> is a pointer to a data read callback function, with a signature as shown by the above prototype. It may not be set to NULL.</p>
<p><i>seekfunc</i> is a pointer to a seek callback function, with a signature as shown by the above prototype. This function is used when resending data (i.e.: after a redirect); this pointer may be set to NULL, in which case a resend might not be not possible.</p>
<p><i>freefunc</i> is a pointer to a user resource freeing callback function, with a signature as shown by the above prototype. If no resource is to be freed, it may safely be set to NULL. This function is called upon mime structure freeing.</p>
<p><i>arg</i> is a user defined argument to callback functions.</p>
<p>The read callback function gets called by libcurl as soon as it needs to read data in order to send it to the peer - like if you ask it to upload or post data to the server. The data area pointed at by the pointer <i>buffer</i> should be filled up with at most <i>size</i> multiplied with <i>nitems</i> number of bytes by your function.</p>
<p>Your read function must then return the actual number of bytes that it stored in that memory area. Returning 0 signals end-of-file to the library and cause it to stop the current transfer.</p>
<p>If you stop the current transfer by returning 0 &quot;pre-maturely&quot; (i.e. before the server expected it, like when you have said you intend to upload N bytes and yet you upload less than N bytes), you may experience that the server &quot;hangs&quot; waiting for the rest of the data that does not come.</p>
<p>The read callback may return <i>CURL_READFUNC_ABORT</i> to stop the current operation immediately, resulting in a <i>CURLE_ABORTED_BY_CALLBACK</i> error code from the transfer.</p>
<p>The callback can return <i>CURL_READFUNC_PAUSE</i> to cause reading from this connection to pause. See <i><a href="/docs/linux/man/3-curl_easy_pause/">curl_easy_pause</a>(3)</i> for further details.</p>
<p>The seek function gets called by libcurl to rewind input stream data or to seek to a certain position. The function shall work like <a href="/docs/linux/man/3-fseek/">fseek</a>(3) or <a href="/docs/linux/man/3-lseek/">lseek</a>(3) and it gets SEEK_SET, SEEK_CUR or SEEK_END as argument for <i>origin</i>, although libcurl currently only passes SEEK_SET.</p>
<p>The callback function must return <i>CURL_SEEKFUNC_OK</i> on success, <i>CURL_SEEKFUNC_FAIL</i> to cause the upload operation to fail or <i>CURL_SEEKFUNC_CANTSEEK</i> to indicate that while the seek failed, libcurl is free to work around the problem if possible. The latter can sometimes be done by instead reading from the input or similar.</p>
<p>Care must be taken if the part is bound to a curl easy handle that is later duplicated: the <i>arg</i> pointer argument is also duplicated, resulting in the pointed item to be shared between the original and the copied handle. In particular, special attention should be given to the <i>freefunc</i> procedure code since it then gets called twice with the same argument.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects http, imap and smtp</p> <h2>EXAMPLE</h2>
<p>Sending a huge data string causes the same amount of memory to be allocated: to avoid overhead resources consumption, one might want to use a callback source to avoid data duplication. In this case, original data must be retained until after the transfer terminates.</p>
<pre>#include &lt;string.h&gt; /* for memcpy */
char hugedata[512000];
struct ctl {
  char *buffer;
  curl_off_t size;
  curl_off_t position;
};
size_t read_callback(char *buffer, size_t size, size_t nitems, void *arg)
{
  struct ctl *p = (struct ctl *)arg;
  size_t sz = (size_t)(p-&gt;size - p-&gt;position);
  nitems *= size;
  if(sz &gt; nitems)
    sz = nitems;
  if(sz)
    memcpy(buffer, p-&gt;buffer + p-&gt;position, sz);
  p-&gt;position += sz;
  return sz;
}
int seek_callback(void *arg, curl_off_t offset, int origin)
{
  struct ctl *p = (struct ctl *) arg;
  switch(origin) {
  case SEEK_END:
    offset += p-&gt;size;
    break;
  case SEEK_CUR:
    offset += p-&gt;position;
    break;
  }
  if(offset &lt; 0)
    return CURL_SEEKFUNC_FAIL;
  p-&gt;position = offset;
  return CURL_SEEKFUNC_OK;
}
int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    curl_mime *mime = curl_mime_init(curl);
    curl_mimepart *part = curl_mime_addpart(mime);
    struct ctl hugectl;
    hugectl.buffer = hugedata;
    hugectl.size = sizeof(hugedata);
    hugectl.position = 0;
    curl_mime_data_cb(part, hugectl.size, read_callback,
                      seek_callback, NULL, &amp;hugectl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.56.0</p> <h2>RETURN VALUE</h2>
<p>This function returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>. If <i><a href="/docs/linux/man/3-curlopt_errorbuffer/">CURLOPT_ERRORBUFFER</a>(3)</i> was set with <i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> there can be an error message stored in the error buffer when non-zero is returned.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curl_easy_duphandle/">curl_easy_duphandle</a></b>(3), <b>curl_mime_addpart</b>(3), <b>curl_mime_data</b>(3), <b>curl_mime_name</b>(3)</p>
