---

title: "osd_cat(1)"
name: "osd_cat"
section: "1"
letter: "o"
url: "/docs/linux/man/1-osd_cat/"
description: "osd_cat – X on-screen file displayer"
---

<p>osd_cat – X on-screen file displayer</p> <h2>SYNOPSIS</h2>
<pre><code>osd_cat [OPTION] [FILE]...
osd_cat -b percentage|slider [OPTION]</code></pre><h2>DESCRIPTION</h2>
<p>Display FILE, or standard input, on X screen.</p>
<dl> 
<dt><b>-p</b>, <b>--pos</b>=<i>POS</i></dt> 
<dd>This option tells <b>osd_cat</b> where to display the text. <i>POS</i> can be <b>top</b>, <b>middle</b>, or <b>bottom</b>. The default is <b>top</b>.</dd> 
<dt><b>-o</b>, <b>--offset</b>=<i>OFFSET</i></dt> 
<dd>This option specifies the <i>offset</i> from the top or bottom of screen the text is displayed. The default is <b>0</b>.</dd> 
<dt><b>-A</b>, <b>--align</b>=<i>ALIGN</i></dt> 
<dd>This option tells <b>osd_cat</b> where to display the text. <i>ALIGN</i> can be <b>left</b>, <b>right</b> or <b>center</b>. The default is <b>left</b>.</dd> 
<dt><b>-i</b>, <b>--indent</b>=<i>OFFSET</i></dt> 
<dd>This option specifies the <i>INDENT</i> from the left of screen the text is displayed. The default is <b>0</b>.</dd> 
<dt><b>-f</b>, <b>--font</b>=<i>FONT</i></dt> 
<dd>This option specifies the <i>FONT</i> to be used for displaying the text. The default is <b>fixed</b>.</dd> 
<dt><b>-c</b>, <b>--color</b>=<i>COLOR</i></dt> 
<dd>This option specifies the <i>COLOR</i> to be used for displaying the text. The default is <b>red</b>.</dd> 
<dt><b>-d</b>, <b>--delay</b>=<i>TIME</i></dt> 
<dd>This option specifies the number of seconds the text is displayed. The default is <b>5</b> seconds.</dd> 
<dt><b>-l</b>, <b>--lines</b>=<i>LINES</i></dt> 
<dd>This option specifies the number of <i>LINES</i> to scroll the display over. The default is <b>5</b>.</dd> 
<dt><b>-s</b>, <b>--shadow</b>=<i>OFFSET</i></dt> 
<dd>This option specifies the <i>OFFSET</i> of the text shadow. The default is <b>0</b>, which means no text shadow is created.</dd> 
<dt><b>-S</b>, <b>--shadowcolour</b>=<i>COLOUR</i></dt> 
<dd>This option specifies the <i>COLOUR</i> of the text shadow. The default is <b>black</b>.</dd> 
<dt><b>-O</b>, <b>--outline</b>=<i>WIDTH</i></dt> 
<dd>This option specifies the <i>WIDTH</i> of the text outline. The default is <b>0</b>, which is no outline.</dd> 
<dt><b>-u</b>, <b>--outlinecolour</b>=<i>COLOUR</i></dt> 
<dd>This option specifies the <i>COLOUR</i> of the text outline. The default is <b>black</b>.</dd> 
<dt><b>-a</b>, <b>--age</b>[=<i>SCROLL_AGE</i>]</dt> 
<dd>This option affects screen redrawing. If <i>SCROLL_AGE</i> seconds pass before a new line is ready (for example, you're reading from a pipe), all lines are cleared at once instead of being scrolled off as new lines replace old lines. The default is <b>0</b>. <br/> When no <i>SCROLL_AGE</i> is explicitly given, the current value from <i>DELAY</i> is used.</dd> 
<dt><b>-w</b>, <b>--wait</b></dt> 
<dd>This option also affects screen redrawing. When there is data ready to be put on screen, this option will cause <b>osd_cat</b> to wait until the display is clear. An alternative to scrolling.</dd> 
<dt><b>-b</b>, <b>--barmode</b>=<i>TYPE</i></dt> 
<dd>Lets you display a percentage or slider bar instead of just text. <i>TYPE</i> may be <b>percentage</b> or <b>slider</b>. In this mode no text is read from any file, but the following options can be used:</dd> 
<dt><b>-P</b>, <b>--percentage</b>=<i>PERCENTAGE</i></dt> 
<dd>This option specified the position of the percentage / slider bar. <i>PERCENTAGE</i> may be in the range from <b>0</b> to <b>100</b>, the default is <b>50</b>.</dd> 
<dt><b>-T</b>, <b>--text</b>=<i>TEXT</i></dt> 
<dd>This option specifies an optional <i>TEXT</i> which gets displayed above the percentage bar. The default is empty, so no additional text is displayed.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>display help (which is often more up to date) and exit</dd>
</dl>
<p>With no <i>FILE</i>, or when <i>FILE</i> is <b>-</b>, read standard input.</p> <h2>AUTHOR</h2>
<p>Martijn van de Streek &lt;martijn@foodfight.org&gt;, Some patching done by Malcolm Valentine &lt;farkit@iprimus.com.au&gt; and Tim Wright &lt;tim@ignavus.net&gt;. <br/> xosd was written by Andre Renaud &lt;andre@ignavus.net&gt; and is maintained by Tim Wright &lt;tim@ignavus.net&gt;</p> <h2>SEE ALSO</h2>
<p>More information on the X OSD Library and its author can be found on <a href="http://www.ignavus.net/software.html">http://www.ignavus.net/software.html</a></p> <h2>COPYRIGHT</h2>
<p>It is distributed under the GNU General Public License.</p>
