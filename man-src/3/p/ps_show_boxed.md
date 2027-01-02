---
title: "PS_show_boxed(3)"
name: "ps_show_boxed"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ps_show_boxed/"
description: "PS_show_boxed – Output text in a box"
---

<p>PS_show_boxed – Output text in a box</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pslib.h&gt;
int PS_show_boxed(PSDoc *psdoc, char *text, float left, float bottom, float width, float height, const char *hmode, const char *feature)</code></pre><h2>DESCRIPTION</h2>
<p>Outputs a text in a given box. The lower left corner of the box is at (<b>left</b>, <b>bottom</b>). If the <b>height</b> is set to 0.0 the box will become as tall as needed to contain all the text. If <b>feature</b> is set to <b>blind</b> no text will be output but the is set as usual. This can for example be used to calculate the box height needed to comprise all text or in order to determine how much text fits into a box.</p>
<p>Line breaks will be inserted where needed. Multiple spaces are treated as one. Tabulators are treated as spaces. The parameter <b>hmode</b> can be &quot;justify&quot;, &quot;fulljustify&quot;, &quot;right&quot;, &quot;left&quot;, or &quot;center&quot;. The difference of &quot;justify&quot; and &quot;fulljustify&quot; just affects the last line of the box. In fulljustify mode the last line will be left and right justified unless this is also the last line of paragraph. In justify mode it will always be left justified.</p>
<p>The text will be hyphenated if the parameter &quot;hyphenation&quot; is set to &quot;true&quot; and the parameter &quot;hyphendict&quot; contains a valid filename for a hyphenation file. The line spacing is taken from the value &quot;leading&quot;. Paragraphs can be separated by an empty line just like in TeX. If the value &quot;parindent&quot; is set to value &gt; 0.0 then the first n lines will be indented. The number of indented lines is set by the parameter &quot;numindentlines&quot;. In order to prevent indenting of the first m paragraphs set the value &quot;parindentskip&quot; to a positive number.</p> <h2>USED PARAMETERS</h2>
<p>The output of <b>PS_show_boxed</b> can be configured with several parameters and values which must be set with either <b>PS_set_parameter(3)</b> or <b>PS_set_value(3)</b>. Beside the parameters and values which affect text output the following parameters and values are evaluated.</p>
<dl> 
<dt>leading (value)</dt> 
<dd>Distance between baselines of two consecutive lines.  </dd> 
<dt>linebreak (parameter)</dt> 
<dd>Set to &quot;true&quot; if you want a carrige return to start a new line instead of treating it as a space. Defaults to &quot;false&quot;.  </dd> 
<dt>parbreak (parameter)</dt> 
<dd>Set to &quot;true&quot; if you want a carrige return on a single line to start a new paragraph instead of treating it as a space. Defaults to &quot;true&quot;.  </dd> 
<dt>hyphenation (parameter)</dt> 
<dd>Set to &quot;true&quot; in order to turn hyphenation on. This requires a dictionary to be set with the parameter &quot;hyphendict&quot;. Defaults to &quot;false&quot;.  </dd> 
<dt>hyphendict (parameter)</dt> 
<dd>Filename of the dictionary used for hyphenation pattern (see below).  </dd> 
<dt>hyphenminchar (value)</dt> 
<dd>The number of chars which must at least be left over before or after the hyphen. This implies that only words of at least two times this value will be hyphenated. The default value is three. Setting a value of zero will result in the default value.  </dd> 
<dt>parindent (value)</dt> 
<dd>Set the amount of space in pixel for indenting the first m lines of a paragraph. m can be set with the value &quot;numindentlines&quot;.  </dd> 
<dt>parskip (value)</dt> 
<dd>Set the amount of extra space in pixel between paragraphs. Defaults to 0 which will result in a normal line distance.  </dd> 
<dt>numindentlines (value)</dt> 
<dd>Number of lines from the start of the paragraph which will be indented. Defaults to 1.  </dd> 
<dt>parindentskip (value)</dt> 
<dd>Number of paragraphs in the box whose first lines will not be indented. This defaults to 0. This is useful for paragraphs right after a section heading or text being continued in a second box. In both case one would set this to 1.  </dd> 
<dt>linenumbermode (parameter)</dt> 
<dd>Set how lines are to be numbered. Possible values are &quot;box&quot; for numbering lines in the whole box or &quot;paragraph&quot; to number lines within each paragraph.  </dd> 
<dt>linenumberspace (value)</dt> 
<dd>The space for the column left of the numbered line containing the line number. The line number will be right justified into this column. Defaults to 20.  </dd> 
<dt>linenumbersep (value)</dt> 
<dd>The space between the column with line numbers and the line itself. Defaults to 5.  </dd>
</dl> <h2>HYPHENATION</h2>
<p>Text is hyphenated if the parameter &quot;hyphenation&quot; is set to true and a valid hyphenation dictory is set. pslib does not ship its own hyphenation dictionary but uses one from openoffice, scribus or koffice. You can find their dictionaries for different languages in one of the following directories if the software is installed: /usr/share/apps/koffice/hyphdicts/, /usr/lib/scribus/dicts/, or /usr/lib/openoffice/share/dict/ooo/. Currently scribus appears to have the most complete hyphenation dictionaries.</p> <h2>RETURN VALUE</h2>
<p>Number of charactes that could not be written. This function will also set the value &quot;boxheight&quot; to the actual height of the box. This enables you to put several boxed beneath each other and keep the propper line spacing.</p> <h2>SEE ALSO</h2>
<p>PS_continue_text(3)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann &lt;uwe@steinmann.cx&gt;.</p>
