---
title: "SbName(3)"
name: "sbname"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sbname/"
description: "SbName – character string stored in a hash table"
---

<p>SbName – character string stored in a hash table</p> <h2>INHERITS FROM</h2>
<p>SbName</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/SbString.h&gt;</code></pre><p>Methods from class SbName:</p><pre><code>SbName()
SbName(const char *s)
SbName(const SbString &amp;s)
SbName(const SbName &amp;n)
~SbName()
const char * getString() const
int getLength() const
static SbBool isIdentStartChar(char c)
static SbBool isIdentChar(char c)
int operator !() const
int operator ==(const char *s, const SbName &amp;n)
int operator ==(const SbName &amp;n1, const SbName &amp;n2)
int operator ==(const SbName &amp;n, const char *s)
int operator !=(const char *s, const SbName &amp;n)
int operator !=(const SbName &amp;n1, const SbName &amp;n2)
int operator !=(const SbName &amp;n, const char *s)</code></pre><h2>DESCRIPTION</h2>
<p>This class of strings stores the string in a hash table. It is used by the Inventor toolkit for keywords and other unique names. It is not recommended for general use (only in the context of Inventor objects). When a string is stored in this table, a pointer to the storage is returned. Two identical strings will return the same pointer. This means that comparison of two <b>SbName</b>s for equality can be accomplished by comparing their identifiers. <b>SbName</b>s are used for strings which are expected to show up frequently, such as node names.</p> <h2>METHODS</h2><p><b>	</b><b></b><b>SbName</b><b>()</b> <br/> <br/> <b>	</b><b></b><b>SbName</b><b>(const char *s)</b> <br/> <br/> <b>	</b><b></b><b>SbName</b><b>(const SbString &amp;s)</b> <br/> <br/> <b>	</b><b></b><b>SbName</b><b>(const SbName &amp;n)</b> <br/> <br/> <b>	</b><b></b><b>~SbName</b><b>()</b> <br/> <br/> Constructors and destructor.</p>
<p> <br/> <br/> <b>const char *	</b><b></b><b>getString</b><b>() const</b> <br/> <br/> Returns pointer to the character string.</p>
<p> <br/> <br/> <b>int	</b><b></b><b>getLength</b><b>() const</b> <br/> <br/> Returns length of string.</p>
<p> <br/> <br/> <b>static SbBool	</b><b></b><b>isIdentStartChar</b><b>(char c)</b> <br/> <br/> Returns TRUE if given character is a legal starting character for an identifier.</p>
<p> <br/> <br/> <b>static SbBool	</b><b></b><b>isIdentChar</b><b>(char c)</b> <br/> <br/> Returns TRUE if given character is a legal nonstarting character for an identifier.</p>
<p> <br/> <br/> <b>int	</b><b></b><b>operator !</b><b>() const</b> <br/> <br/> Unary &quot;not&quot; operator; returns TRUE if string is empty (&quot;&quot;).</p>
<p> <br/> <br/> <b>int	</b><b></b><b>operator ==</b><b>(const char *s, const SbName &amp;n)</b> <br/> <br/> <b>int	</b><b></b><b>operator ==</b><b>(const SbName &amp;n1, const SbName &amp;n2)</b> <br/> <br/> <b>int	</b><b></b><b>operator ==</b><b>(const SbName &amp;n, const char *s)</b> <br/> <br/> Equality operator for SbName/char* and SbName/SbName comparison.</p>
<p> <br/> <br/> <b>int	</b><b></b><b>operator !=</b><b>(const char *s, const SbName &amp;n)</b> <br/> <br/> <b>int	</b><b></b><b>operator !=</b><b>(const SbName &amp;n1, const SbName &amp;n2)</b> <br/> <br/> <b>int	</b><b></b><b>operator !=</b><b>(const SbName &amp;n, const char *s)</b> <br/> <br/> Inequality operator for SbName/char* and SbName/SbName comparison.</p>
 <h2>SEE ALSO</h2>
<p><b>SbString</b></p>
