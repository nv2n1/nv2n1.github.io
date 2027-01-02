---
title: "PDF::Builder::Content::Text(3)"
name: "pdf-builder-content-text"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdf-builder-content-text/"
description: "PDF::Builder::Content::Text – Additional specialized text-related formatting methods"
---

<p>PDF::Builder::Content::Text – Additional specialized text-related formatting methods</p>
<p>Inherits from PDF::Builder::Content</p>
<p>Note: If you have used some of these methods in PDF::Builder with a graphics type object (e.g., $page-&gt;gfx()-&gt;method()), you may have to change to a text type object (e.g., $page-&gt;text()-&gt;method()).</p> <h2>METHODS</h2> <h3>Single Lines from a String</h3>
<p><i>text_left</i></p>

<pre>    $width = $content-&gt;text_left($text, %opts)
</pre>

<p>Alias for &quot;text&quot;. Implemented for symmetry, for those who use a lot of &quot;text_center&quot; and &quot;text_right&quot;, and desire a matching &quot;text_left&quot;.</p><p>Adds text to the page (left justified), at the current position. Note that there is no maximum width, and nothing to keep you from overflowing the physical page on the right! The width used (in points) is <b>returned</b>.</p> <p><i>text_center</i></p>

<pre>    $width = $content-&gt;text_center($text, %opts)
</pre>

<p>As &quot;text&quot;, but <i>centered</i> on the current point.</p><p>Adds text to the page (centered). The width used (in points) is <b>returned</b>.</p> <p><i>text_right</i></p>

<pre>    $width = $content-&gt;text_right($text, %opts)
</pre>

<p>As &quot;text&quot;, but right-aligned to the current point.</p><p>Adds text to the page (right justified). Note that there is no maximum width, and nothing to keep you from overflowing the physical page on the left! The width used (in points) is <b>returned</b>.</p> <p><i>text_justified</i></p>

<pre>    $width = $content-&gt;text_justified($text, $width, %opts)
</pre>

