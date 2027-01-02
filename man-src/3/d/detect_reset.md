---
title: "detect_reset(3)"
name: "detect_reset"
section: "3"
letter: "d"
url: "/docs/linux/man/3-detect_reset/"
description: "detect_reset – reset Detect structure"
---

<p>detect_reset – reset Detect structure</p>
 <h2>SNOPSIS</h2>
<p><i>#include &lt;chardet.h&gt;</i> <br/> <i>void chardet_reset (Detect **handle);</i></p>
 <h2>DESCRIPTION</h2>
<p>reset Detect structure</p>
 <h2>RETURN VALUE</h2>
<p>void</p> <h2>EXAMPLE</h2>
<pre>#include &lt;chardet.h&gt;
int main (void) {
	Detect    * d;
	DetectObj * obj;
	int i, arrayNum;
	char *str[] = {
		&quot;this is ascii&quot;,
		&quot;ÀÌ°Ç euc-kr ÀÔ´Ï´Ù.&quot;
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
		switch (detect_handledata (&amp;d, &quot;¾È³çÇÏ¼¼¿ä&quot;, &amp;obj)) {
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
<p>detect_obj_init(3), detect_obj_free(3), detect_init(3), detect_handledata(3), detect_destroy(3)</p>
