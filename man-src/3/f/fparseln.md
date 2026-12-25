---

title: "fparseln(3)"
name: "fparseln"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fparseln/"
description: "fparseln – return the next logical line from a stream"
---

<p><code>fparseln</code> – return the next logical line from a stream</p> <h2>LIBRARY</h2>
<p>library “libbsd”</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdio.h&gt;
    (See libbsd(7) for include usage.)
  
  char *
  
  fparseln(FILE *stream,
    size_t *len, size_t *lineno,
    const char delim[3], int
  flags);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>fparseln</code>() function returns a pointer to the next logical line from the stream referenced by <var>stream</var>. This string is <code>NUL</code> terminated and it is dynamically allocated on each invocation. It is the responsibility of the caller to free the pointer.</p>
<p>By default, if a character is escaped, both it and the preceding escape character will be present in the returned string. Various <var>flags</var> alter this behaviour.</p>
<p>The meaning of the arguments is as follows:</p>
<dl> 
<dt><var>stream</var></dt> 
<dd>The stream to read from.</dd> 
<dt><var>len</var></dt> 
<dd>If not <code>NULL</code>, the length of the string is stored in the memory location to which it points.</dd> 
<dt><var>lineno</var></dt> 
<dd>If not <code>NULL</code>, the value of the memory location to which is pointed to, is incremented by the number of lines actually read from the file.</dd> 
<dt><var>delim</var></dt> 
<dd>Contains the escape, continuation, and comment characters. If a character is <code>NUL</code> then processing for that character is disabled. If <code>NULL</code>, all characters default to values specified below. The contents of <var>delim</var> is as follows: <dl> 
<dt><var>delim[0]</var></dt> 
<dd>The escape character, which defaults to <code>\</code>, is used to remove any special meaning from the next character.</dd> 
<dt><var>delim[1]</var></dt> 
<dd>The continuation character, which defaults to <code>\</code>, is used to indicate that the next line should be concatenated with the current one if this character is the last character on the current line and is not escaped.</dd> 
<dt><var>delim[2]</var></dt> 
<dd>The comment character, which defaults to <code>#</code>, if not escaped indicates the beginning of a comment that extends until the end of the current line.</dd> </dl> </dd> 
<dt><var>flags</var></dt> 
<dd>If non-zero, alter the operation of <code>fparseln</code>(). The various flags, which may be <i>or</i>-ed together, are: <dl> 
<dt><code>FPARSELN_UNESCCOMM</code></dt> 
<dd>Remove escape preceding an escaped comment.</dd> 
<dt><code>FPARSELN_UNESCCONT</code></dt> 
<dd>Remove escape preceding an escaped continuation.</dd> 
<dt><code>FPARSELN_UNESCESC</code></dt> 
<dd>Remove escape preceding an escaped escape.</dd> 
<dt><code>FPARSELN_UNESCREST</code></dt> 
<dd>Remove escape preceding any other character.</dd> 
<dt><code>FPARSELN_UNESCALL</code></dt> 
<dd>All of the above.</dd> </dl> </dd>
</dl> <h2>RETURN VALUES</h2>
<p>Upon successful completion a pointer to the parsed line is returned; otherwise, <code>NULL</code> is returned.</p>
<p>The <code>fparseln</code>() function uses internally <a href="/docs/linux/man/3-getline/">getline</a>(3), so all error conditions that apply to <a href="/docs/linux/man/3-getline/">getline</a>(3), apply to <code>fparseln</code>(). In addition <code>fparseln</code>() may set <var>errno</var> to [<code>ENOMEM</code>] and return <code>NULL</code> if it runs out of memory.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-getline/">getline</a>(3)</p> <h2>HISTORY</h2>
<p>The <code>fparseln</code>() function first appeared in NetBSD 1.4 and FreeBSD 4.0.</p>