<p>As &quot;text&quot;, but stretches text using &quot;wordspace&quot;, &quot;charspace&quot;, and (as a last resort) &quot;hscale&quot;, to fill the desired (available) $width. Note that if the desired width is <i>less</i> than the natural width taken by the text, it will be <i>condensed</i> to fit, using the same three routines.</p><p>The unchanged $width is <b>returned</b>, unless there was some reason to change it (e.g., overflow).</p>
<p><b>Options:</b></p>
<dl> 
<dt>'nocs' =&gt; value</dt> 
<dd>If this option value is 1 (default 0), do <b>not</b> use any intercharacter spacing. This is useful for connected characters, such as fonts for Arabic, Devanagari, Latin cursive handwriting, etc. You don't want to add additional space between characters during justification, which would disconnect them. <p><i>Word</i> (interword) spacing values (explicit or default) are doubled if nocs is 1. This is to make up for the lack of added/subtracted intercharacter spacing.</p> </dd> 
<dt>'wordsp' =&gt; value</dt> 
<dd>The percentage of one space character (default 100) that is the maximum amount to add to (each) interword spacing to expand the line. If &quot;nocs&quot; is 1, double &quot;value&quot;.</dd> 
<dt>'charsp' =&gt; value</dt> 
<dd>If adding interword space didn't do enough, the percentage of one em (default 100) that is the maximum amount to add to (each) intercharacter spacing to further expand the line. If &quot;nocs&quot; is 1, force &quot;value&quot; to 0.</dd> 
<dt>'wordspa' =&gt; value</dt> 
<dd>If adding intercharacter space didn't do enough, the percentage of one space character (default 100) that is the maximum <i>additional</i> amount to add to (each) interword spacing to further expand the line. If &quot;nocs&quot; is 1, double &quot;value&quot;.</dd> 
<dt>'charspa' =&gt; value</dt> 
<dd>If adding more interword space didn't do enough, the percentage of one em (default 100) that is the maximum <i>additional</i> amount to add to (each) intercharacter spacing to further expand the line. If &quot;nocs&quot; is 1, force &quot;value&quot; to 0.</dd> 
<dt>'condw' =&gt; value</dt> 
<dd>The percentage of one space character (default 25) that is the maximum amount to subtract from (each) interword spacing to condense the line. If &quot;nocs&quot; is 1, double &quot;value&quot;.</dd> 
<dt>'condc' =&gt; value</dt> 
<dd>If removing interword space didn't do enough, the percentage of one em (default 10) that is the maximum amount to subtract from (each) intercharacter spacing to further condense the line. If &quot;nocs&quot; is 1, force &quot;value&quot; to 0.</dd>
</dl> <p>If expansion (or reduction) wordspace and charspace changes didn't do enough to make the line fit the desired width, use hscale() to finish expanding or condensing the line to fit.</p> <h3>Multiple Lines from a String</h3>
<p>The string is split at regular blanks (spaces), x20, to find the longest substring that will fit the $width. If a single word is longer than $width, it will overflow. To stay strictly within the desired bounds, set the option &quot;spillover&quot;=&gt;0 to disallow spillover.</p>
<p><i>Hyphenation</i></p>
<p>If hyphenation is enabled, those methods which split up a string into multiple lines (the &quot;text fill&quot;, paragraph, and section methods) will attempt to split up the word that overflows the line, in order to pack the text even more tightly (&quot;greedy&quot; line splitting). There are a number of controls over where a word may be split, but note that there is nothing language-specific (i.e., following a given language's rules for where a word may be split). This is left to other packages.</p>
<p>There are hard coded minimums of 2 letters before the split, and 2 letters after the split. See &quot;Hyphenate_basic.pm&quot;. Note that neither hyphenation nor simple line splitting makes any attempt to prevent widows and orphans, prevent splitting of the last word in a column or page, or otherwise engage in more desirable <i>paragraph shaping</i>.</p>
<dl> 
<dt>'hyphenate' =&gt; value</dt> 
<dd>0: no hyphenation (<b>default</b>), 1: do basic hyphenation. Always allows splitting at a soft hyphen (\xAD). Unicode hyphen (U+2010) and non-splitting hyphen (U+2011) are ignored as split points.</dd> 
<dt>'spHH' =&gt; value</dt> 
<dd>0: do <i>not</i> split at a hard hyphen (x\2D), 1: <i>OK to split</i> (<b>default</b>)</dd> 
<dt>'spOP' =&gt; value</dt> 
<dd>0: do <i>not</i> split after most punctuation, 1: <i>OK to split</i> (<b>default</b>)</dd> 
<dt>'spDR' =&gt; value</dt> 
<dd>0: do <i>not</i> split after a run of one or more digits, 1: <i>OK to split</i> (<b>default</b>)</dd> 
<dt>'spLR' =&gt; value</dt> 
<dd>0: do <i>not</i> split after a run of one or more ASCII letters, 1: <i>OK to split</i> (<b>default</b>)</dd> 
<dt>'spCC' =&gt; value</dt> 
<dd>0: do <i>not</i> split in camelCase between a lowercase letter and an uppercase letter, 1: <i>OK to split</i> (<b>default</b>)</dd> 
<dt>'spRB' =&gt; value</dt> 
<dd>0: do <i>not</i> split on a Required Blank (&amp;nbsp;), is <b>default</b>. 1: <i>OK to split on Required Blank.</i> Try to avoid this; it is a desperation move!</dd> 
<dt>'spFS' =&gt; value</dt> 
<dd>0: do <i>not</i> split where it will <i>just</i> fit (middle of word!), is <b>default</b>. 1: <i>OK to split to just fit the available space.</i> Try to avoid this; it is a super desperation move, and the split will probably make no linguistic sense!</dd> 
<dt>'min_prefix' =&gt; value</dt> 
<dd>Minimum number of letters <i>before</i> word split point (hyphenation point). The <b>default</b> is 2.</dd> 
<dt>'min_suffix' =&gt; value</dt> 
<dd>Minimum number of letters <i>after</i> word split point (hyphenation point). The <b>default</b> is 3.</dd>
</dl>
<p><i>Methods</i></p>
<p>text_fill_left, text_fill</p>

<pre>    ($width, $leftover) = $content-&gt;text_fill_left($string, $width, %opts)
</pre>

<p>Fill a line of 'width' with as much text as will fit, and outputs it left justified. The width actually used, and the leftover text (that didn't fit), are <b>returned</b>.</p>

<pre>    ($width, $leftover) = $content-&gt;text_fill($string, $width, %opts)
</pre>

<p>Alias for <b>text_fill_left()</b>.</p>
<p>text_fill_center</p>

<pre>    ($width, $leftover) = $content-&gt;text_fill_center($string, $width, %opts)
</pre>

<p>Fill a line of 'width' with as much text as will fit, and outputs it centered. The width actually used, and the leftover text (that didn't fit), are <b>returned</b>.</p>
<p>text_fill_right</p>

<pre>    ($width, $leftover) = $content-&gt;text_fill_right($string, $width, %opts)
</pre>

<p>Fill a line of 'width' with as much text as will fit, and outputs it right justified. The width actually used, and the leftover text (that didn't fit), are <b>returned</b>.</p>
<p>text_fill_justified</p>

<pre>    ($width, $leftover) = $content-&gt;text_fill_justified($string, $width, %opts)
</pre>

<p>Fill a line of 'width' with as much text as will fit, and outputs it fully justified (stretched or condensed). The width actually used, and the leftover text (that didn't fit), are <b>returned</b>.</p><p>Note that the entire line is fit to the available width via a call to &quot;text_justified&quot;. See &quot;text_justified&quot; for options to control stretch and condense. The last line is unjustified (normal size) and left aligned by default, although the option</p>
<p><b>Options:</b></p>
<dl> 
<dt>'last_align' =&gt; place</dt> 
<dd>where place is 'left' (default), 'center', or 'right' (may be shortened to first letter) allows you to specify the alignment of the last line output.</dd>
</dl>  <h3>Larger Text Segments</h3>
<p><i>paragraph</i></p>

<pre>    ($overflow_text, $unused_height) = $txt-&gt;paragraph($text, $width,$height, $continue, %opts)
    ($overflow_text, $unused_height) = $txt-&gt;paragraph($text, $width,$height, %opts)
    $overflow_text = $txt-&gt;paragraph($text, $width,$height, $continue, %opts)
    $overflow_text = $txt-&gt;paragraph($text, $width,$height, %opts)
</pre>

<p>Print a single string into a rectangular area on the page, of given width and maximum height. The baseline of the first (top) line is at the current text position.</p><p>Apply the text within the rectangle and <b>return</b> any leftover text (if could not fit all of it within the rectangle). If called in an array context, the unused height is also <b>returned</b> (may be 0 or negative if it just filled the rectangle).</p>
<p>$continue is optional, with a default value of 0. An %opts list may be given after the fixed parameters, whether or not $continue is explicitly given.</p>
<p>If $continue is 1, the first line does <b>not</b> get special treatment for indenting or outdenting, because we're printing the continuation of the paragraph that was interrupted earlier. If it's 0, the first line may be indented or outdented.</p>
<p><b>Options:</b></p>
<dl> 
<dt>'pndnt' =&gt; $indent</dt> 
<dd>Give the amount of indent (positive) or outdent (negative, for &quot;hanging&quot;) for paragraph first lines. The unit is <i>ems</i>. This setting is ignored for centered text.</dd> 
<dt>'align' =&gt; $choice</dt> 
<dd>$choice is 'justified', 'right', 'center', 'left'; the default is 'left'. See &quot;text_justified&quot; call for options to control how a line is expanded or condensed if $choice is 'justified'. $choice may be shortened to the first letter.</dd> 
<dt>'last_align' =&gt; place</dt> 
<dd>where place is 'left' (default), 'center', or 'right' (may be shortened to first letter) allows you to specify the alignment of the last line output, but applies only when &quot;align&quot; is 'justified'.</dd> 
<dt>'underline' =&gt; $distance</dt> 
 
<dt>'underline' =&gt; [ $distance, $thickness, ... ]</dt> 
<dd>If a scalar, distance below baseline, else array reference with pairs of distance and line thickness.</dd> 
<dt>'spillover' =&gt; $over</dt> 
<dd>Controls if words in a line which exceed the given width should be &quot;spilled over&quot; the bounds, or if a new line should be used for this word. <p>$over is 1 or 0, with the default 1 (spills over the width).</p> </dd>
</dl> <p><b>Example:</b></p>

<pre>    $txt-&gt;font($font,$fontsize);
    $txt-&gt;leading($leading);
    $txt-&gt;translate($x,$y);
    $overflow = $txt-&gt;paragraph( 'long paragraph here ...',
                                 $width,
                                 $y+$leading-$bottom_margin );
</pre>
<p><b>Note:</b> if you need to change any text treatment <i>within</i> a paragraph (<b>bold</b> or <i>italicized</i> text, for instance), this can not handle it. Only plain text (all the same font, size, etc.) can be typeset with paragraph(). Also, there is currently very limited line splitting (hyphenation) to better fit to a given width, and nothing is done for &quot;widows and orphans&quot;.</p> <p><i>section, paragraphs</i></p>

<pre>    ($overflow_text, $continue, $unused_height) = $txt-&gt;section($text, $width,$height, $continue, %opts)
    $overflow_text = $txt-&gt;section($text, $width,$height, $continue, %opts)
</pre>

<p>The $text contains a string with one or more paragraphs $width wide, starting at the current text position, with a newline \n between each paragraph. Each paragraph is output (see &quot;paragraph&quot;) until the $height limit is met (a partial paragraph may be at the bottom). Whatever wasn't output, will be <b>returned</b>. If called in an array context, the unused height and the paragraph &quot;continue&quot; flag are also <b>returned</b>.</p><p>$continue is 0 for the first call of <b>section()</b>, and then use the value returned from the previous call (1 if a paragraph was cut in the middle) to prevent unwanted indenting or outdenting of the first line being printed.</p>
<p><b>Options:</b></p>
<dl> 
<dt>'pvgap' =&gt; $vertical</dt> 
<dd>Additional vertical space (unit: pt) between paragraphs (default 0). Note that this space will also be added after the last paragraph printed, <b>unless</b> you give a negative value. The |pvgap| is the value used (positive); negative tells &quot;section&quot; <i>not</i> to add the gap (space) after the last paragraph in the section.</dd>
</dl> <p>See &quot;paragraph&quot; for other %opts you can use, such as &quot;align&quot; and &quot;pndnt&quot;.</p>
<p><b>Alternate name:</b> paragraphs</p>
<p>This is for compatibility with PDF::API2, which renamed &quot;section&quot;.</p> <p><i>textlabel</i></p>

<pre>    $width = $txt-&gt;textlabel($x,$y, $font, $size, $text, %opts)
</pre>

<p>Place a line of text at an arbitrary &quot;[$x,$y]&quot; on the page, with various text settings (treatments) specified in the call.</p><dl> 
<dt>$font</dt> 
<dd>A previously created font.</dd> 
<dt>$size</dt> 
<dd>The font size (points).</dd> 
<dt>$text</dt> 
<dd>The text to be printed (a single line).</dd>
</dl> <p><b>Options:</b></p>
<dl> 
<dt>'rotate' =&gt; $deg</dt> 
<dd>Rotate $deg degrees counterclockwise from due East.</dd> 
<dt>'color' =&gt; $cspec</dt> 
<dd>A color name or permitted spec, such as &quot;#CCE840&quot;, for the character <i>fill</i>.</dd> 
<dt>'strokecolor' =&gt; $cspec</dt> 
<dd>A color name or permitted spec, such as &quot;#CCE840&quot;, for the character <i>outline</i>.</dd> 
<dt>'charspace' =&gt; $cdist</dt> 
<dd>Additional distance between characters.</dd> 
<dt>'wordspace' =&gt; $wdist</dt> 
<dd>Additional distance between words.</dd> 
<dt>'hscale' =&gt; $hfactor</dt> 
<dd>Horizontal scaling mode (percentage of normal, default is 100).</dd> 
<dt>'render' =&gt; $mode</dt> 
<dd>Character rendering mode (outline only, fill only, etc.). See &quot;render&quot; call.</dd> 
<dt>'left' =&gt; 1</dt> 
<dd>Left align on the given point. This is the default.</dd> 
<dt>'center' =&gt; 1</dt> 
<dd>Center the text on the given point.</dd> 
<dt>'right' =&gt; 1</dt> 
<dd>Right align on the given point.</dd> 
<dt>'align' =&gt; $placement</dt> 
<dd>Alternate to left, center, and right. $placement is 'left' (default), 'center', or 'right'.</dd>
</dl> <p>Other options available to &quot;text&quot;, such as underlining, can be used here.</p>
<p>The width used (in points) is <b>returned</b>.</p> <p><b>Please note</b> that textlabel() was not designed to interoperate with other text operations. It is a standalone operation, and does <i>not</i> leave a &quot;next write&quot; position (or any other setting) for another &quot;text&quot; mode operation. A following write will likely be at &quot;(0,0)&quot;, and not at the expected location.</p>
<p>textlabel() is intended as an &quot;all in one&quot; convenience function for single lines of text, such as a label on some graphics, and not as part of putting down multiple pieces of text. It <i>is</i> possible to figure out the position of a following write (either &quot;textlabel&quot; or &quot;text&quot;) by adding the returned width to the original position's <i>x</i> value (assuming left-justified positioning).</p>
<p><i>column</i></p>
<p>See PDF::Builder::Content::Column_docs for documentation.</p>
<p><b>init_state()</b></p>
<p>See PDF::Builder for code and PDF::Builder::Content::Column_docs for documentation.</p>
<p><b>pass_start_state()</b></p>
<p>See PDF::Builder for code and PDF::Builder::Content::Column_docs for documentation.</p>
<p><b>pass_end_state()</b></p>
<p>See PDF::Builder::Content::Column_docs for documentation.</p>
<p><b>unstable_state()</b></p>
<p>See PDF::Builder::Content::Column_docs for documentation</p>
