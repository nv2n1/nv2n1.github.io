---
title: "kitten-clipboard(1)"
name: "kitten-clipboard"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kitten-clipboard/"
description: "kitten-clipboard – Copy/paste with the system clipboard, even over SSH"
---

<p>kitten-clipboard - Copy/paste with the system clipboard, even over SSH</p> <h2>Overview</h2>
<p><i>Copy/paste to the system clipboard from shell scripts</i></p>
<p>The <b>clipboard</b> kitten can be used to read or write to the system clipboard from the shell. It even works over SSH. Using it is as simple as:</p> 
<pre>echo hooray | kitten clipboard
</pre>
<p>All text received on <b>STDIN</b> is copied to the clipboard.</p>
<p>To get text from the clipboard:</p> 
<pre>kitten clipboard --get-clipboard
</pre>
<p>The text will be written to <b>STDOUT</b>. Note that by default kitty asks for permission when a program attempts to read the clipboard. This can be controlled via <b>clipboard_control</b>.</p>
<p>Added in version 0.27.0: Support for copying arbitrary data types</p>

<p>The clipboard kitten can be used to send/receive more than just plain text from the system clipboard. You can transfer arbitrary data types. Best illustrated with some examples:</p> 
<pre># Copy an image to the clipboard:
kitten clipboard picture.png
# Copy an image and some text to the clipboard:
kitten clipboard picture.jpg text.txt
# Copy text from STDIN and an image to the clipboard:
echo hello | kitten clipboard picture.png /dev/stdin
# Copy any raster image available on the clipboard to a PNG file:
kitten clipboard -g picture.png
# Copy an image to a file and text to STDOUT:
kitten clipboard -g picture.png /dev/stdout
# List the formats available on the system clipboard
kitten clipboard -g -m . /dev/stdout
</pre>
<p>Normally, the kitten guesses MIME types based on the file names. To control the MIME types precisely, use the <b>--mime</b> option.</p>
<p>This kitten uses a new protocol developed by kitty to function, for details, see Copying all data types to the clipboard.</p> <h2>Source code for clipboard</h2>
<p>The source code for this kitten is available on GitHub &lt;https://github.com/kovidgoyal/kitty/tree/master/kittens/clipboard&gt;.</p> <h2>Command line interface</h2> 
<pre>kitten clipboard [options] [files to copy to/from]
</pre>
<p>Read or write to the system clipboard.</p>
<p>This kitten operates most simply in filter mode. To set the clipboard text, pipe in the new text on <b>STDIN</b>. Use the <b>--get-clipboard</b> option to instead output the current clipboard text content to <b>STDOUT</b>. Note that copying from the clipboard will cause a permission popup, see <b>clipboard_control</b> for details.</p>
<p>For more control, specify filename arguments. Then, different MIME types can be copied to/from the clipboard. Some examples:</p> 
<pre># Copy an image to the clipboard:
kitten clipboard picture.png
# Copy an image and some text to the clipboard:
kitten clipboard picture.jpg text.txt
# Copy text from STDIN and an image to the clipboard:
echo hello | kitten clipboard picture.png /dev/stdin
# Copy any raster image available on the clipboard to a PNG file:
kitten clipboard -g picture.png
# Copy an image to a file and text to STDOUT:
kitten clipboard -g picture.png /dev/stdout
# List the formats available on the system clipboard
kitten clipboard -g -m . /dev/stdout
</pre>
<h3>Options</h3> <dl> 
<dt><b>--get-clipboard [=no], -g [=no]</b></dt> 
<dd>Output the current contents of the clipboard to STDOUT. Note that by default kitty will prompt for permission to access the clipboard. Can be controlled by <b>clipboard_control</b>.</dd>
</dl><dl> 
<dt><b>--use-primary [=no], -p [=no]</b></dt> 
<dd>Use the primary selection rather than the clipboard on systems that support it, such as Linux.</dd>
</dl><dl> 
<dt><b>--mime &lt;MIME&gt;, -m &lt;MIME&gt;</b></dt> 
<dd>The mimetype of the specified file. Useful when the auto-detected mimetype is likely to be incorrect or the filename has no extension and therefore no mimetype can be detected. If more than one file is specified, this option should be specified multiple times, once for each specified file. When copying data from the clipboard, you can use wildcards to match MIME types. For example: <b>--mime 'text/*'</b> will match any textual MIME type available on the clipboard, usually the first matching MIME type is copied. The special MIME type <b>.</b> will return the list of available MIME types currently on the system clipboard.</dd>
</dl><dl> 
<dt><b>--alias &lt;ALIAS&gt;, -a &lt;ALIAS&gt;</b></dt> 
<dd>Specify aliases for MIME types. Aliased MIME types are considered equivalent. When copying to clipboard both the original and alias are made available on the clipboard. When copying from clipboard if the original is not found, the alias is used, as a fallback. Can be specified multiple times to create multiple aliases. For example: <b>--alias text/plain=text/x-rst</b> makes <b>text/plain</b> an alias of <b>text/rst</b>. Aliases are not used in filter mode. An alias for <b>text/plain</b> is automatically created if <b>text/plain</b> is not present in the input data, but some other <b>text/*</b> MIME is present.</dd>
</dl><dl> 
<dt><b>--wait-for-completion [=no]</b></dt> 
<dd>Wait till the copy to clipboard is complete before exiting. Useful if running the kitten in a dedicated, ephemeral window. Only needed in filter mode.</dd>
</dl><dl> 
<dt><b>--password &lt;PASSWORD&gt;</b></dt> 
<dd>A password to use when accessing the clipboard. If the user chooses to accept the password future invocations of the kitten will not have a permission prompt in this tty session. Does not work in filter mode. Must be of the form: text:actual-password or fd:integer (a file descriptor number to read the password from) or file:path-to-file (a file from which to read the password). Note that you must also specify a human friendly name using the <b>--human-name</b> flag.</dd>
</dl><dl> 
<dt><b>--human-name &lt;HUMAN_NAME&gt;</b></dt> 
<dd>A human friendly name to show the user when asking for permission to access the clipboard.</dd>
</dl><h2>Author</h2>
<p>Kovid Goyal</p> <h2>Copyright</h2>
<p>2026, Kovid Goyal</p>
