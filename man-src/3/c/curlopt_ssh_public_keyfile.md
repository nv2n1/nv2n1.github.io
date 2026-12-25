---
title: "curlopt_ssh_public_keyfile(3)"
name: "curlopt_ssh_public_keyfile"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_ssh_public_keyfile/"
description: "curlopt_ssh_public_keyfile – public key file for SSH auth"
---

<p>CURLOPT_SSH_PUBLIC_KEYFILE – public key file for SSH auth</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_SSH_PUBLIC_KEYFILE,
                          char *filename);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a char pointer pointing to a <i>filename</i> for your public key. If not used, libcurl defaults to <b>$HOME/.ssh/id_dsa.pub</b> if the HOME environment variable is set, and &quot;id_dsa.pub&quot; in the current directory if HOME is not set.</p>
<p>If NULL (or an empty string) is passed to this option, libcurl passes no public key to the SSH library, which then rather derives it from the private key. If the SSH library cannot derive the public key from the private one and no public one is provided, the transfer fails.</p>
<p>The application does not have to keep the string around after setting this option.</p> <h2>DEFAULT</h2>
<p>NULL</p> <h2>PROTOCOLS</h2>
<p>This functionality affects scp and sftp</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;sftp://example.com/file&quot;);
    curl_easy_setopt(curl, CURLOPT_SSH_PUBLIC_KEYFILE,
                     &quot;/home/clarkkent/.ssh/id_rsa.pub&quot;);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>HISTORY</h2>
<p>The &quot;&quot; trick was added in 7.26.0</p> <h2>AVAILABILITY</h2>
<p>Added in curl 7.16.1</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_ssh_auth_types/">CURLOPT_SSH_AUTH_TYPES</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_ssh_private_keyfile/">CURLOPT_SSH_PRIVATE_KEYFILE</a></b>(3)</p>
