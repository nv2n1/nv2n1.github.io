---
title: "CURLOPT_SSH_HOSTKEYDATA(3)"
name: "curlopt_ssh_hostkeydata"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_ssh_hostkeydata/"
description: "CURLOPT_SSH_HOSTKEYDATA – pointer to pass to the SSH host key callback"
---

<p>CURLOPT_SSH_HOSTKEYDATA – pointer to pass to the SSH host key callback</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_SSH_HOSTKEYDATA, void *pointer);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a void * as parameter. This <i>pointer</i> is passed along untouched to the callback set with <i>CURLOPT_SSH_HOSTKEYFUNCTION(3)</i>.</p> <h2>DEFAULT</h2>
<p>NULL</p> <h2>PROTOCOLS</h2>
<p>This functionality affects scp and sftp</p> <h2>EXAMPLE</h2>
<pre>struct mine {
  void *custom;
};
static int hostkeycb(void *clientp,   /* CURLOPT_SSH_HOSTKEYDATA */
                     int keytype,     /* CURLKHTYPE */
                     const char *key, /* host key to check */
                     size_t keylen)   /* length of the key */
{
  /* 'clientp' points to the callback_data struct */
  /* investigate the situation and return the correct value */
  return CURLKHMATCH_OK;
}
int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    struct mine callback_data;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;sftp://example.com/thisfile.txt&quot;);
    curl_easy_setopt(curl, CURLOPT_SSH_HOSTKEYFUNCTION, hostkeycb);
    curl_easy_setopt(curl, CURLOPT_SSH_HOSTKEYDATA, &amp;callback_data);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>NOTES</h2>
<p>Works only with the libssh2 backend.</p> <h2>AVAILABILITY</h2>
<p>Added in curl 7.84.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b>CURLOPT_SSH_HOSTKEYFUNCTION</b>(3)</p>
