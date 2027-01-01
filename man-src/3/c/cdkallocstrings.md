---
title: "CDKallocStrings(3)"
name: "cdkallocstrings"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cdkallocstrings/"
description: "cdk_misc – Cdk miscellaneous routines"
---

<p>cdk_misc – <i>Cdk</i> miscellaneous routines</p> <h2>SYNOPSIS</h2>
<p>cc [ flag ... ] file ... -lcdk [ library ... ]</p><pre><code>#include &lt;cdk.h&gt;</code></pre><dl> 
<dt><b>void Beep(void);</b></dt> 
 
<dt><b>unsigned CDKallocStrings(</b></dt> 
<dd> <pre><b>char ***</b><i>list</i><b>/,</b>
<b>char *</b><i>item</i><b>/,</b>
<b>unsigned </b><i>length</i><b>/,</b>
<b>unsigned </b><i>used</i><b>/);</b></pre> </dd> 
<dt><b>unsigned CDKcountStrings (</b></dt> 
<dd> <pre><b>CDK_CONST char **<i>list</i></b><i><i>);</i></i></pre> </dd> 
<dt><b>void CDKfreeChtypes(</b></dt> 
<dd> <pre><b>chtype **</b><i>list</i><b>);</b></pre> </dd> 
<dt><b>void CDKfreeStrings (</b></dt> 
<dd> <pre><b>char **</b><i>list</i><b>);</b></pre> </dd> 
<dt><b>char ** CDKsplitString (</b></dt> 
<dd> <pre><b>const char *</b><i>string</i><b>,</b>
<b>int </b><i>splitChar);</i></pre> </dd> 
<dt><b>char * baseName (</b></dt> 
<dd> <pre><b>char *</b><i>string</i><b>);</b></pre> </dd> 
<dt><b>int ceilCDK(</b></dt> 
<dd> <pre><b>double</b><i>value</i><b>);</b></pre> </dd> 
<dt><b>int chlen (</b></dt> 
<dd> <pre><b>const chtype *</b><i>string</i><b>);</b></pre> </dd> 
<dt><b>void chstrncpy(</b></dt> 
<dd> <pre><b>char *</b><i>dest</i><b>,</b>
<b>const chtype *</b><i>src</i><b>,</b>
<b>int </b><i>maxcount</i><b>);</b></pre> </dd> 
<dt><b>char *chtype2Char (</b></dt> 
<dd> <pre><b>const chtype *</b><i>string</i><b>);</b></pre> </dd> 
<dt><b>void cleanChar (</b></dt> 
<dd> <pre><b>char *</b><i>string</i><b>,</b>
<b>int </b><i>length</i><b>,</b>
<b>char </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>void cleanChtype (</b></dt> 
<dd> <pre><b>chtype *</b><i>string</i><b>,</b>
<b>int </b><i>length</i><b>,</b>
<b>chtype </b><i>character</i><b>);</b></pre> </dd> 
<dt><b>int cmpStrChstr(</b></dt> 
<dd> <pre><b>const char *</b><i>str</i><b>,</b>
<b>const chtype *</b><i>chstr</i><b>);</b></pre> </dd> 
<dt><b>char *copyChar (</b></dt> 
<dd> <pre><b>const char *</b><i>string</i><b>);</b></pre> </dd> 
<dt><b>char **copyCharList (</b></dt> 
<dd> <pre><b>const char **</b><i>list</i><b>);</b></pre> </dd> 
<dt><b>chtype *copyChtype (</b></dt> 
<dd> <pre><b>const chtype *</b><i>string</i><b>);</b></pre> </dd> 
<dt><b>chtype **copyChtypeList (</b></dt> 
<dd> <pre><b>const chtype **</b><i>list</i><b>);</b></pre> </dd> 
<dt><b>char *dirName (</b></dt> 
<dd> <pre><b>char *</b><i>filename</i><b>);</b></pre> </dd> 
<dt><b>int floorCDK(</b></dt> 
<dd> <pre><b>double </b><i>value</i><b>);</b></pre> </dd> 
<dt><b>void freeChar (</b></dt> 
<dd> <pre><b>char *</b><i>string</i><b>);</b></pre> </dd> 
<dt><b>void freeCharList (</b></dt> 
<dd> <pre><b>char **</b><i>list</i><b>,</b>
<b>unsigned </b><i>size</i><b>);</b></pre> </dd> 
<dt><b>void freeChtype (</b></dt> 
<dd> <pre><b>chtype *</b><i>string</i><b>);</b></pre> </dd> 
<dt><b>void freeChtypeList (&quot;</b></dt> 
<dd> <pre><b>chtype **</b><i>list</i><b>,</b>
<b>unsigned </b><i>size</i><b>);</b></pre> </dd> 
<dt><b>int intlen (</b></dt> 
<dd> <pre><b>int </b><i>value</i><b>);</b></pre> </dd> 
<dt><b>int lenCharList (</b></dt> 
<dd> <pre><b>const char **</b><i>list</i><b>);</b></pre> </dd> 
<dt><b>int lenChtypeList (</b></dt> 
<dd> <pre><b>const chtype **</b><i>list</i><b>);</b></pre> </dd> 
<dt><b>int mode2Char (</b></dt> 
<dd> <pre><b>char *</b><i>string</i><b>,</b>
<b>mode_t </b><i>fileMode</i><b>);</b></pre> </dd> 
<dt><b>int searchList (</b></dt> 
<dd> <pre><b>CDK_CONST char * CDK_CONST *</b><i>list</i><b>,</b>
<b>int </b><i>listSize</i><b>,</b>
<b>const char *</b><i>pattern</i><b>);</b></pre> </dd> 
<dt><b>void sortList (</b></dt> 
<dd> <pre><b>CDK_CONST char **</b><i>list</i><b>,</b>
<b>int </b><i>length</i><b>);</b></pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>These are miscellaneous functions which may be useful with the Cdk widget set.</p> <h2>AVAILABLE FUNCTIONS</h2>
<dl> 
<dt><b>Beep</b></dt> 
<dd>makes an audible beep. The standard curses beep() does not flush the stream, so it will only beep until a force is made. This forces a flush after issuing the beep command.</dd> 
<dt><b>CDKallocStrings</b></dt> 
<dd>Add a new string <i>item</i> to a <i>list</i>. Keep a null pointer on the end so one may use <b>CDKfreeStrings()</b> to deallocate the whole list. The caller is responsible for updating the <i>length</i> of the list. The return value is the updated number of chars <i>used</i>.</dd> 
<dt><b>CDKcountStrings</b></dt> 
<dd>Count the number of items in a null-terminated <i>list</i> of character strings. Return the count.</dd> 
<dt><b>CDKfreeChtypes</b></dt> 
<dd>Free a <i>list</i> of chtype-strings which is terminated by a null pointer.</dd> 
<dt><b>CDKfreeStrings</b></dt> 
<dd>Free a <i>list</i> of character strings which is terminated by a null pointer. Also free <i>list</i> itself.</dd> 
<dt><b>CDKsplitString</b></dt> 
<dd>split the <i>string</i> at each occurrence of <i>separator</i>, returning a pointer to a dynamically allocated array of the pieces. The original <i>string</i> is unmodified. The caller is responsible for freeing the result.</dd> 
<dt><b>baseName</b></dt> 
<dd>returns a pointer to the first character of the filename in the given pathname. The result should be freed by the caller.</dd> 
<dt><b>ceilCDK</b></dt> 
<dd>Return an integer like the math library <b>ceil()</b>, which returns a double.</dd> 
<dt><b>chlen</b></dt> 
<dd>returns the length of the (null-terminated) <i>string</i> of chtype's.</dd> 
<dt><b>chstrncpy</b></dt> 
<dd>Extract the characters from a null-terminated array of chtype's <i>src</i>. The size of the destination <i>dest</i> is given in <i>maxcount</i>.</dd> 
<dt><b>chtype2Char</b></dt> 
<dd>Extract the characters from a null-terminated array of chtype's <i>string</i>. A dynamically allocated string is returned. The caller is responsible for freeing the result.</dd> 
<dt><b>cleanChar</b></dt> 
<dd>is analogous to <i>memset</i>. Set the characters in <i>string</i> to the given <i>character</i>. The length of <i>string</i> is given by <i>length</i>. character which will be written.</dd> 
<dt><b>cleanChtype</b></dt> 
<dd>is analogous to <i>memset</i>. Set the chtype's in <i>string</i> to the given <i>character</i>. The length of <i>string</i> is given by <i>length</i>.</dd> 
<dt><b>cmpStrChstr</b></dt> 
<dd>Compare a char string <i>str</i> to a chtype string <i>chstr</i>. Return -1, 0 or 1 according to whether <i>str</i> is less than, equal to or greater than <i>chstr</i>.</dd> 
<dt><b>copyChar</b></dt> 
<dd>copies the string passed in. Unlike <i>strdup</i> this checks to see if the string is NULL before copying.</dd> 
<dt><b>copyCharList</b></dt> 
<dd>copies the given list.</dd> 
<dt><b>copyChtype</b></dt> 
<dd>function copies the string passed in, analogous to <b>copyChar</b>, but for chtype strings.</dd> 
<dt><b>copyChtypeList</b></dt> 
<dd>copies the given list.</dd> 
<dt><b>dirName</b></dt> 
<dd>Returns the directory for the given <i>filename</i>, i.e., the part before the * last slash. The return value should be freed by the caller.</dd> 
<dt><b>floorCDK</b></dt> 
<dd>Return an integer like the math function floor(), which returns a double.</dd> 
<dt><b>freeChar</b></dt> 
<dd>is a wrapper for <i>free</i>. It checks to see if the string is NULL before trying to free the string.</dd> 
<dt><b>freeCharList</b></dt> 
<dd>Free the memory used by the given <i>list</i> of strings. The number of strings to free is given by <i>size</i>.</dd> 
<dt><b>freeChtype</b></dt> 
<dd>is a wrapper for <i>free</i>, like <i>freeChar</i>.</dd> 
<dt><b>freeChtypeList</b></dt> 
<dd>Free the memory used by the given <i>list</i> of chtype strings. The number of strings to free is given by <i>size</i>.</dd> 
<dt><b>intlen</b></dt> 
<dd>returns the length of an integer, i.e., the number of characters needed to represent it.</dd> 
<dt><b>lenCharList</b></dt> 
<dd>returns the length of the given list.</dd> 
<dt><b>lenChtypeList</b></dt> 
<dd>returns the length of the given list.</dd> 
<dt><b>mode2Char</b></dt> 
<dd>Given a file protection mode <i>fileMode</i>, store a printable version of the permissions in <i>string</i>, formatted as if by &quot;ls -l&quot;). Return the corresponding permissions data, i.e., ignoring the file-type bits.</dd> 
<dt><b>searchList</b></dt> 
<dd>Search the given <i>list</i> of <i>listSize</i> strings for a subset of a word <i>pattern</i> in the given list. Return the index in the list if it is found, or -1 if not found.</dd> 
<dt><b>sortList</b></dt> 
<dd>performs a quick sort of the given list. This is a wrapper for qsort, used to sort the <i>list</i> of strings. The number of strings in <i>list</i> is given by <i>length</i>. The list is sorted alphabetically in increasing order.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-cdk/">cdk</a></b>(3), <b><a href="/docs/linux/man/3-cdk_screen/">cdk_screen</a></b>(3), <b><a href="/docs/linux/man/3-cdk_display/">cdk_display</a></b>(3), <b><a href="/docs/linux/man/3-cdk_binding/">cdk_binding</a></b>(3), <b><a href="/docs/linux/man/3-cdk_util/">cdk_util</a></b>(3)</p>
