---
title: "brlapi__writewtext(3)"
name: "brlapi__writewtext"
section: "3"
letter: "b"
url: "/docs/linux/man/3-brlapi__writewtext/"
description: "brlapi_write – Writing on the braille display"
---

<p>brlapi_write – Writing on the braille display</p>
<p> <br/> - Write text to the braille display.</p>
 <h2>SYNOPSIS</h2>
<h3>Data Structures</h3><p>struct brlapi_writeArguments_t</p><h3>Macros</h3><pre><code>#define BRLAPI_DISPLAY_DEFAULT -1
#define BRLAPI_CURSOR_LEAVE -1
#define BRLAPI_CURSOR_OFF 0
#define BRLAPI_WRITEARGUMENTS_INITIALIZER</code></pre><h3>Functions</h3><pre><code>int BRLAPI_STDCALL brlapi_writeText (int cursor, const char *text)
int BRLAPI_STDCALL brlapi__writeText (brlapi_handle_t *handle, int cursor, const char *text)
int BRLAPI_STDCALL brlapi_writeWText (int cursor, const wchar_t *text)
int BRLAPI_STDCALL brlapi__writeWText (brlapi_handle_t *handle, int cursor, const wchar_t *text)
int BRLAPI_STDCALL brlapi_writeDots (const unsigned char *dots)
int BRLAPI_STDCALL brlapi__writeDots (brlapi_handle_t *handle, const unsigned char *dots)
int BRLAPI_STDCALL brlapi_write (const brlapi_writeArguments_t *arguments)
int BRLAPI_STDCALL brlapi__write (brlapi_handle_t *handle, const brlapi_writeArguments_t *arguments)</code></pre><h2>Detailed Description</h2>
<p>After <b>brlapi_enterTtyMode()</b> has been called, the application can call one of these functions to write things on the braille display.</p>

<p><b>Note</b></p>
<p>Be sure to call <b>brlapi_enterTtyMode()</b> <i>before</i> calling <b>brlapi_write()</b>, or else you'll get an error. This is particularly not always trivial when writing multithreaded applications.</p>
<p>Dots are coded as described in ISO/TR 11548-1: a dot pattern is coded by a byte in which bit 0 is set iff dot 1 is up, bit 1 is set iff dot 2 is up, ... bit 7 is set iff dot 8 is up. This also corresponds to the low-order byte of the coding of unicode's braille row U+2800.</p>

<p>Text is translated by the server one to one, by just using a simple wchar_t to pattern table, i.e. no contraction/expansion is performed, because the client would then have no way to know how wide the output would be and thus the quantity of text to feed. If contraction/expansion is desired, the client should perform it itself (e.g. thanks to liblouis or gnome-braille) and send the resulting dot patterns. This is actually exactly the same problem as font rendering on a graphical display: for better control, nowadays all font rasterization is performed on the client side, and mere pixmaps are sent to the X server.</p>

<p>For braille displays with multiple lines, text will be wrapped over the lines.</p> <h2>Macro Definition Documentation</h2> <h3>#define BRLAPI_CURSOR_LEAVE -1</h3>
<p>Do not change the cursor's state or position.</p>

<p><b>See also</b></p>
<p><b>brlapi_writeText()</b> <b>brlapi_write()</b> <b>brlapi_writeArguments_t</b></p> <h3>#define BRLAPI_CURSOR_OFF 0</h3>
<p>Do not display the cursor.</p>

<p><b>See also</b></p>
<p><b>brlapi_writeText()</b> <b>brlapi_write()</b> <b>brlapi_writeArguments_t</b></p> <h3>#define BRLAPI_DISPLAY_DEFAULT -1</h3>
<p>Write to the default display on the braille device.</p>

<p><b>See also</b></p>
<p><b>brlapi_write()</b> <b>brlapi_writeArguments_t</b></p> <h3>#define BRLAPI_WRITEARGUMENTS_INITIALIZER</h3>
<p><b>Value:</b></p>
<pre>  { \
  .displayNumber = BRLAPI_DISPLAY_DEFAULT, \
  .regionBegin = 0, \
  .regionSize = 0, \
  .text = NULL, \
  .textSize = -1, \
  .andMask = NULL, \
  .orMask = NULL, \
  .cursor = BRLAPI_CURSOR_LEAVE, \
  .charset = NULL \
}</pre>

