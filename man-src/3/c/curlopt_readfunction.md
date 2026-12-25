---
title: "curlopt_readfunction(3)"
name: "curlopt_readfunction"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_readfunction/"
description: "curlopt_readfunction – read callback for data uploads"
---

<p>CURLOPT_READFUNCTION – read callback for data uploads</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
size_t read_callback(char *buffer, size_t size, size_t nitems, void *userdata);
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_READFUNCTION, read_callback);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a pointer to your callback function, as the prototype shows above.</p>
<p>This callback function gets called by libcurl as soon as it needs to read data in order to send it to the peer - like if you ask it to upload or post data to the server. The data area pointed at by the pointer <i>buffer</i> should be filled up with at most <i>nitems</i> number of bytes by your function. <i>size</i> is always 1.</p>
<p>Set the <i>userdata</i> argument with the <i><a href="/docs/linux/man/3-curlopt_readdata/">CURLOPT_READDATA</a>(3)</i> option.</p>
<p>Your function must return the actual number of bytes that it stored in the data area pointed at by the pointer <i>buffer</i>. Returning 0 signals end-of-file to the library and causes it to stop the current transfer.</p>
<p>If you stop the current transfer by returning 0 &quot;pre-maturely&quot; (i.e before the server expected it, like when you have said you would upload N bytes and you upload less than N bytes), you may experience that the server &quot;hangs&quot; waiting for the rest of the data that is not sent.</p>
<p>The read callback may return <i>CURL_READFUNC_ABORT</i> to stop the current operation immediately, resulting in a <i>CURLE_ABORTED_BY_CALLBACK</i> error code from the transfer.</p>
<p>The callback can return <i>CURL_READFUNC_PAUSE</i> to cause reading from this connection to pause. See <i><a href="/docs/linux/man/3-curl_easy_pause/">curl_easy_pause</a>(3)</i> for further details.</p>
<p><b>Bugs</b>: when doing TFTP uploads, you must return the exact amount of data that the callback wants, or it is considered the final packet by the server end and the transfer ends there.</p>
<p>If you set this callback pointer to NULL, or do not set it at all, the default internal read function is used. It is doing an fread() on the FILE * userdata set with <i><a href="/docs/linux/man/3-curlopt_readdata/">CURLOPT_READDATA</a>(3)</i>.</p>
<p>You can set the total size of the data you are sending by using <i><a href="/docs/linux/man/3-curlopt_infilesize_large/">CURLOPT_INFILESIZE_LARGE</a>(3)</i> or <i><a href="/docs/linux/man/3-curlopt_postfieldsize_large/">CURLOPT_POSTFIELDSIZE_LARGE</a>(3)</i>, depending on the type of transfer. For some transfer types it may be required and it allows for better error checking.</p>
<p>When this option is used in combination with telling libcurl to follow redirects with <i><a href="/docs/linux/man/3-curlopt_followlocation/">CURLOPT_FOLLOWLOCATION</a>(3)</i>, the data might need to be rewound and sent again. The <i><a href="/docs/linux/man/3-curlopt_seekfunction/">CURLOPT_SEEKFUNCTION</a>(3)</i> can then be invoked for that rewind operation.</p> <h2>DEFAULT</h2>
<p><a href="/docs/linux/man/3-fread/">fread</a>(3)</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>size_t read_callback(char *ptr, size_t size, size_t nmemb, void *userdata)
{
  FILE *readhere = (FILE *)userdata;
  curl_off_t nread;
  /* copy as much data as possible into the 'ptr' buffer, but no more than
     'size' * 'nmemb' bytes. */
  size_t retcode = fread(ptr, size, nmemb, readhere);
  nread = (curl_off_t)retcode;
  fprintf(stderr, &quot;*** We read %&quot; CURL_FORMAT_CURL_OFF_T
          &quot; bytes from file\n&quot;, nread);
  return retcode;
}
int main(int argc, char **argv)
{
  FILE *file = fopen(argv[1], &quot;rb&quot;);
  CURLcode result;
  CURL *curl = curl_easy_init();
  if(curl) {
    /* set callback to use */
    curl_easy_setopt(curl, CURLOPT_READFUNCTION, read_callback);
    /* pass in suitable argument to callback */
    curl_easy_setopt(curl, CURLOPT_READDATA, (void *)file);
    result = curl_easy_perform(curl);
  }
}</pre> <h2>HISTORY</h2>
<p>CURL_READFUNC_PAUSE return code was added in 7.18.0 and CURL_READFUNC_ABORT was added in 7.12.1.</p> <h2>AVAILABILITY</h2>
<p>Added in curl 7.1</p> <h2>RETURN VALUE</h2>
<p>This returns CURLE_OK.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_post/">CURLOPT_POST</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_readdata/">CURLOPT_READDATA</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_seekfunction/">CURLOPT_SEEKFUNCTION</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_upload/">CURLOPT_UPLOAD</a></b>(3), <b>CURLOPT_UPLOAD_BUFFERSIZE</b>(3), <b><a href="/docs/linux/man/3-curlopt_writefunction/">CURLOPT_WRITEFUNCTION</a></b>(3)</p>
