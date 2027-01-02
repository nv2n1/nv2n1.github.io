---
title: "libtty(3)"
name: "libtty"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libtty/"
description: "libtty – a library for handling vt100-like pseudo-terminals"
---

<p>libtty – a library for handling vt100-like pseudo-terminals</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tty.h&gt;</code></pre><p>Link with -ltty.</p><h2>DESCRIPTION</h2> <h3>Functions:</h3>
<dl> 
<dt><b>tty tty_init(int </b><i>sx</i><b>, int </b><i>sy</i><b>, int </b><i>resizable</i><b>);</b></dt> 
<dd>Creates a new vt100 terminal, of size <i>sx</i>×<i>sy</i>. If you want user input to be allowed to change that size, set <i>resizable</i> to non-zero.</dd> 
<dt><b>int tty_resize(tty </b><i>vt</i><b>, int </b><i>nsx</i><b>, int </b><i>nsy</i><b>);</b></dt> 
<dd>Resizes the <i>vt</i> to <i>nsx</i>×<i>nsy</i>. This works even on terminals marked as non-resizable since that prevents only user input from resizing, not you.</dd> 
<dt><b>void tty_reset(tty </b><i>vt</i><b>);</b></dt> 
<dd>Clears the screen and attributes.</dd> 
<dt><b>void tty_free(tty </b><i>vt</i><b>);</b></dt> 
<dd>Deallocates the <i>vt</i> and all its internal structures.</dd> 
<dt><b>void tty_write(tty </b><i>vt</i><b>, const char *</b><i>buf</i><b>, int </b><i>len</i><b>);</b></dt> 
<dd>Writes <i>len</i> bytes into the terminal, parsing them as vt100 codes.</dd> 
<dt><b>void tty_printf(tty </b><i>vt</i><b>, const char *</b><i>fmt</i><b>, </b><i>...</i><b>);</b></dt> 
<dd>Does a <b>printf</b> into the terminal.</dd> 
<dt><b>tty tty_copy(tty </b><i>vt</i><b>);</b></dt> 
<dd>Allocates a new vt100 terminal, making it an exact copy of an existing one, including its internal state. Attached event callbacks are not copied.</dd> 
<dt><b>uint32_t tty_color_convert(uint32_t </b><i>c</i><b>, uint32_t </b><i>to</i><b>);</b></dt> 
<dd>Converts color values between modes: VT100_COLOR_OFF, VT100_COLOR_16, VT100_COLOR_256, VT100_COLOR_RGB.</dd>
</dl> <h3>Inside the terminal</h3>
<p>You'll most likely be interested in the following fields of the structure:</p>
<dl> 
<dt>tty {</dt> 
 
<dt>int <i>sx</i>,<i>sy</i>; // screen size</dt> 
 
<dt>int <i>cx</i>,<i>cy</i>; // cursor position</dt> 
 
<dt>attrchar *<i>scr</i>; // screen buffer</dt> 
 
<dt>int <i>attr</i>; // current attribute</dt> 
 
<dt>char *<i>title</i>; // window title</dt> 

</dl>
<p><i>scr</i> is an array of character/attribute pairs, more exactly, each element is a struct &quot;{ ucs ch; int attr; }&quot;. The array is a flat one of <i>vt</i><b>-&gt;</b><i>sx</i>*<i>vt</i><b>-&gt;</b><i>sy</i> elements, arranged row by row. A screen coordinate <i>x</i>,<i>y</i> is stored at <i>x</i>+<i>y</i>*<i>vt</i><b>-&gt;</b><i>sy</i>.</p>
<p>For other fields, please RTFS the header itself: <b>tty.h</b></p> <h3>TTY event callbacks</h3>
<p>Well, you have written some data to the terminal. Now you probably want to put it somewhere. What now? The tty structure has a number of <i>event hooks</i> that you can attach your functions to.</p>
<p>These hooks are callbacks inside the <b>tty</b> structure that you can set. The callback fields are:</p>
<dl> 
<dt><b>void *l_data;</b></dt> 
<dd>it's a place to put your private data in</dd> 
<dt><b>void (*l_char)(tty </b><i>vt</i><b>, int </b><i>x</i><b>, int </b><i>y</i><b>, ucs </b><i>ch</i><b>, int </b><i>attr</i><b>, int </b><i>width</i><b>);</b></dt> 
<dd>after a character has been written to the screen; the cursor advances by <i>width</i> which might be 1 (regular) or 2 (CJK &quot;fullwidth&quot;)</dd> 
<dt><b>void (*l_cursor)(tty </b><i>vt</i><b>, int </b><i>x</i><b>, int </b><i>y</i><b>);</b></dt> 
<dd>after the cursor has moved</dd> 
<dt><b>void (*l_clear)(tty </b><i>vt</i><b>, int </b><i>x</i><b>, int </b><i>y</i><b>, int </b><i>len</i><b>);</b></dt> 
<dd>after a chunk of screen has been cleared <p>If an endpoint spills outside of the current line, it will go all the way to an end of screen.</p> <p>If the cursor moves, you'll get a separate <i>l_cursor</i>, although it is already in place during the <i>l_clear</i> call.</p> </dd> 
<dt><b>void (*l_scroll)(tty </b><i>vt</i><b>, int </b><i>nl</i><b>);</b></dt> 
<dd>after the region s1&lt;=y&lt;s2 is scrolled nl lines (nl&lt;0 -&gt; backwards, nl&gt;0 -&gt; forward). <p>There's no separare <i>l_cursor</i> event, <i>cx</i> and <i>cy</i> are already updated.</p> </dd> 
<dt><b>void (*l_flag)(tty </b><i>vt</i><b>, int </b><i>f</i><b>, int </b><i>v</i><b>);</b></dt> 
<dd>when a flag changes to <i>v</i>. Flags that are likely to be of interest to you are:</dd>
</dl> <ul> <li><b>VT100_FLAG_CURSOR</b> <p>cursor visibility</p> </li> <li><b>VT100_FLAG_KPAD</b> <p>application keypad mode (more detailed codes for keypad arrow keys)</p> </li>
</ul> 
<dl> 
<dt><b>void (*l_osc)(tty </b><i>vt</i><b>, int </b><i>cmd</i><b>, const char *</b><i>str</i><b>);</b></dt> 
<dd>when a string command has been issued; most commands alter a color palette, but the most interesting one is <b>0</b>: &quot;set window title&quot;</dd> 
<dt><b>void (*l_resize)(tty </b><i>vt</i><b>, int </b><i>sx</i><b>, int </b><i>sy</i><b>);</b></dt> 
<dd>after the terminal has been resized</dd> 
<dt><b>void (*l_flush)(tty </b><i>vt</i><b>);</b></dt> 
<dd>when a write chunk ends</dd> 
<dt><b>void (*l_bell)(tty </b><i>vt</i><b>);</b></dt> 
<dd>upon a beep</dd> 
<dt><b>void (*l_free)(tty </b><i>vt</i><b>);</b></dt> 
<dd>before the terminal is destroyed</dd>
</dl> <h3>Vt-on-vt redirection</h3>
<p>For the case when you want the output go to a real terminal, there are:</p>
<dl> 
<dt><b>void vtvt_attach(tty </b><i>vt</i><b>, FILE *</b><i>f</i><b>, int </b><i>dump</i><b>);</b></dt> 
<dd>Attaches the FILE stream <i>f</i> to terminal <i>vt</i>. Usually, <i>f</i> will be <b>stdout</b>. Whenever the contents of <i>vt</i> changes, appropriate data will be written to the stream as well. If <i>dump</i> is non-zero, the current state will be drawn, otherwise, only subsequent changes will be shown. <p>The redirection will last until the terminal is destroyed by <b>tty_free()</b>.</p> </dd> 
<dt><b>void vtvt_resize(tty </b><i>vt</i><b>, int </b><i>sx</i><b>, int </b><i>sy</i><b>);</b></dt> 
<dd>Tells libtty that the <b>real</b> terminal has been resized (for resizing the virtual one, please use <b>tty_resize()</b>).</dd> 
<dt><b>void vtvt_dump(tty </b><i>vt</i><b>);</b></dt> 
<dd>Forces a full-screen redraw of the current contents of <i>vt</i>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>libttyrec</b>(3)</p>
