---
title: "xlistfontswithinfo(3)"
name: "xlistfontswithinfo"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xlistfontswithinfo/"
description: "XListFonts, XFreeFontNames, XListFontsWithInfo, XFreeFontInfo – obtain or free font names and information"
---

<p>XListFonts, XFreeFontNames, XListFontsWithInfo, XFreeFontInfo – obtain or free font names and information</p> <h2>SYNTAX</h2>
<p>char **XListFonts(Display *<i>display</i>, _Xconst char *<i>pattern</i>, int <i>maxnames</i>, int *<i>actual_count_return</i>);</p>
<p>int XFreeFontNames(char *<i>list</i>[]);</p>
<p>char **XListFontsWithInfo(Display *<i>display</i>, _Xconst char *<i>pattern</i>, int <i>maxnames</i>, int *<i>count_return</i>, XFontStruct **<i>info_return</i>);</p>
<p>int XFreeFontInfo(char **<i>names</i>, XFontStruct *<i>free_info</i>, int <i>actual_count</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>actual_count</i></dt> 
<dd>Specifies the actual number of font names.  </dd> 
<dt><i>actual_count_return</i></dt> 
<dd>Returns the actual number of font names.</dd> 
<dt><i>count_return</i></dt> 
<dd>Returns the actual number of matched font names.</dd> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>info_return</i></dt> 
<dd>Returns the font information.</dd> 
<dt><i>free_info</i></dt> 
<dd>Specifies the font information.  </dd> 
<dt><i>list</i></dt> 
<dd>Specifies the array of strings you want to free.</dd> 
<dt><i>maxnames</i></dt> 
<dd>Specifies the maximum number of names to be returned.</dd> 
<dt><i>names</i></dt> 
<dd>Specifies the list of font names.  </dd> 
<dt><i>pattern</i></dt> 
<dd>Specifies the null-terminated pattern string that can contain wildcard characters.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XListFonts</b> function returns an array of available font names (as controlled by the font search path; see <b>XSetFontPath</b>) that match the string you passed to the pattern argument. The pattern string can contain any characters, but each asterisk (*) is a wildcard for any number of characters, and each question mark (?) is a wildcard for a single character. If the pattern string is not in the Host Portable Character Encoding, the result is implementation-dependent. Use of uppercase or lowercase does not matter. Each returned string is null-terminated. If the data returned by the server is in the Latin Portable Character Encoding, then the returned strings are in the Host Portable Character Encoding. Otherwise, the result is implementation-dependent. If there are no matching font names, <b>XListFonts</b> returns NULL. The client should call <b>XFreeFontNames</b> when finished with the result to free the memory.</p>
<p>The <b>XFreeFontNames</b> function frees the array and strings returned by <b>XListFonts</b> or <b>XListFontsWithInfo</b>.</p>
<p>The <b>XListFontsWithInfo</b> function returns a list of font names that match the specified pattern and their associated font information. The list of names is limited to size specified by maxnames. The information returned for each font is identical to what <b>XLoadQueryFont</b> would return except that the per-character metrics are not returned. The pattern string can contain any characters, but each asterisk (*) is a wildcard for any number of characters, and each question mark (?) is a wildcard for a single character. If the pattern string is not in the Host Portable Character Encoding, the result is implementation-dependent. Use of uppercase or lowercase does not matter. Each returned string is null-terminated. If the data returned by the server is in the Latin Portable Character Encoding, then the returned strings are in the Host Portable Character Encoding. Otherwise, the result is implementation-dependent. If there are no matching font names, <b>XListFontsWithInfo</b> returns NULL.</p>
<p>To free only the allocated name array, the client should call <b>XFreeFontNames</b>. To free both the name array and the font information array or to free just the font information array, the client should call <b>XFreeFontInfo</b>.</p>
<p>The <b>XFreeFontInfo</b> function frees a font structure or an array of font structures and optionally an array of font names. If NULL is passed for names, no font names are freed. If a font structure for an open font (returned by <b>XLoadQueryFont</b>) is passed, the structure is freed, but the font is not closed; use <b>XUnloadFont</b> to close the font.</p>
<p>Note that <b>XListFontsWithInfo</b> is not thread-safe. If other threads make X requests on the same <b>Display</b>, then this function's behavior is undefined.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xloadfont/">XLoadFont</a></b>(3), <b><a href="/docs/linux/man/3-xsetfontpath/">XSetFontPath</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>
