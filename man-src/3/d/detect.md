---
title: "detect(3)"
name: "detect"
section: "3"
letter: "d"
url: "/docs/linux/man/3-detect/"
description: "detect, detect_r – Detecting character set and measuring accuracy of charset"
---

<p>detect, detect_r – Detecting character set and measuring accuracy of charset</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;chardet.h&gt;
short detect (char * inbuf, DetectObj ** outbuf);
short detect_r (char * inbuf, size_t inlen, DetectObj ** outbuf);</code></pre><h2>DESCRIPTION</h2>
<p>Storing charset and accuracy of <b>inbuf to</b> <b>outbuf</b></p>
<p>The <b>detect</b> API is deprecated becase this api is not binary safe. Use or replace to <b>detect_r</b> api.</p>
 <h3>Arguments:</h3>
<dl> 
<dt><b>inbuf</b></dt> 
<dd>input string for detecting  </dd> 
<dt><b>inlen</b></dt> 
<dd>length of input string for detecting  </dd> 
<dt><b>outbuf</b></dt> 
<dd>Storing inforamtion of <b>inbuf.</b> The structure of <b>outbuf</b> is follows.  <pre>	typedef struct DetectObject {
		char * encoding;
		float confidence;
	} DetectObj;</pre> <p>The <b>outbuf</b> variable must be initialized by <b>detect_obj_init</b> API before calling this detect api.</p>  </dd>
</dl> <h2>RETURN VALUE</h2>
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
	DetectObj *obj;
	char * checkstr = &quot;안녕하세요&quot;;
	if ( (obj = detect_obj_init ()) == NULL ) {
		fprintf (stderr, &quot;Memory Allocation failed\n&quot;);
		return CHARDET_MEM_ALLOCATED_FAIL;
	}
	//switch (detect (checkstr, &amp;obj))
	switch (detect_r (checkstr, strlen (checkstr), &amp;obj))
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
    return 0;
}</pre>
 <h2>AUTHORS</h2>
<p>JoungKyun.Kim &lt;http://oops.org&gt;</p>
 <h2>BUG REPORTS</h2>
<p>Use QnA board on https://github.com/Joungkyun/libchardet/issues</p>
 <h2>SEE ALSO</h2>
<p>detect_handledata(3), detect_obj_init(3), detect_obj_free(3)</p>
