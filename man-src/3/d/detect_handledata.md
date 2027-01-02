---
title: "detect_handledata(3)"
name: "detect_handledata"
section: "3"
letter: "d"
url: "/docs/linux/man/3-detect_handledata/"
description: "detect_handledata, detect_handledata_r – Detecting character set and measuring accuracy of charset"
---

<p>detect_handledata, detect_handledata_r – Detecting character set and measuring accuracy of charset</p>
 <h2>SNOPSYS</h2>
<p><b>#include &lt;chardet.h&gt;</b></p>
<p><b>short chardet_handledata (Detect ** handle, const char * inbuf, DetectObj ** outbuf);</b></p>
<p><b>short chardet_handledata_r (Detect ** handle, const char * inbuf, size_t inlen, DetectObj ** outbuf);</b></p>
 <h2>DESCRIPTION</h2>
<p>Storing charset and accuracy of <b>inbuf to</b> <b>outbuf</b></p>
<p>The <b>detect_handledata</b> API is deprecated becase this api is not binary safe. Use or replace to <b>detect_handledata_r</b> api.</p>
 <h3>Arguments:</h3>
<dl> 
<dt><b>handle</b></dt> 
<dd><b>Detect</b> handle resource that allocated by <b>detect_init</b> api.  </dd> 
<dt><b>inbuf</b></dt> 
<dd>input string for detecting  </dd> 
<dt><b>inlen</b></dt> 
<dd>length of input string for detecting  </dd> 
<dt><b>outbuf</b></dt> 
<dd>Stroing inforamtion of <b>inbuf.</b> The structure of <b>outbuf</b> is follows.  <pre>	typedef struct DetectObject {
		char * encoding;
		float confidence;
	} DetectObj;</pre> <p>The <b>outbuf</b> variable is must initialized by <b>detect_obj_init</b> API before calling this detect api.</p>  </dd>
</dl> <h2>RETURN VALUES</h2>
<p>Returns following condition as case by case.</p>

<dl> 
<dt><b>CHARDET_SUCCESS</b></dt> 
<dd>Detecting success  </dd> 
<dt><b>CHARDET_NO_RESULT</b></dt> 
<dd>Detection failure  </dd> 
<dt><b>CHARDET_NULL_OBJECT</b></dt> 
<dd>Don't initializing <b>outbuf</b> with <b>chardet_obj_init</b>  </dd> 
<dt><b>CHARDET_OUT_OF_MEMORY</b></dt> 
<dd>Occurring <b>out of memory</b> at internal API  </dd>
</dl> <h2>EXAMPLE</h2>
<pre>#include &lt;chardet.h&gt;
int main (void) {
	Detect    * d;
	DetectObj * obj;
	int i, arrayNum;
	char *str[] = {
		&quot;this is ascii&quot;,
		&quot;이건 euc-kr 입니다.&quot;
	};
	arrayNum = sizeof (str) / sizeof (str[0]);
	if ( (d = detect_init ()) == NULL ) {
		fprintf (stderr, &quot;chardet handle initialize failed\n&quot;);
		return CHARDET_MEM_ALLOCATED_FAIL;
	}
	for ( i=0; i&lt;arrayNum; i++ ) {
		detect_reset (&amp;d);
		if ( (obj = detect_obj_init ()) == NULL ) {
			fprintf (stderr, &quot;Memory Allocation failed\n&quot;);
			return CHARDET_MEM_ALLOCATED_FAIL;
		}
		//switch (detect_handledata (&amp;d, str[i], &amp;obj))
		switch (detect_handledata (&amp;d, str[i], strlen(str[i]), &amp;obj))
		{
			case CHARDET_OUT_OF_MEMORY :
				fprintf (stderr, &quot;On handle processing, occured out of memory\n&quot;);
				detect_obj_free (&amp;obj);
				return CHARDET_OUT_OF_MEMORY;
			case CHARDET_NULL_OBJECT :
				fprintf (stderr,
						&quot;2st argument of chardet() is must memory allocation &quot;
						&quot;with detect_obj_init API\n&quot;);
				return CHARDET_NULL_OBJECT;
		}
		# check support obj-&gt;bom with CHARDET_BOM_CHECK constant
		printf (&quot;encoding: %s, confidence: %f, exists bom: %d\n&quot;, obj-&gt;encoding, obj-&gt;confidence, obj-&gt;bom);
		detect_obj_free (&amp;obj);
	}
	detect_destroy (&amp;d);
    return 0;
}</pre>
 <h2>AUTHORS</h2>
<p>JoungKyun.Kim &lt;http://oops.org&gt;</p>
 <h2>BUG REPORTS</h2>
<p>Use QnA board on https://github.com/Joungkyun/libchardet/issues</p>
 <h2>SEE ALSO</h2>
<p>detect_obj_init(3), detect_obj_free(3), detect_init(3), detect_reset(3), detect_destroy(3)</p>
