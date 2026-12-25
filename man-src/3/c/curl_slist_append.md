---

title: "curl_slist_append(3)"
name: "curl_slist_append"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curl_slist_append/"
description: "curl_slist_append – add a string to an slist"
---

<p>curl_slist_append – add a string to an slist</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
struct curl_slist *curl_slist_append(struct curl_slist *list,
                                     const char *string);</code></pre><h2>DESCRIPTION</h2>
<p><i><a href="/docs/linux/man/3-curl_slist_append/">curl_slist_append</a>(3)</i> appends a string to a linked list of strings. The existing <b>list</b> should be passed as the first argument and the new list is returned from this function. Pass in NULL in the <b>list</b> argument to create a new list. The specified <b>string</b> has been appended when this function returns. <i><a href="/docs/linux/man/3-curl_slist_append/">curl_slist_append</a>(3)</i> copies the string. The <b>string</b> argument must be a valid string pointer and cannot be NULL.</p>
<p>The list should be freed (after usage) with <i><a href="/docs/linux/man/3-curl_slist_free_all/">curl_slist_free_all</a>(3)</i>. Its nodes and pointed content may not be altered outside this function.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *handle = curl_easy_init();
  struct curl_slist *slist = NULL;
  struct curl_slist *temp = NULL;
  slist = curl_slist_append(slist, &quot;pragma:&quot;);
  if(!slist)
    return -1;
  temp = curl_slist_append(slist, &quot;Accept:&quot;);
  if(!temp) {
    curl_slist_free_all(slist);
    return -1;
  }
  slist = temp;
  curl_easy_setopt(handle, CURLOPT_HTTPHEADER, slist);
  curl_easy_perform(handle);
  curl_slist_free_all(slist); /* free the list again */
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.1</p> <h2>RETURN VALUE</h2>
<p>A null pointer is returned if anything went wrong, otherwise the new list pointer is returned. To avoid overwriting an existing non-empty list on failure, the new list should be returned to a temporary variable which can be tested for NULL before updating the original list pointer.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curl_slist_free_all/">curl_slist_free_all</a></b>(3)</p>
