---
title: "curlopt_mail_rcpt(3)"
name: "curlopt_mail_rcpt"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_mail_rcpt/"
description: "curlopt_mail_rcpt – list of SMTP mail recipients"
---

<p>CURLOPT_MAIL_RCPT – list of SMTP mail recipients</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_MAIL_RCPT,
                          struct curl_slist *rcpts);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a pointer to a linked list of recipients to pass to the server in your SMTP mail request. The linked list should be a fully valid list of <b>struct curl_slist</b> structs properly filled in. Use <i><a href="/docs/linux/man/3-curl_slist_append/">curl_slist_append</a>(3)</i> to create the list and <i><a href="/docs/linux/man/3-curl_slist_free_all/">curl_slist_free_all</a>(3)</i> to clean up an entire list.</p>
<p>libcurl does not copy the list, it needs to be kept around until after the transfer has completed.</p>
<p>When performing a mail transfer, each recipient should be specified within a pair of angled brackets (&lt;&gt;). Should you not use an angled bracket as the first character, libcurl assumes you provided a single email address and encloses that address within brackets for you.</p>
<p>In order to specify DSN parameters (as per RFC 3461), the address has to be written in angled brackets, followed by the parameters.</p>
<p>When performing an address verification (<b>VRFY</b> command), each recipient should be specified as the username or username plus domain (as per Section 3.5 of RFC 5321).</p>
<p>When performing a mailing list expand (<b>EXPN</b> command), each recipient should be specified using the mailing list name, such as <i>Friends</i> or <i>London-Office</i>.</p>
<p>Using this option multiple times makes the last set list override the previous ones. Set it to NULL to disable its use again.</p> <h2>DEFAULT</h2>
<p>NULL</p> <h2>PROTOCOLS</h2>
<p>This functionality affects smtp only</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    struct curl_slist *list;
    list = curl_slist_append(NULL, &quot;root@localhost&quot;);
    list = curl_slist_append(list, &quot;person@example.com&quot;);
    list = curl_slist_append(list, &quot;&lt;other@example.com&gt; NOTIFY=SUCCESS&quot;);
    curl_easy_setopt(curl, CURLOPT_URL, &quot;smtp://example.com/&quot;);
    curl_easy_setopt(curl, CURLOPT_MAIL_RCPT, list);
    result = curl_easy_perform(curl);
    curl_slist_free_all(list);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.20.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_mail_auth/">CURLOPT_MAIL_AUTH</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_mail_from/">CURLOPT_MAIL_FROM</a></b>(3)</p>
