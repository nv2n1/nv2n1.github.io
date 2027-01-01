---

title: "markdown(1)"
name: "markdown"
section: "1"
letter: "m"
url: "/docs/linux/man/1-markdown/"
description: "markdown – text to html conversion tool"
---

<p><code>markdown</code> – text to html conversion tool</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>markdown</code></td> <td>[<code>-d</code>] [<code>-T</code>] [<code>-V</code>] [<code>-b</code> <var>url-base</var>] [<code>-C</code> <var>prefix</var>] [<code>-F</code> bitmap] [<code>-f</code> <var>flags</var>] [<code>-n</code>] [<code>-o</code> file] [<code>-S</code>] [<code>-s</code> text] [<code>-t</code> text] [textfile]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>markdown</code> utility reads the <a href="/docs/linux/man/7-markdown/">markdown</a>(7)-formatted textfile (or stdin if not specified,) compiles it, and writes the html output to stdout.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-b</code> <var>url-base</var></dt> 
<dd>Links in source beginning with / will be prefixed with <var>url-base</var> in the output.</dd> 
<dt><code>-C</code></dt> 
<dd>When processing markdown extra-style footnotes, use the given prefix instead of the default of <var>fn</var>.</dd> 
<dt><code>-d</code></dt> 
<dd>Instead of writing the html file, dump a parse tree to stdout.</dd> 
<dt><code>-f</code> <var>flags</var></dt> 
<dd>Set or clear various translation flags. The flags are in a comma-delimited list, with an optional <var>+</var> (enable), <var>-</var> (disable), or <var>no</var> (disable) lprefix on each flag. <dl> 
<dt><var>links</var></dt> 
<dd>Allow links.</dd> 
<dt><var>image</var></dt> 
<dd>Allow images.</dd> 
<dt><var>smarty</var></dt> 
<dd>Enable smartypants.</dd> 
<dt><var>pants</var></dt> 
<dd>Enable smartypants.</dd> 
<dt><var>html</var></dt> 
<dd>Allow raw html.</dd> 
<dt><var>strict</var></dt> 
<dd>Disable superscript, strikethrough &amp; relaxed emphasis.</dd> 
<dt><var>ext</var></dt> 
<dd>Enable pseudo-protocols.</dd> 
<dt><var>cdata</var></dt> 
<dd>Generate code for xml <i>![CDATA[...]]</i>.</dd> 
<dt><var>superscript</var></dt> 
<dd>Enable superscript processing.</dd> 
<dt><var>emphasis</var></dt> 
<dd>Emphasis happens <i>everywhere</i>.</dd> 
<dt><var>tables</var></dt> 
<dd>Don't process PHP Markdown Extra tables.</dd> 
<dt><var>del</var></dt> 
<dd>Enable <i>~~strikethrough~~</i>.</dd> 
<dt><var>strikethrough</var></dt> 
<dd>Enable <i>~~strikethrough~~</i>.</dd> 
<dt><var>toc</var></dt> 
<dd>Enable table-of-contents processing.</dd> 
<dt><var>1.0</var></dt> 
<dd>Compatibility with MarkdownTest_1.0</dd> 
<dt><var>autolink</var></dt> 
<dd>Make http://foo.com a link even without <i>&lt;&gt;</i>.</dd> 
<dt><var>safelink</var></dt> 
<dd>Paranoid check for link protocol.</dd> 
<dt><var>header</var></dt> 
<dd>Process pandoc-style header blocks.</dd> 
<dt><var>tabstop</var></dt> 
<dd>Expand tabs to 4 spaces.</dd> 
<dt><var>divquote</var></dt> 
<dd>Allow &gt;%class% blocks.</dd> 
<dt><var>alphalist</var></dt> 
<dd>Allow alphabetic lists.</dd> 
<dt><var>definitionlist</var></dt> 
<dd>Allow definition lists at all (default). Use <i>dldiscount</i> and <i>dlextra</i> to control which syntaxes are respected.</dd> 
<dt><var>dldiscount</var></dt> 
<dd>Enable discount-style definition lists (default).</dd> 
<dt><var>dlextra</var></dt> 
<dd>Enable extra-style definition lists (not default). Both styles may be enabled simultaneously.</dd> 
<dt><var>footnote</var></dt> 
<dd>Allow markdown extra-style footnotes.</dd> 
<dt><var>style</var></dt> 
<dd>Extract &lt;style&gt; blocks from the output.</dd> 
<dt><var>fencedcode</var></dt> 
<dd>Allow fenced code blocks (not default).</dd> 
<dt><var>idanchor</var></dt> 
<dd>Use id= anchors for table-of-contents links instead of &lt;a name=/&gt; (not default).</dd> 
<dt><var>githubtags</var></dt> 
<dd>Allow underscore and dash in passed through element names (not default).</dd> 
<dt><var>urlencodedanchor</var></dt> 
<dd>Use url-encoded chars for multibyte and nonalphanumeric chars rather than dots in toc links.</dd> </dl> <p>As an example, the option <code>-f</code> <var>nolinks,smarty</var> tells <code>markdown</code> to not allow &lt;a tags, and to do smarty pants processing.</p> </dd> 
<dt><code>-F</code> <var>bitmap</var></dt> 
<dd>Set translation flags. <var>Bitmap</var> is a bit map of the various configuration options described in markdown(3) (the flag values are defined in mkdio.h)</dd> 
<dt><code>-n</code></dt> 
<dd>Don't write generated html.</dd> 
<dt><code>-o</code> file</dt> 
<dd>Write the generated html to file.</dd> 
<dt><code>-S</code></dt> 
<dd>output &lt;style&gt; blocks.</dd> 
<dt><code>-V</code></dt> 
<dd>Show the version# and compile-time configuration data. <p>If the version includes the string <i>DEBUG</i>, <code>markdown</code> was configured with memory allocation debugging.</p> <p>If the version includes the string <i>TAB</i>, <code>markdown</code> was configured to use the specified tabstop.</p> </dd> 
<dt><code>-VV</code></dt> 
<dd>Show the version#, the compile-time configuration, and the run-time configuration.</dd> 
<dt><code>-t</code> <var>text</var></dt> 
<dd>Use mkd_text(3) to format <var>text</var> instead of processing stdin with the markdown(3) function.</dd> 
<dt><code>-T</code></dt> 
<dd>If run with the table-of-content flag on, dump the table of contents before the formatted text.</dd> 
<dt><code>-s</code> <var>text</var></dt> 
<dd>Use the markdown(3) function to format <var>text</var>.</dd>
</dl> <h2>RETURN VALUES</h2>
<p>The <code>markdown</code> utility exits 0 on success, and &gt;0 if an error occurs.</p> <h2>SEE ALSO</h2>
<p>markdown(3), <a href="/docs/linux/man/7-markdown/">markdown</a>(7), <a href="/docs/linux/man/7-mkd-extensions/">mkd-extensions</a>(7).</p> <h2>AUTHOR</h2>
<p>David Parsons (<code>orc@pell.portland.or.us</code>)</p>
