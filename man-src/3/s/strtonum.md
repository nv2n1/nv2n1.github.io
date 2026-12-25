---
title: "strtonum(3)"
name: "strtonum"
section: "3"
letter: "s"
url: "/docs/linux/man/3-strtonum/"
description: "strtonum – reliably convert string value to an integer"
---

<p><code>strtonum</code> – reliably convert string value to an integer</p> <h2>LIBRARY</h2>
<p>library “libbsd”</p> <h2>SYNOPSIS</h2>
<pre><code>#include
    &lt;limits.h&gt;
  
  #include &lt;stdlib.h&gt; (See
    libbsd(7) for include usage.)
  
  long long
  
  strtonum(const char *nptr,
    long long minval, long long
    maxval, const char **errstr);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>strtonum</code>() function converts the string in <var>nptr</var> to a <var>long long</var> value.</p>
<p>The string may begin with an arbitrary amount of whitespace (as determined by <a href="/docs/linux/man/3-isspace/">isspace</a>(3)) followed by a single optional ‘<code>+</code>’ or ‘<code>-</code>’ sign.</p>
<p>The remainder of the string is converted to a <var>long long</var> value according to base 10.</p>
<p>The value obtained is then checked against the provided <var>minval</var> and <var>maxval</var> bounds. If <var>errstr</var> is non-null, <code>strtonum</code>() stores an error string in <var>*errstr</var> indicating the failure.</p> <h2>RETURN VALUES</h2>
<p>The <code>strtonum</code>() function returns the result of the conversion, unless the value would exceed the provided bounds or is invalid. On error, 0 is returned, <var>errno</var> is set, and <var>errstr</var> will point to an error message. On success, <var>*errstr</var> will be set to <code>NULL</code>; this fact can be used to differentiate a successful return of 0 from an error.</p> <h2>EXAMPLES</h2>
<p>Using <code>strtonum</code>() correctly is meant to be simpler than the alternative functions.</p> <pre>int iterations;
const char *errstr;

iterations = strtonum(optarg, 1, 64, &amp;errstr);
if (errstr)
	errx(1, &quot;number of iterations is %s: %s&quot;, errstr, optarg);</pre> <p>The above example will guarantee that the value of iterations is between 1 and 64 (inclusive).</p> <h2>ERRORS</h2>
<dl> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The given string did not consist solely of digit characters; or <var>minval</var> was larger than <var>maxval</var>.</dd> 
<dt>[<code>ERANGE</code>]</dt> 
<dd>The given string was out of range.</dd>
</dl>
<p>If an error occurs, <var>errstr</var> will be set to one of the following strings:</p>

<dl> 
<dt><code>too large</code></dt> 
<dd>The result was larger than the provided maximum value.</dd> 
<dt><code>too small</code></dt> 
<dd>The result was smaller than the provided minimum value.</dd> 
<dt><code>invalid</code></dt> 
<dd>The string did not consist solely of digit characters.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-atof/">atof</a>(3), <a href="/docs/linux/man/3-atoi/">atoi</a>(3), <a href="/docs/linux/man/3-atol/">atol</a>(3), <a href="/docs/linux/man/3-atoll/">atoll</a>(3), <a href="/docs/linux/man/3-sscanf/">sscanf</a>(3), <a href="/docs/linux/man/3-strtod/">strtod</a>(3), strtoi(3bsd), <a href="/docs/linux/man/3-strtol/">strtol</a>(3), <a href="/docs/linux/man/3-strtoll/">strtoll</a>(3), strtou(3bsd), <a href="/docs/linux/man/3-strtoul/">strtoul</a>(3), <a href="/docs/linux/man/3-strtoull/">strtoull</a>(3)</p> <h2>STANDARDS</h2>
<p><code>strtonum</code>() is a BSD extension.</p> <h2>HISTORY</h2>
<p>The <code>strtonum</code>() function first appeared in OpenBSD 3.6. <code>strtonum</code>() was redesigned in NetBSD 8.0 as strtoi(3bsd) and strtou(3bsd).</p> <h2>CAVEATS</h2>
<p>The <code>strtonum</code>() function was designed to facilitate safe, robust programming and overcome the shortcomings of the <a href="/docs/linux/man/3-atoi/">atoi</a>(3) and <a href="/docs/linux/man/3-strtol/">strtol</a>(3) family of interfaces, however there are problems with the <code>strtonum</code>() API:</p>
<ul> <li>will return 0 on failure; 0 might not be in range, so that necessitates an error check even if you want to avoid it</li> <li>does not differentiate 'illegal' returns, so we can't tell the difference between partial and no conversions</li> <li>returns english strings</li> <li>can't set the base, or find where the conversion ended</li> <li>hardcodes long long integer type</li>
</ul><p>To overcome the shortcomings of <code>strtonum</code>() NetBSD provides strtou(3bsd) and strtoi(3bsd).</p>
