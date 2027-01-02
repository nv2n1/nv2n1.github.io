---
title: "pfm_get_event_encoding(3)"
name: "pfm_get_event_encoding"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pfm_get_event_encoding/"
description: "pfm_get_event_encoding – get raw event encoding"
---

<p>pfm_get_event_encoding – get raw event encoding</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;perfmon/pfmlib.h&gt;
int pfm_get_event_encoding(const char *str,int dfl_plm, char **fstr, int *idx, uint64_t *code, int *count);</code></pre><h2>DESCRIPTION</h2>
<p>This function is used to retrieve the raw event encoding corresponding to the event string in <b>str</b>. Only one event per call can be encoded. As such, <b>str</b> can contain only one symbolic event name. The string may contain unit masks and modifiers. The default privilege level mask is passed in <b>dfl_plm</b>. It may be used depending on the event.</p>
<p>This function is <b>deprecated</b>. It is superseded by <b>pfm_get_os_event_encoding()</b> where the OS is set to <b>PFM_OS_NONE</b>. Encoding is retrieve through the <b>pfm_pmu_encode_arg_t</b> structure.</p>
<p>The following examples illustrates the transition:</p>

<pre>   int i, count = 0;
   uint64_t *codes;
   ret = pfm_get_event_encoding(&quot;RETIRED_INSTRUCTIONS&quot;, PFM_PLM3, NULL, &amp;codes, &amp;count);
   if (ret != PFM_SUCCESS)
      err(1&quot;, cannot get encoding %s&quot;, pfm_strerror(ret));
   for(i=0; i &lt; count; i++)
      printf(&quot;count[%d]=0x%&quot;PRIx64&quot;\n&quot;, i, codes[i]);</pre>
<p>is equivalent to:</p>

<pre>   pfm_pmu_encode_arg_t arg;
   int i;
   memset(&amp;arg, 0, sizeof(arg));
   arg.size = sizeof(arg);
   ret = pfm_get_os_event_encoding(&quot;RETIRED_INSTRUCTIONS&quot;, PFM_PLM3, PFM_OS_NONE, &amp;arg);
   if (ret != PFM_SUCCESS)
      err(1&quot;, cannot get encoding %s&quot;, pfm_strerror(ret));
   for(i=0; i &lt; arg.count; i++)
      printf(&quot;count[%d]=0x%&quot;PRIx64&quot;\n&quot;, i, arg.codes[i]);
   free(arg.codes);
The encoding may take several 64-bit integers. The function can use the array passed in <b>code</b> if the number
of entries passed in <b>count</b> is big enough. However, if both <b>*codes</b> is <b>NULL</b> and <b>count</b>
is 0, the function allocates the memory necessary to store the encoding. It is up to the caller to
eventually free the memory. The number of 64-bit entries in <b>codes</b> is reflected in <b>*count</b> upon
return regardless of whether the <b>codes</b> was allocated or used as is. If the number of 64-bit integers is
greater than one, then the order in which each component is returned is PMU-model specific. Refer to the PMU
specific man page.
The raw encoding means the encoding as mandated by the underlying PMU model. It may not be directly suitable
to pass to a kernel API. You may want to use API-specific library calls to ensure the correct encoding is passed.
If <b>fstr</b> is not NULL, it will point to the fully qualified event string upon successful return. The string
contains the event name, any umask set, and the value of all the modifiers. It reflects what the encoding will
actually measure. The function allocates the memory to store the string. The caller must eventually free the
string.
Here is a example of how this function could be used:
#include &lt;inttypes.h&gt;
#include &lt;err.h&gt;
#include &lt;perfmon/pfmlib.h&gt;
int main(int argc, char **argv)
{
   uint64_t *codes 0;
   int count = 0;
   int ret;
   ret = pfm_initialize();
   if (ret != PFMLIB_SUCCESS)
      err(1&quot;, cannot initialize library %s&quot;, pfm_strerror(ret));
   ret = pfm_get_event_encoding(&quot;RETIRED_INSTRUCTIONS&quot;, PFM_PLM3, NULL, &amp;codes, &amp;count);
   if (ret != PFM_SUCCESS)
      err(1&quot;, cannot get encoding %s&quot;, pfm_strerror(ret));
   for(i=0; i &lt; count; i++)
      printf(&quot;count[%d]=0x%&quot;PRIx64&quot;\n&quot;, i, codes[i]);
   free(codes);
   return 0;
}</pre> <h2>RETURN</h2>
<p>The function returns in <b>*codes</b> the encoding of the event and in <b>*count</b> the number of 64-bit integers to support that encoding. Upon success, <b>PFM_SUCCESS</b> is returned otherwise a specific error code is returned.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>PFM_ERR_TOOSMALL</b></dt> 
<dd>The <b>code</b> argument is too small for the encoding.</dd> 
<dt><b>PFM_ERR_INVAL</b></dt> 
<dd>The <b>code</b> or <b>count</b> argument is <b>NULL</b> or the <b>str</b> contains more than one symbolic event.</dd> 
<dt><b>PFM_ERR_NOMEM</b></dt> 
<dd>Not enough memory.</dd> 
<dt><b>PFM_ERR_NOTFOUND</b></dt> 
<dd>Event not found.</dd> 
<dt><b>PFM_ERR_ATTR</b></dt> 
<dd>Invalid event attribute (unit mask or modifier)</dd> 
<dt><b>PFM_ERR_ATTR_VAL</b></dt> 
<dd>Invalid modifier value.</dd> 
<dt><b>PFM_ERR_ATTR_SET</b></dt> 
<dd>attribute already set, cannot be changed.</dd> 
<dt><b>PFM_ERR_ATTR_UMASK</b></dt> 
<dd>Missing unit mask.</dd> 
<dt><b>PFM_ERR_ATTR_FEATCOMB</b></dt> 
<dd>Unit masks or features cannot be combined into a single event.</dd>
</dl> <h2>AUTHOR</h2>
<p>Stephane Eranian &lt;eranian@gmail.com&gt;</p> <h2>SEE ALSO</h2>
<p>pfm_get_os_event_encoding(3)</p>
