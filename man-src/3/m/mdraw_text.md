---
title: "mdraw_text(3)"
name: "mdraw_text"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mdraw_text/"
description: "mdraw_text –"
---

<p>mdraw_text –</p>

 <h2>SYNOPSIS</h2>
<pre><code>int mdraw_text (MFrame * frame, MDrawWindow win, int x, int y, MText * mt, int from, int to)</code></pre><h2>DESCRIPTION</h2>
<p>Draw an M-text on a window. The <b>mdraw_text()</b> function draws the text between <b>from</b> and <b>to</b> of M-text <b>mt</b> on window <b>win</b> of frame <b>frame</b> at coordinate (<b>x</b>, <b>y</b>).</p>
<p>The appearance of the text (size, style, color, etc) is specified by the value of the text property whose key is Mface<b>. If the M-text or a part of the M-text does not have such a text property, the default face of</b> <b>frame</b> is used.</p>
<p>The font used to draw a character in the M-text is selected from the value of the fontset property of a face by the following algorithm:</p>

<dl> 
<dt>1.</dt> 
<dd>Search the text properties given to the character for the one whose key is Mcharset; its value should be either a symbol specifying a charset or <b>Mnil</b>. If the value is <b>Mnil</b>, proceed to the next step.</dd>
</dl>
<p>Otherwise, search the mapping table of the fontset for the charset. If no entry is found proceed to the next step.</p>

<pre>If an entry is found, use one of the fonts in the entry that
</pre><p><br/>
<br/> has a glyph for the character and that matches best with the face properties. If no such font exists, proceed to the next step.</p><dl> 
<dt>2.</dt> 
<dd>Get the character property 'script' of the character. If it is inherited, get the script property from the previous characters. If there is no previous character, or none of them has the script property other than inherited, proceed to the next step.</dd>
</dl>
<p>Search the text properties given to the character for the one whose key is Mlanguage; its value should be either a symbol specifying a language or Mnil.</p>
<p>Search the mapping table of the fontset for the combination of the script and language. If no entry is found, proceed to the next step.</p>

<pre>If an entry is found, use one of the fonts in the entry that
</pre><p><br/>
<br/> has a glyph for the character and that matches best with the face properties. If no such font exists, proceed to the next step.</p><dl> 
<dt>3.</dt> 
<dd>Search the fall-back table of the fontset for a font that has a glyph of the character. If such a font is found, use that font.</dd>
</dl>
<p>If no font is found by the algorithm above, this function draws an empty box for the character.</p>
<p>This function draws only the glyph foreground. To specify the background color, use <b>mdraw_image_text()</b> or <b>mdraw_text_with_control()</b>.</p>
<p>This function is the counterpart of XDrawString()<b>,</b> XmbDrawString(), and XwcDrawString() functions in the X Window System.</p> <h2>RETURN VALUE</h2>
<p>If the operation was successful, <b>mdraw_text()</b> returns 0. If an error is detected, it returns -1 and assigns an error code to the external variable <b>merror_code</b>.
</p> <h2>ERRORS</h2>
<p>MERROR_RANGE</p> <h2>SEE ALSO</h2>
<p><b>mdraw_image_text()</b></p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
