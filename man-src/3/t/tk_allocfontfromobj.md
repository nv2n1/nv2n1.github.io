---
title: "tk_allocfontfromobj(3)"
name: "tk_allocfontfromobj"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk_allocfontfromobj/"
description: "Tk_AllocFontFromObj, Tk_GetFont, Tk_GetFontFromObj, Tk_NameOfFont, Tk_FreeFontFromObj, Tk_FreeFont – maintain database of fonts"
---

<p>Tk_AllocFontFromObj, Tk_GetFont, Tk_GetFontFromObj, Tk_NameOfFont, Tk_FreeFontFromObj, Tk_FreeFont – maintain database of fonts</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tk.h&gt;
Tk_Font
Tk_AllocFontFromObj(interp, tkwin, objPtr)
Tk_Font
Tk_GetFont(interp, tkwin, string)
Tk_Font
Tk_GetFontFromObj(tkwin, objPtr)
const char *
Tk_NameOfFont(tkfont)
Tk_Font
Tk_FreeFontFromObj(tkwin, objPtr)
void
Tk_FreeFont(tkfont)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Tcl_Interp <i>*interp</i> (in)</dt> 
<dd>Interpreter to use for error reporting. If <b>NULL</b>, then no error messages are left after errors.</dd> 
<dt>Tk_Window <i>tkwin</i> (in)</dt> 
<dd>Token for window in which font will be used.</dd> 
<dt>Tcl_Obj <i>*objPtr</i> (in/out)</dt> 
<dd>Gives name or description of font. See documentation for the <b>font</b> command for details on acceptable formats. Internal rep will be modified to cache corresponding Tk_Font.</dd> 
<dt>const char <i>*string</i> (in)</dt> 
<dd>Same as <i>objPtr</i> except description of font is passed as a string and resulting Tk_Font is not cached.</dd> 
<dt>Tk_Font <i>tkfont</i> (in)</dt> 
<dd>Opaque font token.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>Tk_AllocFontFromObj</b> finds the font indicated by <i>objPtr</i> and returns a token that represents the font. The return value can be used in subsequent calls to procedures such as <b>Tk_GetFontMetrics</b>, <b>Tk_MeasureChars</b>, and <b>Tk_FreeFont</b>. The Tk_Font token will remain valid until <b>Tk_FreeFontFromObj</b> or <b>Tk_FreeFont</b> is called to release it. <i>ObjPtr</i> can contain either a symbolic name or a font description; see the documentation for the <b>font</b> command for a description of the valid formats. If <b>Tk_AllocFontFromObj</b> is unsuccessful (because, for example, <i>objPtr</i> did not contain a valid font specification) then it returns <b>NULL</b> and leaves an error message in <i>interp</i>'s result if <i>interp</i> is not <b>NULL</b>. <b>Tk_AllocFontFromObj</b> caches information about the return value in <i>objPtr</i>, which speeds up future calls to procedures such as <b>Tk_AllocFontFromObj</b> and <b>Tk_GetFontFromObj</b>.</p>
<p><b>Tk_GetFont</b> is identical to <b>Tk_AllocFontFromObj</b> except that the description of the font is specified with a string instead of an object. This prevents <b>Tk_GetFont</b> from caching the matching Tk_Font, so <b>Tk_GetFont</b> is less efficient than <b>Tk_AllocFontFromObj</b>.</p>
<p><b>Tk_GetFontFromObj</b> returns the token for an existing font, given the window and description used to create the font. <b>Tk_GetFontFromObj</b> does not actually create the font; the font must already have been created with a previous call to <b>Tk_AllocFontFromObj</b> or <b>Tk_GetFont</b>. The return value is cached in <i>objPtr</i>, which speeds up future calls to <b>Tk_GetFontFromObj</b> with the same <i>objPtr</i> and <i>tkwin</i>.</p>
<p><b>Tk_AllocFontFromObj</b> and <b>Tk_GetFont</b> maintain a database of all fonts they have allocated. If the same font is requested multiple times (e.g. by different windows or for different purposes), then a single Tk_Font will be shared for all uses. The underlying resources will be freed automatically when no-one is using the font anymore.</p>
<p>The procedure <b>Tk_NameOfFont</b> is roughly the inverse of <b>Tk_GetFont</b>. Given a <i>tkfont</i> that was created by <b>Tk_GetFont</b> (or <b>Tk_AllocFontFromObj</b>), the return value is the <i>string</i> argument that was passed to <b>Tk_GetFont</b> to create the font. The string returned by <b>Tk_NameOfFont</b> is only guaranteed to persist until the <i>tkfont</i> is deleted. The caller must not modify this string.</p>
<p>When a font is no longer needed, <b>Tk_FreeFontFromObj</b> or <b>Tk_FreeFont</b> should be called to release it. For <b>Tk_FreeFontFromObj</b> the font to release is specified with the same information used to create it; for <b>Tk_FreeFont</b> the font to release is specified with its Tk_Font token. There should be exactly one call to <b>Tk_FreeFontFromObj</b> or <b>Tk_FreeFont</b> for each call to <b>Tk_AllocFontFromObj</b> or <b>Tk_GetFont</b>.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-tk_fontid/">Tk_FontId</a>(3tk)</p> <h2>KEYWORDS</h2>
<p>font</p>
