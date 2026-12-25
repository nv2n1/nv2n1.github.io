---
title: "curlopt_ssh_host_public_key_md5(3)"
name: "curlopt_ssh_host_public_key_md5"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_ssh_host_public_key_md5/"
description: "curlopt_ssh_host_public_key_md5 – MD5 checksum of SSH server public key"
---

<p>CURLOPT_SSH_HOST_PUBLIC_KEY_MD5 – MD5 checksum of SSH server public key</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_SSH_HOST_PUBLIC_KEY_MD5,
                          char *md5);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a char pointer pointing to a string containing 32 hexadecimal digits. The string should be the 128-bit MD5 checksum of the remote host's public key, and libcurl aborts the connection to the host unless the MD5 checksum match.</p>
<p>MD5 is a weak algorithm. We strongly recommend using <i>CURLOPT_SSH_HOST_PUBLIC_KEY_SHA256(3)</i> instead.</p>
<p>The application does not have to keep the string around after setting this option.</p>
<p>Using this option multiple times makes the last set string override the previous ones. Set it to NULL to disable its use again.</p>
<p>This option is only applied when libcurl creates a new SSH connection. Once a connection has been created and successfully verified with this MD5 check, it is deemed vetted and may be reused by libcurl without performing the MD5 verification again, even if you later change or disable this option or switch to other verification mechanisms such as <i><a href="/docs/linux/man/3-curlopt_ssh_knownhosts/">CURLOPT_SSH_KNOWNHOSTS</a>(3)</i> or <i>CURLOPT_SSH_HOST_PUBLIC_KEY_SHA256(3)</i>. Any such changes only affect future new connections, not already established ones.</p>
<p>When MD5 verification is enabled for a connection via this option, libcurl uses that MD5-based check instead of the known hosts/host key callback verification path for that connection, so you must not assume that both the MD5 check and the known hosts/host key callback verification are performed for the same connection.</p> <h2>DEFAULT</h2>
<p>NULL</p> <h2>PROTOCOLS</h2>
<p>This functionality affects scp and sftp</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;sftp://example.com/file&quot;);
    curl_easy_setopt(curl, CURLOPT_SSH_HOST_PUBLIC_KEY_MD5,
                     &quot;afe17cd62a0f3b61f1ab9cb22ba269a7&quot;);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.17.1</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_ssh_auth_types/">CURLOPT_SSH_AUTH_TYPES</a></b>(3), <b>CURLOPT_SSH_HOST_PUBLIC_KEY_SHA256</b>(3), <b><a href="/docs/linux/man/3-curlopt_ssh_knownhosts/">CURLOPT_SSH_KNOWNHOSTS</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_ssh_public_keyfile/">CURLOPT_SSH_PUBLIC_KEYFILE</a></b>(3)</p>
