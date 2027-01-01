---
title: "SbString(3)"
name: "sbstring"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sbstring/"
description: "SbString – class for smart character strings"
---

<p>SbString – class for smart character strings</p> <h2>INHERITS FROM</h2>
<p>SbString</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/SbString.h&gt;</code></pre><p>Methods from class SbString:</p><pre><code>SbString()
SbString(const char *str)
SbString(const char *str, int start, int end)
SbString(const SbString &amp;str)
SbString(int digitString)
~SbString()
uint32_t hash()
int getLength() const
void makeEmpty(SbBool freeOld = TRUE)
const char * getString() const
SbString getSubString(int startChar, int endChar = -1) const
void deleteSubString(int startChar, int endChar = -1)
SbString &amp; operator =(const char *str)
SbString &amp; operator =(const SbString &amp;str)
SbString &amp; operator +=(const char *str)
SbString &amp; operator +=(const SbString &amp;str)
int operator !() const
int operator ==(const char *s, const SbString &amp;str)
int operator ==(const SbString &amp;str, const char *s)
int operator ==(const SbString &amp;str1, const SbString &amp;str2)
int operator !=(const char *s, const SbString &amp;str)
int operator !=(const SbString &amp;str, const char *s)
int operator !=(const SbString &amp;str1, const SbString &amp;str2)</code></pre><h2>DESCRIPTION</h2>
<p>Strings which have many convenience methods to make string manipulation easier.</p> <h2>METHODS</h2><p><b>	</b><b></b><b>SbString</b><b>()</b> <br/> <br/> <b>	</b><b></b><b>SbString</b><b>(const char *str)</b> <br/> <br/> <b>	</b><b></b><b>SbString</b><b>(const char *str, int start, int end)</b> <br/> <br/> <b>	</b><b></b><b>SbString</b><b>(const SbString &amp;str)</b> <br/> <br/> <b>	</b><b></b><b>SbString</b><b>(int digitString)</b> <br/> <br/> <b>	</b><b></b><b>~SbString</b><b>()</b> <br/> <br/> Constructors and destructor. Constructors take a character string, the subset of a character string from start to end (inclusive), or an integer to be turned into a string. For example, <b>SbString(1234)</b> creates the string &quot;1234&quot;. <b>SbString(&quot;Testing&quot;,1,3)</b> creates the string &quot;est&quot;.</p>
<p> <br/> <br/> <b>uint32_t	</b><b></b><b>hash</b><b>()</b> <br/> <br/> Returns a reasonable hash key for string.</p>
<p> <br/> <br/> <b>int	</b><b></b><b>getLength</b><b>() const</b> <br/> <br/> Returns length of string.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>makeEmpty</b><b>(SbBool freeOld = TRUE)</b> <br/> <br/> Sets string to be the empty string (&quot;&quot;). If freeOld is TRUE (default), any old storage is freed up.</p>
<p> <br/> <br/> <b>const char *	</b><b></b><b>getString</b><b>() const</b> <br/> <br/> Returns pointer to the character string.</p>
<p> <br/> <br/> <b>SbString	</b><b></b><b>getSubString</b><b>(int startChar, int endChar = -1) const</b> <br/> <br/> Returns new string representing sub-string from <b>startChar</b> to <b>endChar</b>, inclusive. If <b>endChar</b> is -1 (the default), the sub-string from <b>startChar</b> until the end is returned.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>deleteSubString</b><b>(int startChar, int endChar = -1)</b> <br/> <br/> Deletes the characters from <b>startChar</b> to <b>endChar</b>, inclusive, from the string. If <b>endChar</b> is -1 (the default), all characters from <b>startChar</b> until the end are deleted.</p>
<p> <br/> <br/> <b>SbString &amp;	</b><b></b><b>operator =</b><b>(const char *str)</b> <br/> <br/> <b>SbString &amp;	</b><b></b><b>operator =</b><b>(const SbString &amp;str)</b> <br/> <br/> Assignment operators for character string, <b>SbString</b>.</p>
<p> <br/> <br/> <b>SbString &amp;	</b><b></b><b>operator +=</b><b>(const char *str)</b> <br/> <br/> <b>SbString &amp;	</b><b></b><b>operator +=</b><b>(const SbString &amp;str)</b> <br/> <br/> Concatenation operators &quot;+=&quot; for string, <b>SbString</b>.</p>
<p> <br/> <br/> <b>int	</b><b></b><b>operator !</b><b>() const</b> <br/> <br/> Unary &quot;not&quot; operator; returns TRUE if string is empty (&quot;&quot;).</p>
<p> <br/> <br/> <b>int	</b><b></b><b>operator ==</b><b>(const char *s, const SbString &amp;str)</b> <br/> <br/> <b>int	</b><b></b><b>operator ==</b><b>(const SbString &amp;str, const char *s)</b> <br/> <br/> <b>int	</b><b></b><b>operator ==</b><b>(const SbString &amp;str1, const SbString &amp;str2)</b> <br/> <br/> Equality operator for <b>SbString</b>/<b>char*</b> and <b>SbString</b>/<b>SbString</b> comparison.</p>
<p> <br/> <br/> <b>int	</b><b></b><b>operator !=</b><b>(const char *s, const SbString &amp;str)</b> <br/> <br/> <b>int	</b><b></b><b>operator !=</b><b>(const SbString &amp;str, const char *s)</b> <br/> <br/> <b>int	</b><b></b><b>operator !=</b><b>(const SbString &amp;str1, const SbString &amp;str2)</b> <br/> <br/> Inequality operator for <b>SbString</b>/<b>char*</b> and <b>SbString</b>/<b>SbString</b> comparison.</p>
 <h2>SEE ALSO</h2>
<p><b>SbName</b></p>
