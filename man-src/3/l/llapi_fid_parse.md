---
title: "llapi_fid_parse(3)"
name: "llapi_fid_parse"
section: "3"
letter: "l"
url: "/docs/linux/man/3-llapi_fid_parse/"
description: "llapi_fid_parse – parse ASCII FID string into binary lu_fid"
---

<p>llapi_fid_parse – parse ASCII FID string into binary lu_fid</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;lustre/lustreapi.h&gt;
int llapi_fid_parse(const char *fidstr, struct lu_fid *fid,
                    char **endptr);
</code></pre><h2>DESCRIPTION</h2>
<p><b>llapi_fid_parse()</b> converts an ASCII FID string into a binary <b>struct lu_fid</b> for use in other interfaces such as <b>llapi_layout_get_by_fid()</b>. <i>fidstr</i> should contain three numbers in the form <i>fid_seq</i>:<i>fid_oid</i>:<i>fid_ver</i> and may optionally be enclosed in square braces <b>[]</b>. It will skip any leading whitespace before the FID.</p>
<p>If <i>endptr</i> is not NULL, <b>llapi_fid_parse()</b> stores the address of the first invalid character in <i>*endptr</i>, or the character immediately following the end of the parsed FID.</p> <h2>RETURN VALUES</h2>
<p><b>llapi_fid_parse()</b> returns:</p>
<dl> 
<dt>0</dt> 
<dd>on success,</dd> 
<dt>&lt;0</dt> 
<dd>a negative errno on failure and sets errno.</dd>
</dl> <h2>ERRORS</h2>
<dl> 
<dt><b>-EINVAL</b></dt> 
<dd><i>fidstr</i> is NULL or does not contain a valid FID format.</dd> 
<dt><b>-ERANGE</b></dt> 
<dd><i>fidstr</i> contains numeric values that exceed valid values for a component.</dd>
</dl> <h2>EXAMPLES</h2>
<pre>#include &lt;lustre/lustreapi.h&gt;
int main(int argc, char *argv[])
{
        char fidstr = &quot;[0x200000004:0x2:0x0] [0x200000400:0x345:0x0]&quot;;
        struct lu_fid fid1, fid2;
        char *end;
        int rc;
        fidstr = argv[1];
        rc = llapi_fid_parse(fidstr, &amp;fid1, &amp;end);
        if (rc &lt; 0) {
                fprintf(stderr, &quot;invalid first FID '%s': %s\n&quot;,
                        fidstr, strerror(-rc));
                return -1;
        }
        fidstr = end;
        rc = llapi_fid_parse(fidstr, &amp;fid2, &amp;end);
        if (rc &lt; 0) {
                fprintf(stderr, &quot;invalid second FID '%s': %s\n&quot;,
                        fidstr, strerror(-rc));
                return -1;
        }
        printf(&quot;fid1=&quot; DFID &quot; fid2=&quot;DFID&quot;\n&quot;, PFID(&amp;fid1), PFID(&amp;fid2));
        return 0;
}</pre> <h2>AVAILABILITY</h2>
<p><b>llapi_fid_parse()</b> is part of the <b>lustre</b>(7) user application interface library since release 2.14.0</p> <h2>SEE ALSO</h2>
<p><b>llapi_path2parent</b>(3), <b>lustre</b>(7), <b>lustreapi</b>(7)</p>
