---
title: "curlopt_ssh_keydata(3)"
name: "curlopt_ssh_keydata"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_ssh_keydata/"
description: "curlopt_ssh_keydata – pointer passed to the SSH key callback"
---

<p>CURLOPT_SSH_KEYDATA – pointer passed to the SSH key callback</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_SSH_KEYDATA, void *pointer);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a void * as parameter. This <i>pointer</i> is passed along verbatim to the callback set with <i><a href="/docs/linux/man/3-curlopt_ssh_keyfunction/">CURLOPT_SSH_KEYFUNCTION</a>(3)</i>.</p> <h2>DEFAULT</h2>
<p>NULL</p> <h2>PROTOCOLS</h2>
<p>This functionality affects scp and sftp</p> <h2>EXAMPLE</h2>
<pre>struct mine {
  void *custom;
};
static int keycb(CURL *easy,
                 const struct curl_khkey *knownkey,
                 const struct curl_khkey *foundkey,
                 enum curl_khmatch match,
                 void *clientp)
{
  /* 'clientp' points to the callback_data struct */
  /* investigate the situation and return the correct value */
  return CURLKHSTAT_FINE_ADD_TO_FILE;
}
int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    struct mine callback_data;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;sftp://example.com/thisfile.txt&quot;);
    curl_easy_setopt(curl, CURLOPT_SSH_KEYFUNCTION, keycb);
    curl_easy_setopt(curl, CURLOPT_SSH_KEYDATA, &amp;callback_data);
    curl_easy_setopt(curl, CURLOPT_SSH_KNOWNHOSTS, &quot;/home/user/known_hosts&quot;);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.19.6</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_ssh_keydata/">CURLOPT_SSH_KEYDATA</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_ssh_knownhosts/">CURLOPT_SSH_KNOWNHOSTS</a></b>(3)</p>
