---
title: "brlapi_writearguments_t(3)"
name: "brlapi_writearguments_t"
section: "3"
letter: "b"
url: "/docs/linux/man/3-brlapi_writearguments_t/"
description: "brlapi_writeArguments_t"
---

<p>brlapi_writeArguments_t</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;brlapi.h&gt;</code></pre><h3>Data Fields</h3><p>int displayNumber unsigned int regionBegin int regionSize const char * text int textSize const unsigned char * andMask const unsigned char * orMask int cursor const char * charset</p><h2>Detailed Description</h2>
<p>Structure containing arguments to be given to <b>brlapi_write()</b></p> <h2>Field Documentation</h2> <h3>const unsigned char* brlapi_writeArguments_t::andMask</h3>
<p>And attributes; applied first</p> <h3>const char* brlapi_writeArguments_t::charset</h3>
<p>Text charset. NULL means it is assumed to be 8bits, and the same as the server's. &quot;&quot; means current locale's charset. If no locale was selected, defaults to NULL's meaning.</p> <h3>int brlapi_writeArguments_t::cursor</h3>
<p><b>BRLAPI_CURSOR_LEAVE</b> == don't touch, <b>BRLAPI_CURSOR_OFF</b> == turn off, 1 = 1st char of display, ...</p> <h3>int brlapi_writeArguments_t::displayNumber</h3>
<p>Display number <b>BRLAPI_DISPLAY_DEFAULT</b> == unspecified</p> <h3>const unsigned char* brlapi_writeArguments_t::orMask</h3>
<p>Or attributes; applied <i>after</i> ANDing</p> <h3>unsigned int brlapi_writeArguments_t::regionBegin</h3>
<p>Region of display to update, 1st character of display is 1, 1st character of the second line of display is the width of a line plus 1, etc. Regions are always a linear wrap over the different lines.</p> <h3>int brlapi_writeArguments_t::regionSize</h3>
<p>Number of characters held in andMask and orMask. If negative, its absolute value is taken into account, and the output is padded or truncated to fill the rest of the display.</p> <h3>const char* brlapi_writeArguments_t::text</h3>
<p>Text to display, must hold as many characters as the region fields expresses.</p> <h3>int brlapi_writeArguments_t::textSize</h3>
<p>Size of text in bytes. If -1, strlen() is used for computing it.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for BrlAPI from the source code.</p>
