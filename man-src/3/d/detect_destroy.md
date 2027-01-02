---
title: "detect_destroy(3)"
name: "detect_destroy"
section: "3"
letter: "d"
url: "/docs/linux/man/3-detect_destroy/"
description: "detect_destroy – free Detector structure"
---

<p>detect_destroy – free Detector structure</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;chardet.h&gt;
void detect_destroy (Detect ** handle);</code></pre><h2>DESCRIPTION</h2>
<p>Free resource that allocated by <b>detect_init</b> api.</p>
 <h2>RETURN VALUE</h2>
<p>void</p>
 <h2>EXAMPLE</h2>
<pre>#include &lt;chardet.h&gt;
int main (void) {
	Detect    * d;
	DetectObj * obj;
	if ( (d = detect_init ()) == NULL ) {
		fprintf (stderr, &quot;chardet handle initialize failed\n&quot;);
		return CHARDET_MEM_ALLOCATED_FAIL;
	}
	detect_reset (&amp;d);
	if ( (obj = detect_obj_init ()) == NULL ) {
		fprintf (stderr, &quot;Memory Allocation failed\n&quot;);
		return CHARDET_MEM_ALLOCATED_FAIL;
	}
	switch (detect_handledata (&amp;d, &quot;안녕하세요&quot;, &amp;obj)) {
		case CHARDET_OUT_OF_MEMORY :
			fprintf (stderr, &quot;On handle processing, occured out of memory\n&quot;);
			detect_obj_free (&amp;obj);
			return CHARDET_OUT_OF_MEMORY;
		case CHARDET_NULL_OBJECT :
			fprintf (stderr,
					&quot;3st argument of chardet_handledata() is must memory allocation &quot;
					&quot;with detect_obj_init API\n&quot;);
			return CHARDET_NULL_OBJECT;
	}
	# check support obj-&gt;bom with CHARDET_BOM_CHECK constant
	printf (&quot;encoding: %s, confidence: %f, exists bom: %d\n&quot;, obj-&gt;encoding, obj-&gt;confidence, obj-&gt;bom);
	detect_obj_free (&amp;obj);
	detect_destroy (&amp;d);
    return 0;
}</pre>
 <h2>AUTHORS</h2>
<p>JoungKyun.Kim &lt;http://oops.org&gt;</p>
 <h2>BUG REPORTS</h2>
<p>Use QnA board on https://github.com/Joungkyun/libchardet/issues</p>
 <h2>SEE ALSO</h2>
<p>detect_init(3), detect_reset(3)</p>
