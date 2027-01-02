---
title: "haredoc(1)"
name: "haredoc"
section: "1"
letter: "h"
url: "/docs/linux/man/1-haredoc/"
description: "haredoc – read and format Hare documentation"
---

<p>haredoc – read and format Hare documentation</p> <h2>SYNOPSIS</h2>
<pre><code>haredoc [-hanNt] [-F format] [-T tagset] [identifier|path]</code></pre><h2>DESCRIPTION</h2>
<p><b>haredoc</b> reads documentation from a source file or module. If no identifier or path is supplied, documentation is read from the Hare module contained in the current working directory, or from the root of the standard library if the current working directory doesn't contain a Hare module (see <b>hare-module</b>(5)).</p>
<p>If an identifier is supplied, it's first looked up as a declaration. If no suitable declaration exists, it's looked up as a module instead. The identifier may also include a trailing ::, in which case it will always be treated as a module. The identifier is resolved using the algorithm described in <b>DEPENDENCY</b> <b>RESOLUTION</b> in <b>hare-module</b>(5).</p> <h2>OPTIONS</h2>
<p><b>-h</b></p>
<p>Print the help text.</p>
<p><b>-a</b></p>
<p>Show undocumented members.</p>
<p><b>-F</b> <i>format</i></p>
<p>Select output format (one of &quot;html&quot; or &quot;tty&quot;). The default is &quot;tty&quot;.</p>
<p><b>-n</b></p>
<p>Include file names and line numbers of symbol declarations in the output (only applies to <b>-Ftty</b>).</p>
<p><b>-N</b></p>
<p>Print the file name and line number of a single symbol to stdout, then exit.</p>
<p><b>-t</b></p>
<p>Disable HTML template (only applies to <b>-Fhtml</b>).</p>
<p><b>-T</b> <i>tagset</i></p>
<p>Set or unset build tags. See <b>BUILD TAGS</b> in <b>hare-module</b>(5).</p> <h2>CUSTOMIZING COLORS</h2>
<p>Unless the <b>NO_COLOR</b> environment variable is set to a non-empty string, colors are rendered in the terminal with ANSI SGR escape sequences. These sequences can be customized with the <b>HAREDOC_COLORS</b> environment variable, which follows this whitespace-delimited format:</p>

<p>HAREDOC_COLORS='<i>key</i>=<i>seq</i> <i>key</i>=<i>seq</i> <i>...</i>'</p>
<p>Each <i>key=seq</i> entry assigns a valid <i>seq</i> SGR sequence to a <i>key</i> syntax category. A valid <i>seq</i> must consist only of digits and semicolons, or must be a single underscore &quot;_&quot;. Here are the initial default entries:</p>

<dl> 
<dt>1.</dt> 
<dd>normal &quot;0&quot;</dd> 
<dt>2.</dt> 
<dd>primary &quot;_&quot; (-&gt; normal)</dd> 
<dt>3.</dt> 
<dd>ident &quot;_&quot; (-&gt; normal)</dd> 
<dt>4.</dt> 
<dd>comment &quot;1&quot;</dd> 
<dt>5.</dt> 
<dd>constant &quot;_&quot; (-&gt; primary)</dd> 
<dt>6.</dt> 
<dd>function &quot;_&quot; (-&gt; primary)</dd> 
<dt>7.</dt> 
<dd>global &quot;_&quot; (-&gt; primary)</dd> 
<dt>8.</dt> 
<dd>typedef &quot;_&quot; (-&gt; primary)</dd> 
<dt>9.</dt> 
<dd>import_alias &quot;_&quot; (-&gt; normal)</dd> 
<dt>10.</dt> 
<dd>secondary &quot;_&quot; (-&gt; normal)</dd> 
<dt>11.</dt> 
<dd>keyword &quot;94&quot;</dd> 
<dt>12.</dt> 
<dd>type &quot;96&quot;</dd> 
<dt>13.</dt> 
<dd>attribute &quot;33&quot;</dd> 
<dt>14.</dt> 
<dd>operator &quot;1&quot;</dd> 
<dt>15.</dt> 
<dd>punctuation &quot;_&quot; (-&gt; normal)</dd> 
<dt>16.</dt> 
<dd>rune_string &quot;91&quot;</dd> 
<dt>17.</dt> 
<dd>number &quot;95&quot;</dd> 
<dt>18.</dt> 
<dd>label &quot;_&quot; (-&gt; normal)</dd>
</dl>
<p>Any number of entries can be specified. If a <i>seq</i> is an underscore &quot;_&quot;, then the sequence specified for &quot;normal&quot; is used, unless <i>key</i> is &quot;constant&quot;, &quot;function&quot;, &quot;global&quot;, or &quot;typedef&quot;, in which case the sequence specified for &quot;primary&quot; is used. Otherwise, if a <i>seq</i> is invalid, blank, empty, or absent, its corresponding default sequence is used.</p>
<p>For example:</p>

<p>HAREDOC_COLORS='comment=3 primary=1;4 attribute=41' haredoc log::</p> <h2>ENVIRONMENT</h2>
<p>The following environment variables affect <b>haredoc</b>'s execution:</p>

<table> <tr> <td><b>HAREPATH</b></td> <td>The list of directories to search for modules in. See <b>hare-module</b>(5).</td> </tr> <tr> <td><b>NO_COLOR</b></td> <td>Disables all color output when set to a non-empty string.</td> </tr> <tr> <td><b>HAREDOC_COLORS</b></td> <td>See <b>CUSTOMIZING COLORS</b>.</td> </tr> <tr> <td><b>HAREDOC_HTML_SRC</b></td> <td>fmt:: string which expands to a URL where a symbol's source code is browsable online (used for <b>-Fhtml</b>) when the file path relative to the working directory and the line number is given as the first and second argument to fmt:: respectively.</td> </tr>
</table>
 <h2>SEE ALSO</h2>
<p><b>haredoc</b>(5)</p>
