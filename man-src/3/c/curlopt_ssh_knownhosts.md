---
title: "curlopt_ssh_knownhosts(3)"
name: "curlopt_ssh_knownhosts"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_ssh_knownhosts/"
description: "curlopt_ssh_knownhosts – filename holding the SSH known hosts"
---

<p>CURLOPT_SSH_KNOWNHOSTS – filename holding the SSH known hosts</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_SSH_KNOWNHOSTS, char *fname);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a pointer to a null-terminated string holding the filename of the known_host file to use. The known_hosts file should use the OpenSSH file format. If this file is specified, libcurl only accepts connections with hosts that are known and present in that file, with a matching public key. Use <i><a href="/docs/linux/man/3-curlopt_ssh_keyfunction/">CURLOPT_SSH_KEYFUNCTION</a>(3)</i> to alter the default behavior on host and key matches and mismatches.</p>
<p>We strongly suggest users doing SCP or SFTP transfers to set this option to make sure that the network communication is done with the intended server and not an impostor.</p>
<p>The application does not have to keep the string around after setting this option.</p>
<p>Using this option multiple times makes the last set string override the previous ones. Set it to NULL to disable its use again.</p>
<p>This option is only consulted when libcurl establishes a new connection. Once a connection has been created and its host key verified against the known hosts file, it is deemed vetted and may be reused by libcurl without re-running the known hosts check, even if you later change SSH host verification options (including setting this option to NULL or using <i>CURLOPT_SSH_HOST_PUBLIC_KEY_SHA256(3)</i> or <i><a href="/docs/linux/man/3-curlopt_ssh_host_public_key_md5/">CURLOPT_SSH_HOST_PUBLIC_KEY_MD5</a>(3)</i>). Such changes only affect subsequently created connections; existing cached connections can continue to be reused with the verification that was in effect when they were first established. If you need to force re-verification with the new settings, use <i><a href="/docs/linux/man/3-curlopt_fresh_connect/">CURLOPT_FRESH_CONNECT</a>(3)</i> or <i><a href="/docs/linux/man/3-curlopt_forbid_reuse/">CURLOPT_FORBID_REUSE</a>(3)</i> to avoid reusing the old connection.</p> <h2>DEFAULT</h2>
<p>NULL</p> <h2>PROTOCOLS</h2>
<p>This functionality affects scp and sftp</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;sftp://example.com/file&quot;);
    curl_easy_setopt(curl, CURLOPT_SSH_KNOWNHOSTS,
                     &quot;/home/clarkkent/.ssh/known_hosts&quot;);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.19.6</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_ssh_auth_types/">CURLOPT_SSH_AUTH_TYPES</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_ssh_host_public_key_md5/">CURLOPT_SSH_HOST_PUBLIC_KEY_MD5</a></b>(3), <b>CURLOPT_SSH_HOST_PUBLIC_KEY_SHA256</b>(3)</p>
