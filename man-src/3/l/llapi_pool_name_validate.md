---
title: "llapi_pool_name_validate(3)"
name: "llapi_pool_name_validate"
section: "3"
letter: "l"
url: "/docs/linux/man/3-llapi_pool_name_validate/"
description: "llapi_pool_name_validate() – check pool name contains only valid characters"
---

<p>llapi_pool_name_validate() – check pool name contains only valid characters</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;lustre/lustreapi.h&gt;
int llapi_pool_name_validate(const char **pool_name);</code></pre><h2>DESCRIPTION</h2>
<p><b>llapi_pool_name_validate()</b> verifies that the characters in <i>pool_name</i> contain only alphanumeric characters, '-', and '_', and is not longer than <i>LOV_MAXPOOLNAME</i> (15) bytes in length (excluding NUL terminator). If <i>pool_name</i> is of the form <i>fsname</i>.<i>pool_name</i> then the leading <i>fsname.</i> part of the pool name is removed and the <i>pool_name</i> pointer will only point at the pool name upon return. This ensures that <i>pool_name</i> is suitable for use in filesystem pool identifiers. If the removal of the leading <i>fsname.</i> component of the pool name is undesirable, then <b>llapi_name_validate</b>(3) should be used to verify the pool name.</p> <h2>RETURN VALUE</h2>
<p><b>llapi_pool_name_validate()</b> returns 0 on success, or a negative errno value on failure.</p> <h2>ERRORS</h2>
<dl> 
<dt><small>EINVAL</small></dt> 
<dd>The supplied <b>name</b> contained an illegal character.</dd> 
<dt><small>ENAMETOOLONG</small></dt> 
<dd>The supplied <b>name</b> exceeded <b>LOV_MAXPOOLNAME</b> characters without a NUL terminator.</dd> 
<dt><small>ENXIO</small></dt> 
<dd>The <b>name</b> was NULL or empty.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Check if <b>pool_name</b> can be used as a pool identifier.</p>

<pre>#include &lt;string.h&gt;
#include &lt;lustre/lustreapi.h&gt;
int main(int argc, char *argv[])
{
        char pool_name[] = &quot;newfs123.testpool&quot;;
        rc = llapi_pool_name_validate(&amp;pool_name);
        if (rc &lt; 0) {
                fprintf(stderr, &quot;%s: pool name '%s' invalid: %s\n&quot;,
                        argv[1], pool_name, strerror(errno));
                return rc;
        }
}
</pre> <h2>AVAILABILITY</h2>
<p><b>llapi_pool_name_validate</b> is part of the <b>lustre</b>(7) filesystem package since release 2.18.0.</p> <h2>SEE ALSO</h2>
<p><b>llapi_name_validate</b>(3), <b>lustreapi</b>(7)</p>
