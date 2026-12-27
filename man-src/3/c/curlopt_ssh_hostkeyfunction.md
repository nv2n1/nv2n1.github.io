---
title: "CURLOPT_SSH_HOSTKEYFUNCTION(3)"
name: "curlopt_ssh_hostkeyfunction"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_ssh_hostkeyfunction/"
description: "CURLOPT_SSH_HOSTKEYFUNCTION – callback to check host key"
---

<p>CURLOPT_SSH_HOSTKEYFUNCTION – callback to check host key</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
int keycallback(void *clientp,
                int keytype,
                const char *key,
                size_t keylen);
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_SSH_HOSTKEYFUNCTION,
                          keycallback);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a pointer to your callback function, which should match the prototype shown above. It overrides <i><a href="/docs/linux/man/3-curlopt_ssh_knownhosts/">CURLOPT_SSH_KNOWNHOSTS</a>(3)</i>.</p>
<p>This callback gets called when the verification of the SSH host key is needed.</p>
<p><b>key</b> is <b>keylen</b> bytes long and is the key to check. <b>keytype</b> says what type it is, from the <b>CURLKHTYPE_</b>* series in the <b>curl_khtype</b> enum.</p>
<p><b>clientp</b> is a custom pointer set with <i>CURLOPT_SSH_HOSTKEYDATA(3)</i>.</p>
<p>The callback must return one of the following return codes to tell libcurl how to act:</p>
<dl> 
<dt>CURLKHMATCH_OK</dt> 
<dd>The host key is accepted, the connection should continue.</dd> 
<dt>CURLKHMATCH_MISMATCH</dt> 
<dd>the host key is rejected, the connection is canceled.</dd>
</dl> <h2>DEFAULT</h2>
<p>NULL</p> <h2>PROTOCOLS</h2>
<p>This functionality affects scp and sftp</p> <h2>EXAMPLE</h2>
<pre>struct mine {
  void *custom;
};
int hostkeycb(void *clientp,    /* passed with CURLOPT_SSH_HOSTKEYDATA */
              int keytype,      /* CURLKHTYPE */
              const char *key,  /* host key to check */
              size_t keylen)    /* length of the key */
{
  /* 'clientp' points to the callback_data struct */
  /* investigate the situation and return the correct value */
  return CURLKHMATCH_OK;
}
int main(void)
{
  struct mine callback_data;
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;sftp://example.com/thisfile.txt&quot;);
    curl_easy_setopt(curl, CURLOPT_SSH_HOSTKEYFUNCTION, hostkeycb);
    curl_easy_setopt(curl, CURLOPT_SSH_HOSTKEYDATA, &amp;callback_data);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>NOTES</h2>
<p>Work only with the libssh2 backend.</p> <h2>AVAILABILITY</h2>
<p>Added in curl 7.84.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b>CURLOPT_SSH_HOSTKEYDATA</b>(3), <b><a href="/docs/linux/man/3-curlopt_ssh_knownhosts/">CURLOPT_SSH_KNOWNHOSTS</a></b>(3)</p>
