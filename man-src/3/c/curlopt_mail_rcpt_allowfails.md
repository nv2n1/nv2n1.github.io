---
title: "CURLOPT_MAIL_RCPT_ALLOWFAILS(3)"
name: "curlopt_mail_rcpt_allowfails"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_mail_rcpt_allowfails/"
description: "CURLOPT_MAIL_RCPT_ALLOWFAILS – allow RCPT TO command to fail for some recipients"
---

<p>CURLOPT_MAIL_RCPT_ALLOWFAILS – allow RCPT TO command to fail for some recipients</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_MAIL_RCPT_ALLOWFAILS,
                          long allow);</code></pre><h2>DESCRIPTION</h2>
<p>If <i>allow</i> is set to 1L, allow RCPT TO command to fail for some recipients.</p>
<p>When sending data to multiple recipients, by default curl aborts the SMTP conversation if either one of the recipients causes the RCPT TO command to return an error.</p>
<p>The default behavior can be changed by setting <i>allow</i> to 1L which makes libcurl ignore errors for individual recipients and proceed with the remaining accepted recipients.</p>
<p>If all recipients trigger RCPT TO failures and this flag is specified, curl aborts the SMTP conversation and returns the error received from to the last RCPT TO command.</p> <h2>DEFAULT</h2>
<p>0</p> <h2>PROTOCOLS</h2>
<p>This functionality affects smtp only</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    struct curl_slist *list;
    CURLcode result;
    /* Adding one valid and one invalid email address */
    list = curl_slist_append(NULL, &quot;person@example.com&quot;);
    list = curl_slist_append(list, &quot;invalidemailaddress&quot;);
    curl_easy_setopt(curl, CURLOPT_URL, &quot;smtp://example.com/&quot;);
    curl_easy_setopt(curl, CURLOPT_MAIL_RCPT_ALLOWFAILS, 1L);
    result = curl_easy_perform(curl);
    curl_slist_free_all(list);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>HISTORY</h2>
<p>This option was called CURLOPT_MAIL_RCPT_ALLLOWFAILS (with three instead of two letter L) before 8.2.0</p> <h2>AVAILABILITY</h2>
<p>Added in curl 8.2.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_mail_from/">CURLOPT_MAIL_FROM</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_mail_rcpt/">CURLOPT_MAIL_RCPT</a></b>(3)</p>
