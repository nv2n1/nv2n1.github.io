---

title: "hashkit_value(3)"
name: "hashkit_value"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hashkit_value/"
description: "hashkit_value – libhashkit Documentation"
---

<p>hashkit_value – libhashkit Documentation</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>#include &lt;libhashkit-1.0/hashkit.h&gt;</b></dt> 
<dd>Compile and link with -lhashkit</dd>
</dl><dl> 
<dt><b>uint32_t hashkit_value(hashkit_st &lt;#_CPPv410hashkit_st&gt; *hash, const char *key, size_t key_length)</b></dt> 

</dl><dl> 
<dt><b>Parameters</b></dt> 

</dl><ul> <li><b>hash</b> -- pointer to an initialized <b>hashkit_st</b> &lt;#_CPPv410hashkit_st&gt; struct</li> <li><b>key</b> -- the key to genereate a hash of</li> <li><b>key_length</b> -- the length of the <b>key</b> without any terminating zero byte</li>
</ul><h2>DESCRIPTION</h2>
<p>The <b>hashkit_value()</b> function generates a 32-bit hash value from the given key and key_length. The hash argument is an initialized hashkit object, and distribution type and hash function is used from this object while generating the value.</p> <h2>RETURN VALUE</h2>
<p>A 32-bit hash value.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-libhashkit/">libhashkit</a>(3) &lt;https://linux.die.net/man/3/libhashkit&gt;</b> <b><a href="/docs/linux/man/3-hashkit_create/">hashkit_create</a>(3) &lt;https://linux.die.net/man/3/hashkit_create&gt;</b> <b>hashkit_function(3) &lt;https://linux.die.net/man/3/hashkit_function&gt;</b> <b><a href="/docs/linux/man/3-hashkit_functions/">hashkit_functions</a>(3) &lt;https://linux.die.net/man/3/hashkit_functions&gt;</b></p>
