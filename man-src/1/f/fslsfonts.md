---

title: "fslsfonts(1)"
name: "fslsfonts"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fslsfonts/"
description: "fslsfonts – list fonts served by X font server"
---

<p>fslsfonts – list fonts served by X font server</p> <h2>SYNOPSIS</h2>
<pre><code>fslsfonts [-options ...] [-fn pattern]</code></pre><h2>DESCRIPTION</h2>
<p><i>fslsfonts</i> lists the fonts that match the given <i>pattern</i>. The wildcard character &quot;*&quot; may be used to match any sequence of characters (including none), and &quot;?&quot; to match any single character. If no pattern is given, &quot;*&quot; is assumed.</p>
<p>The &quot;*&quot; and &quot;?&quot; characters must be quoted to prevent them from being expanded by the shell.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-server <i>servername</i></b></dt> 
<dd>This option specifies the X font server to contact. <i>servername</i> must be specified in one of the formats defined in the <i>Font Server Names</i> section of <a href="/docs/linux/man/7-x/">X</a>(7). If not specified, the server name in the <b>FONTSERVER</b> environment variable is used.</dd> 
<dt><b>-l</b></dt> 
<dd>Lists some attributes of the font on one line in addition to its name.</dd> 
<dt><b>-ll</b></dt> 
<dd>Lists font properties in addition to <b>-l</b> output.</dd> 
<dt><b>-lll</b></dt> 
<dd>Supported for compatibility with <i>xlsfonts</i>, but output is the same as for <b>-ll</b>.</dd> 
<dt><b>-m</b></dt> 
<dd>This option indicates that long listings should also print the minimum and maximum bounds of each font.</dd> 
<dt><b>-C</b></dt> 
<dd>This option indicates that listings should use multiple columns. This is the same as <b>-n 0</b>.</dd> 
<dt><b>-1</b></dt> 
<dd>This option indicates that listings should use a single column. This is the same as <b>-n 1</b>.</dd> 
<dt><b>-w <i>width</i></b></dt> 
<dd>This option specifies the width in characters that should be used in figuring out how many columns to print. The default is 79.</dd> 
<dt><b>-n <i>columns</i></b></dt> 
<dd>This option specifies the number of columns to use in displaying the output. The default is 0, which will attempt to fit as many columns of font names into the number of character specified by <b>-w</b> <i>width</i>.</dd> 
<dt><b>-u</b></dt> 
<dd>This option indicates that the output should be left unsorted.</dd> 
<dt><b>-version</b></dt> 
<dd>This option prints the program version and exits.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>FONTSERVER</b></dt> 
<dd>To get the default fontserver. The server name must be specified in one of the formats defined in the <i>Font Server Names</i> section of <a href="/docs/linux/man/7-x/">X</a>(7).</dd>
</dl> <h2>SEE ALSO</h2>
<p>xfs(1), <a href="/docs/linux/man/1-showfont/">showfont</a>(1), <a href="/docs/linux/man/1-xlsfonts/">xlsfonts</a>(1), <a href="/docs/linux/man/7-x/">X</a>(7).</p> <h2>BUGS</h2>
<p>Doing ``fslsfonts -l'' can tie up your server for a very long time. This is really a bug with single-threaded non-preemptable servers, not with this program.</p> <h2>AUTHOR</h2>
<p>Dave Lemke, Network Computing Devices, Inc</p>
