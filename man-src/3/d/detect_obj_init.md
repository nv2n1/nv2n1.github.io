---
title: "detect_obj_init(3)"
name: "detect_obj_init"
section: "3"
letter: "d"
url: "/docs/linux/man/3-detect_obj_init/"
description: "detect_obj_init – initialize DetectObject structure"
---

<p>detect_obj_init – initialize DetectObject structure</p>
 <h2>SNOPSIS</h2>
<p><i>#include &lt;chardet.h&gt;</i> <br/> <i>DetectObj chardet_obj_init (void);</i></p>
 <h2>DESCRIPTION</h2>
<p>initialize <b>DetectObj</b> structure that is stored chardet informations.</p>
 <h2>RETURN VALUE</h2>
<p>Returns <b>DetectObject</b> structure. The return value is must freed by <b>chardet_obj_free</b> api.</p>
<pre>	typedef struct DetectObject {
		char * encoding;
		float confidence;
		short bom;
	} DetectObj;</pre>
 <h2>EXAMPLE</h2>
<pre>#include &lt;chardet.h&gt;
int main (void) {
	DetectObj *obj;
	if ( (obj = detect_obj_init ()) == NULL ) {
		fprintf (stderr, &quot;Memory Allocation failed\n&quot;);
		return CHARDET_MEM_ALLOCATED_FAIL;
	}
	switch (detect (&quot;¾È³çÇÏ¼¼¿ä&quot;, &amp;obj)) {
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
<p>detect_obj_free(3), detect(3), detect_handledata(3)</p>
