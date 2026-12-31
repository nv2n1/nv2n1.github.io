---

title: "foomatic-ppd-options(1)"
name: "foomatic-ppd-options"
section: "1"
letter: "f"
url: "/docs/linux/man/1-foomatic-ppd-options/"
description: "foomatic-ppd-options – show the PPD options"
---

<p>foomatic-ppd-options – show the PPD options</p> <h2>SYNOPSIS</h2>
<pre><code>foomatic-ppd-options [-d=debuglevel] [ ppdfiles ]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>foomatic-ppd-options</b> program reads the specified PPD files or stdin and decodes the PPD file to produce a list of options. This is really just a text based version of other print configuration tools.</p>

<p>The output format consists of a set of lines, each starting with a keyword, followed by a set of options and the default value. For example:</p> <pre>makemodel = Tektronix Phaser 350 Foomatic/Postscript (recommended)
name=PageSize; default=Letter; options=Letter (US Letter), \
    A4 (A4), 11x17 (11x17), A3 (A3), A5 (A5), B5 (B5 \(JIS\)),...
name=PageRegion; default=Letter; options=Letter (US Letter), A4 (A4), ...</pre> 
<p>Each option starts with the <b>name</b> tag, followed by a default value (if any), followed by the set of options and a comment describing them. Punctuation in the comment is escaped.</p> <h3>Options</h3>
<dl> 
<dt><b>-d</b><i>debuglevel</i></dt> 
<dd>Set the debug level. 0 disables debug messages.  </dd> 
<dt><b>[ files ]</b></dt> 
<dd>The list of PPD files to read for options. A '-' causes STDIN to be read.   </dd>
</dl> <h2>EXIT STATUS</h2>
<p><b>foomatic-ppd-options</b> exits with a 0 status if successful, and nonzero if an error. An error message is also printed on standard error (STDERR).</p>
 <h2>AUTHOR</h2>
<p>Patrick Powell &lt;papowell at astart.com&gt;</p>
 <h2>BUGS</h2>
<p>Probably. But it has been tested.</p>