<p>Allows to initialize a structure of type <i></i><b>brlapi_writeArguments_t</b><i></i><b> * with default values: displayNumber = </b><b>BRLAPI_DISPLAY_DEFAULT</b><b>; (unspecified) regionBegin = regionSize = 0; (update the whole display, DEPRECATED and will be forbidden in next release. You must always express the region you wish to update) text = andMask = orMask = NULL; (no text, no attribute) cursor = </b><b>BRLAPI_CURSOR_LEAVE</b><b>; (don't touch cursor)</b></p> <h2>Function Documentation</h2> <h3>int <b>BRLAPI_STDCALL</b> brlapi__write (<b>brlapi_handle_t</b> * handle, const <b>brlapi_writeArguments_t</b> * arguments)</h3>
<p>References <b>BRLAPI_STDCALL</b>.</p> <h3>int <b>BRLAPI_STDCALL</b> brlapi__writeDots (<b>brlapi_handle_t</b> * handle, const unsigned char * dots)</h3>
<p>References <b>BRLAPI_STDCALL</b>.</p> <h3>int <b>BRLAPI_STDCALL</b> brlapi__writeText (<b>brlapi_handle_t</b> * handle, int cursor, const char * text)</h3>
<p>References <b>BRLAPI_STDCALL</b>.</p> <h3>int <b>BRLAPI_STDCALL</b> brlapi__writeWText (<b>brlapi_handle_t</b> * handle, int cursor, const wchar_t * text)</h3>
<p>References <b>BRLAPI_STDCALL</b>.</p> <h3>int <b>BRLAPI_STDCALL</b> brlapi_write (const <b>brlapi_writeArguments_t</b> * arguments)</h3>
<p>Update a specific region of the braille display and apply and/or masks</p>

<p><b>Parameters</b></p>
<p><i>arguments</i> gives information necessary for the update</p>
<p>regionBegin and regionSize must be filled for specifying which part of the display will be updated, as well as the size (in characters, not bytes) of the text, andMask and orMask members.</p>

<p>If given, the &quot;text&quot; field holds the text that will be displayed in the region. The char string must hold exactly as many characters as the region fields express. For multibyte text, this is the number of <i>multibyte</i> characters. Notably, combining and double-width characters count for 1.</p>

<p>The actual length of the text in <i>bytes</i> may be specified thanks to textSize. If -1 is given, it will be computed thanks to strlen(), so &quot;text&quot; must then be a NUL-terminated string.</p>

<p>The &quot;andMask&quot; and &quot;orMask&quot; masks, if present, are then applied on top of the text, one byte per character. This hence permits the superimposing of attributes over the text. For instance, setting an andMask mask full of <b>BRLAPI_DOTS(1,1,1,1,1,1,0,0)</b> will only keep (logical AND) dots 1-6, hence dropping dots 7 and 8. On the contrary, setting an orMask full of BRLAPI_DOT7|BRLAPI_DOT8 will add (logical OR) dots 7 and 8.</p>

<p>The &quot;charset&quot; field, if present, specifies the charset of the &quot;text&quot; field. If it is &quot;&quot;, the current locale's charset (if any) is assumed. Else, the 8-bit charset of the server is assumed.</p>

<p>A special invocation is with an unmodified initialized structure: this clears the client's whole display, letting the display of other applications on the same tty or of applications &quot;under&quot; the tty appear. See Concurrency management section of the BrlAPI documentation for more details.</p>

<p><b>Returns</b></p>
<p>0 on success, -1 on error.</p>
<p>References <b>BRLAPI_STDCALL</b>.</p> <h3>int <b>BRLAPI_STDCALL</b> brlapi_writeDots (const unsigned char * dots)</h3>
<p>Write the given dots array to the display</p>

<p><b>Parameters</b></p>
<p><i>dots</i> points on an array of dot information, one per character. Its size must hence be the same as what <b>brlapi_getDisplaySize()</b> returns.</p>
<p><b>Returns</b></p>
<p>0 on success, -1 on error.</p>
<p>References <b>BRLAPI_STDCALL</b>.</p> <h3>int <b>BRLAPI_STDCALL</b> brlapi_writeText (int cursor, const char * text)</h3>
<p>Write the given \0-terminated string to the braille display</p>

<p>If the string is too long, it is truncated. If it's too short, it is padded with spaces. The text is assumed to be in the current application locale charset set by <a href="/docs/linux/man/3-setlocale/">setlocale</a>(3) if it was called, or the locale charset from the application locale environment variables if <a href="/docs/linux/man/3-setlocale/">setlocale</a>(3) was not called.</p>

<p><b>Parameters</b></p>
<p><i>cursor</i> gives the cursor position; if equal to <b>BRLAPI_CURSOR_OFF</b>, no cursor is shown at all; if cursor==<b>BRLAPI_CURSOR_LEAVE</b>, the cursor is left where it is
<br/>
<i>text</i> points to the string to be displayed.</p>
<p><b>Returns</b></p>
<p>0 on success, -1 on error.</p>
<p>References <b>BRLAPI_STDCALL</b>.</p> <h3>int <b>BRLAPI_STDCALL</b> brlapi_writeWText (int cursor, const wchar_t * text)</h3>
<p>Write the given \0-terminated unicode string to the braille display</p>

<p>If the string is too long, it is truncated. If it's too short, it is padded with spaces.</p>

<p><b>Parameters</b></p>
<p><i>cursor</i> gives the cursor position; if equal to <b>BRLAPI_CURSOR_OFF</b>, no cursor is shown at all; if cursor==<b>BRLAPI_CURSOR_LEAVE</b>, the cursor is left where it is
<br/>
<i>text</i> points to the string to be displayed.</p>
<p><b>Returns</b></p>
<p>0 on success, -1 on error.</p>
<p>References <b>BRLAPI_STDCALL</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for BrlAPI from the source code.</p>
