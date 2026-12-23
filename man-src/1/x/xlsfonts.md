---

title: "xlsfonts(1)"
name: "xlsfonts"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xlsfonts/"
description: "xlsfonts – list fonts available to X server"
---

<p>xlsfonts – list fonts available to X server</p> <h2>SYNOPSIS</h2>
<pre><code>xlsfonts [-display host:dpy] [-l]
    [-ll] [-lll] [-m] [-C] [-1] [-w
    width] [-n columns] [-u] [-o] [-fn
    pattern] [-v]</code></pre><h2>DESCRIPTION</h2>
<p>xlsfonts lists the fonts available on an X server that match the given pattern. The wildcard character &quot;*&quot; may be used to match any sequence of characters (including none), and &quot;?&quot; to match any single character. If no pattern is given, &quot;*&quot; is assumed.</p>
<p>The &quot;*&quot; and &quot;?&quot; characters must be quoted to prevent them from being expanded by the shell.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-display </b><i>host:dpy</i><b></b></dt> 
<dd>This option specifies the X server to contact.</dd> 
<dt><b>-d </b><i>host:dpy</i><b></b></dt> 
<dd>Same as <b>-display </b><i>host:dpy</i><b></b>.</dd> 
<dt><b>-l</b></dt> 
<dd>Lists some attributes of the font on one line in addition to its name.</dd> 
<dt><b>-ll</b></dt> 
<dd>Lists font properties in addition to <b>-l</b> output.</dd> 
<dt><b>-lll</b></dt> 
<dd>Lists character metrics in addition to <b>-ll</b> output.</dd> 
<dt><b>-m</b></dt> 
<dd>This option indicates that long listings should also print the minimum and maximum bounds of each font.</dd> 
<dt><b>-C</b></dt> 
<dd>This option indicates that listings should use multiple columns. This is the same as <b>-n 0</b>.</dd> 
<dt><b>-1</b></dt> 
<dd>This option indicates that listings should use a single column. This is the same as <b>-n 1</b>.</dd> 
<dt><b>-w </b><i>width</i><b></b></dt> 
<dd>This option specifies the width in characters that should be used in figuring out how many columns to print. The default is 79.</dd> 
<dt><b>-n </b><i>columns</i><b></b></dt> 
<dd>This option specifies the number of columns to use in displaying the output. By default, it will attempt to fit as many columns of font names into the number of character specified by <b>-w</b> width.</dd> 
<dt><b>-u</b></dt> 
<dd>This option indicates that the output should be left unsorted.</dd> 
<dt><b>-o</b></dt> 
<dd>This option indicates that xlsfonts should do an OpenFont (and QueryFont, if appropriate) rather than a ListFonts. This is useful if ListFonts or ListFontsWithInfo fail to list a known font (as is the case with some scaled font systems).</dd> 
<dt><b>-fn </b><i>pattern</i><b></b></dt> 
<dd>This option specifies the font name pattern to match.</dd> 
<dt><b>-v</b></dt> 
<dd>This option indicates that xlsfonts should print out the program version and exit.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-x/">X</a></b>(7), <b><a href="/docs/linux/man/1-xserver/">Xserver</a></b>(1), <b><a href="/docs/linux/man/1-xset/">xset</a></b>(1), <b><a href="/docs/linux/man/1-xfd/">xfd</a></b>(1), X Logical Font Description Conventions</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>DISPLAY</b></dt> 
<dd><b>DISPLAY</b> must be set to get the default host and display to use.</dd>
</dl> <h2>BUGS</h2>
<p>Doing ``xlsfonts -l'' can tie up your X server for a very long time. This is really a bug with single-threaded non-preemptable servers, not with this program.</p> <h2>AUTHOR</h2>
<p>Mark Lillibridge</p>
<p>Jim Fulton</p>
<p>Phil Karlton</p>
<p>Roland Mainz</p>
