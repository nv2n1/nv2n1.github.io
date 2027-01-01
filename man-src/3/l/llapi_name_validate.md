---
title: "llapi_name_validate(3)"
name: "llapi_name_validate"
section: "3"
letter: "l"
url: "/docs/linux/man/3-llapi_name_validate/"
description: "llapi_name_validate() – check string contains only valid characters"
---

<p>llapi_name_validate() – check string contains only valid characters</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;lustre/lustreapi.h&gt;
int llapi_name_validate(const char *name, const char *extra_chars
, int maxlen);</code></pre><h2>DESCRIPTION</h2>
<p><b>llapi_name_validate()</b> verifies that the characters in <i>name</i> contain only alphanumeric characters, plus a limited number of other characters in <i>extra_chars</i>, and is not longer than <i>maxlen</i> bytes in length (excluding NUL terminator). This ensures that <i>name</i> is suitable for use in filesystem identifiers such as the filesystem name, OST pool name, nodemap name, and similar.</p> <h2>RETURN VALUE</h2>
<p><b>llapi_name_validate()</b> returns 0 on success, or a negative errno value on failure.</p> <h2>ERRORS</h2>
<dl> 
<dt><small>EINVAL</small></dt> 
<dd>The supplied <b>name</b> contained an illegal character.</dd> 
<dt><small>ENAMETOOLONG</small></dt> 
<dd>The supplied <b>name</b> exceeded <b>maxlen</b> characters without a NUL terminator.</dd> 
<dt><small>ENXIO</small></dt> 
<dd>The <b>name</b> was NULL or empty.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Check if <b>fsname</b> contains only alphanumeric, dash ('<b>-</b>'), and underscore ('<b>_</b>') characters and does not exceed the maximum filesystem name length:</p>

<pre>#include &lt;string.h&gt;
#include &lt;lustre/lustreapi.h&gt;
int main(int argc, char *argv[])
{
        char fsname[] = &quot;newfs123&quot;;
        rc = llapi_name_validate(fsname, &quot;-_&quot;, LUSTRE_MAXFSNAME);
        if (rc &lt; 0) {
                fprintf(stderr, &quot;%s: fsname '%s' invalid: %s\n&quot;,
                        argv[1], fsname, strerror(errno));
                return rc;
        }
}
</pre> <h2>AVAILABILITY</h2>
<p><b>llapi_name_validate</b> is part of the <b>lustre</b>(7) filesystem package since release 2.18.0.</p> <h2>SEE ALSO</h2>
<p><b>lustreapi</b>(7)</p>
