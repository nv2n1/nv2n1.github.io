---
title: "stSubstituteString(3)"
name: "stsubstitutestring"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stsubstitutestring/"
description: "stConvertPattern, stSubstituteString, stStrtok, stStrEnter – string handling"
---

<p>stConvertPattern, stSubstituteString, stStrtok, stStrEnter – string handling</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;config.h&gt;
#include &lt;sttk.h&gt;
char* stConvertPattern (char *pattern);
char* stSubstituteString (char *original, char *old, char *new);
char* stStrtok (char *string);
char* stStrEnter (char *string);</code></pre><h2>DESCRIPTION</h2>
<p><i>stConvertPattern</i> converts <a href="/docs/linux/man/1-sh/">sh</a>(1) filename generation patterns to <a href="/docs/linux/man/1-ed/">ed</a>(1) string patterns.</p>
<dl> 
<dt>question (?)</dt> 
<dd>gets converted to period (.)</dd> 
<dt>asterisk (*)</dt> 
<dd>gets converted to a period followed by an asterisk (.*)</dd> 
<dt>period (.)</dt> 
<dd>will be escaped by a backslash character (\.).</dd> 
<dt>exclam (!)</dt> 
<dd>gets converted to circumflex (^) if it follows an left bracket ([). Otherwise it remains unmodified.</dd>
</dl>
<p>The whole pattern will be enclosed in a circumflex (^) as leftmost an a dollar sign ($) as rightmost character.</p>
<p><i>stSubstituteString</i> replaces all occurrences of substring <i>old</i> in <i>original</i> by string <i>new</i>. It returns a pointer to an allocated string that is the result of this operation. Returns NULL if anything goes seriously wrong.</p>
<p><i>stStrtok</i> considers the string <i>string</i> to consist of a sequence of zero or more text tokens separated by whitespace. The first call (with pointer string specified) returns a pointer to the first character of the first token, and will have written a null character into string immediately following the returned token. The function keeps track of its position between separate calls, so that subsequent calls (which must be made with the string argument set to NULL) will work through the string immediately following that token. In this way subsequent calls will work through the string until no tokens remain. When no token remains in string, a NULL pointer is returned.</p>
<p><i>stStrEnter</i> adds the given <i>string</i> to an internal string table and returns a pointer to appropriate string table entry. Equal strings are mapped to equal locations in the table. Equality of two strings in the string table can be checked by simple pointer comparison.</p> <h2>SEE ALSO</h2>
<p>sh (1), ed (1)</p>
