---
title: "curl_easy_option_next(3)"
name: "curl_easy_option_next"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curl_easy_option_next/"
description: "curl_easy_option_next – iterate over easy setopt options"
---

<p>curl_easy_option_next – iterate over easy setopt options</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
const struct curl_easyoption *
curl_easy_option_next(const struct curl_easyoption *prev);</code></pre><h2>DESCRIPTION</h2>
<p>This function returns a pointer to the first or the next <i>curl_easyoption</i> struct, providing an ability to iterate over all known options for <i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> in this instance of libcurl.</p>
<p>Pass a <b>NULL</b> argument as <b>prev</b> to get the first option returned, or pass in the current option to get the next one returned. If there is no more option to return, <i>curl_easy_option_next(3)</i> returns NULL.</p>
<p>The options returned by this functions are the ones known to this libcurl and information about what argument type they want.</p>
<p>If the <b>CURLOT_FLAG_ALIAS</b> bit is set in the flags field, it means the name is provided for backwards compatibility as an alias.</p> <h2>struct</h2>
<pre>typedef enum {
  CURLOT_LONG,    /* long (a range of values) */
  CURLOT_VALUES,  /*      (a defined set or bitmask) */
  CURLOT_OFF_T,   /* curl_off_t (a range of values) */
  CURLOT_OBJECT,  /* pointer (void *) */
  CURLOT_STRING,  /*         (char * to null-terminated buffer) */
  CURLOT_SLIST,   /*         (struct curl_slist *) */
  CURLOT_CBPTR,   /*         (void * passed as-is to a callback) */
  CURLOT_BLOB,    /* blob (struct curl_blob *) */
  CURLOT_FUNCTION /* function pointer */
} curl_easytype;
/* The CURLOPTTYPE_* id ranges can still be used to figure out what type/size
   to use for curl_easy_setopt() for the given id */
struct curl_easyoption {
  const char *name;
  CURLoption id;
  curl_easytype type;
  unsigned int flags;
};</pre> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  /* iterate over all available options */
  const struct curl_easyoption *opt;
  opt = curl_easy_option_next(NULL);
  while(opt) {
    printf(&quot;Name: %s\n&quot;, opt-&gt;name);
    opt = curl_easy_option_next(opt);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.73.0</p> <h2>RETURN VALUE</h2>
<p>A pointer to the <i>curl_easyoption</i> struct for the next option or NULL if no more options.</p> <h2>SEE ALSO</h2>
<p><b>curl_easy_option_by_id</b>(3), <b>curl_easy_option_by_name</b>(3), <b><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a></b>(3)</p>
