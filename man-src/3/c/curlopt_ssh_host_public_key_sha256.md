---
title: "CURLOPT_SSH_HOST_PUBLIC_KEY_SHA256(3)"
name: "curlopt_ssh_host_public_key_sha256"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_ssh_host_public_key_sha256/"
description: "CURLOPT_SSH_HOST_PUBLIC_KEY_SHA256 – SHA256 hash of SSH server public key"
---

<p>CURLOPT_SSH_HOST_PUBLIC_KEY_SHA256 – SHA256 hash of SSH server public key</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_SSH_HOST_PUBLIC_KEY_SHA256,
                          char *sha256);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a char pointer pointing to a string containing a Base64-encoded SHA256 hash of the remote host's public key. The transfer fails if the given hash does not match the hash the remote host provides.</p>
<p>The application does not have to keep the string around after setting this option.</p>
<p>Using this option multiple times makes the last set string override the previous ones. Set it to NULL to disable its use again.</p>
<p>This option is used to verify a new connection only. The SHA256 hash check is performed when libcurl establishes a new SSH connection; once that connection has been successfully verified, it is deemed vetted and may be reused without performing the SHA256 (or any other host key) verification again, even if you subsequently change SSH verification-related options. When this SHA256-based verification is enabled for a new connection, libcurl does not additionally consult <i><a href="/docs/linux/man/3-curlopt_ssh_knownhosts/">CURLOPT_SSH_KNOWNHOSTS</a>(3)</i> or SSH host key callbacks (including <i><a href="/docs/linux/man/3-curlopt_ssh_host_public_key_md5/">CURLOPT_SSH_HOST_PUBLIC_KEY_MD5</a>(3)</i>) for that connection, so you should not expect multiple host verification methods to be applied to the same new connection.</p> <h2>DEFAULT</h2>
<p>NULL</p> <h2>PROTOCOLS</h2>
<p>This functionality affects scp and sftp</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;sftp://example.com/file&quot;);
    curl_easy_setopt(curl, CURLOPT_SSH_HOST_PUBLIC_KEY_SHA256,
                     &quot;NDVkMTQxMGQ1ODdmMjQ3MjczYjAyOTY5MmRkMjVmNDQ=&quot;);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>NOTES</h2>
<p>Requires the libssh2 backend.</p> <h2>AVAILABILITY</h2>
<p>Added in curl 7.80.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_ssh_auth_types/">CURLOPT_SSH_AUTH_TYPES</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_ssh_host_public_key_md5/">CURLOPT_SSH_HOST_PUBLIC_KEY_MD5</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_ssh_public_keyfile/">CURLOPT_SSH_PUBLIC_KEYFILE</a></b>(3)</p>
