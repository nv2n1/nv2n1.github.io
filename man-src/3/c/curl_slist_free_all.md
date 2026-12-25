---

title: "curl_slist_free_all(3)"
name: "curl_slist_free_all"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curl_slist_free_all/"
description: "curl_slist_free_all – free an entire curl_slist list"
---

<p>curl_slist_free_all – free an entire curl_slist list</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
void curl_slist_free_all(struct curl_slist *list);</code></pre><h2>DESCRIPTION</h2>
<p>curl_slist_free_all() removes all traces of a previously built curl_slist linked list.</p>
<p>Passing in a NULL pointer in <i>list</i> makes this function return immediately with no action.</p>
<p>Any use of the <b>list</b> after this function has been called and have returned, is illegal.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *handle = curl_easy_init();
  struct curl_slist *slist = NULL;
  slist = curl_slist_append(slist, &quot;X-libcurl: coolness&quot;);
  if(!slist)
    return -1;
  curl_easy_setopt(handle, CURLOPT_HTTPHEADER, slist);
  curl_easy_perform(handle);
  curl_slist_free_all(slist); /* free the list again */
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.1</p> <h2>RETURN VALUE</h2>
<p>Nothing.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curl_slist_append/">curl_slist_append</a></b>(3)</p>
