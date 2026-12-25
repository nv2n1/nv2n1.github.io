---

title: "dehumanize_number(3)"
name: "dehumanize_number"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dehumanize_number/"
description: "dehumanize_number, humanize_number – format a number into a human readable form and viceversa"
---

<p><code>dehumanize_number</code>, <code>humanize_number</code> – format a number into a human readable form and viceversa</p> <h2>LIBRARY</h2>
<p>library “libbsd”</p> <h2>SYNOPSIS</h2>
<pre><code>#include
    &lt;stdlib.h&gt; (See libbsd(7)
    for include usage.)
  
  int
  
  dehumanize_number(const
    char *str, int64_t
    *result);
int
  
  humanize_number(char
    *buf, size_t len,
    int64_t number,
    const char *suffix,
    int scale,
    int flags);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>humanize_number</code>() function formats the signed 64 bit quantity given in <var>number</var> into <var>buffer</var>. A space and then <var>suffix</var> is appended to the end. <var>buffer</var> must be at least <var>len</var> bytes long.</p>
<p>If the formatted number (including <var>suffix</var>) would be too long to fit into <var>buffer</var>, then divide <var>number</var> by 1024 until it will. In this case, prefix <var>suffix</var> with the appropriate SI designator.</p>
<p>The prefixes are:</p>
<table> <tr> <td><b>Prefix</b></td> <td><b>Description</b></td> <td><b>Multiplier</b></td> </tr> <tr> <td>k</td> <td>kilo</td> <td>1024</td> </tr> <tr> <td>M</td> <td>mega</td> <td>1048576</td> </tr> <tr> <td>G</td> <td>giga</td> <td>1073741824</td> </tr> <tr> <td>T</td> <td>tera</td> <td>1099511627776</td> </tr> <tr> <td>P</td> <td>peta</td> <td>1125899906842624</td> </tr> <tr> <td>E</td> <td>exa</td> <td>1152921504606846976</td> </tr>
</table>
<p><var>len</var> must be at least 4 plus the length of <var>suffix</var>, in order to ensure a useful result is generated into <var>buffer</var>. To use a specific prefix, specify this as <var>scale</var> (Multiplier = 1024 ^ scale). This can not be combined with any of the <var>scale</var> flags below.</p>
<p>The following flags may be passed in scale:</p> <dl> 
<dt><code>HN_AUTOSCALE</code></dt> 
<dd>Format the buffer using the lowest multiplier possible.</dd> 
<dt><code>HN_GETSCALE</code></dt> 
<dd>Return the prefix index number (the number of times <var>number</var> must be divided to fit) instead of formatting it to the buffer.</dd>
</dl> <p>The following flags may be passed in flags:</p> <dl> 
<dt><code>HN_DECIMAL</code></dt> 
<dd>If the final result is less than 10, display it using one digit.</dd> 
<dt><code>HN_NOSPACE</code></dt> 
<dd>Do not put a space between <var>number</var> and the prefix.</dd> 
<dt><code>HN_B</code></dt> 
<dd>Use 'B' (bytes) as prefix if the original result does not have a prefix.</dd> 
<dt><code>HN_DIVISOR_1000</code></dt> 
<dd>Divide <var>number</var> with 1000 instead of 1024.</dd>
</dl> <p>The <code>dehumanize_number</code>() function parses the string representing an integral value given in <var>str</var> and stores the numerical value in the integer pointed to by <var>result</var>. The provided string may hold one of the suffixes, which will be interpreted and used to scale up its accompanying numerical value.</p> <h2>RETURN VALUES</h2>
<p><code>humanize_number</code>() returns the number of characters stored in <var>buffer</var> (excluding the terminating NUL) upon success, or -1 upon failure. If <code>HN_GETSCALE</code> is specified, the prefix index number will be returned instead.</p>
<p><code>dehumanize_number</code>() returns 0 if the string was parsed correctly. A -1 is returned to indicate failure and an error code is stored in <var>errno</var>.</p> <h2>ERRORS</h2>
<p><code>dehumanize_number</code>() will fail and no number will be stored in <var>result</var> if:</p>
<dl> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The string in <var>str</var> was empty or carried an unknown suffix.</dd> 
<dt>[<code>ERANGE</code>]</dt> 
<dd>The string in <var>str</var> represented a number that does not fit in <var>result</var>.</dd>
</dl> <h2>SEE ALSO</h2>
<p>humanize_number(9)</p> <h2>HISTORY</h2>
<p><code>humanize_number</code>() first appeared in NetBSD 2.0 and FreeBSD 5.3.</p>
<p><code>dehumanize_number</code>() first appeared in NetBSD 5.0.</p>
