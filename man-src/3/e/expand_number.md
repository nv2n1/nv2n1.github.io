---

title: "expand_number(3)"
name: "expand_number"
section: "3"
letter: "e"
url: "/docs/linux/man/3-expand_number/"
description: "expand_number – format a number from human readable form"
---

<p><code>expand_number</code> – format a number from human readable form</p> <h2>LIBRARY</h2>
<p>library “libbsd”</p> <h2>SYNOPSIS</h2>
<pre><code>#include
    &lt;libutil.h&gt; (See libbsd(7)
    for include usage.)
  
  int
  
  expand_number(const char *buf,
    uint64_t *num);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>expand_number</code>() function unformats the <var>buf</var> string and stores a unsigned 64-bit quantity at address pointed out by the <var>num</var> argument.</p>
<p>The <code>expand_number</code>() function follows the SI power of two convention.</p>
<p>The prefixes are:</p>
<table> <tr> <td><b>Prefix</b></td> <td><b>Description</b></td> <td><b>Multiplier</b></td> </tr> <tr> <td><code>k</code></td> <td>kilo</td> <td>1024</td> </tr> <tr> <td><code>M</code></td> <td>mega</td> <td>1048576</td> </tr> <tr> <td><code>G</code></td> <td>giga</td> <td>1073741824</td> </tr> <tr> <td><code>T</code></td> <td>tera</td> <td>1099511627776</td> </tr> <tr> <td><code>P</code></td> <td>peta</td> <td>1125899906842624</td> </tr> <tr> <td><code>E</code></td> <td>exa</td> <td>1152921504606846976</td> </tr>
</table> <h2>RETURN VALUES</h2>
<p>Upon successful completion, the value 0 is returned; otherwise the value -1 is returned and the global variable <var>errno</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>The <code>expand_number</code>() function will fail if:</p>
<dl> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The given string contains no digits.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>An unrecognized prefix was given.</dd> 
<dt>[<code>ERANGE</code>]</dt> 
<dd>Result doesn't fit into 64 bits.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-humanize_number/">humanize_number</a>(3bsd)</p> <h2>HISTORY</h2>
<p>The <code>expand_number</code>() function first appeared in FreeBSD 6.3.</p>
