---
title: "kitten-dnd(1)"
name: "kitten-dnd"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kitten-dnd/"
description: "kitten-dnd – Perform drag and drop operations, even over SSH"
---

<p>kitten-dnd - Perform drag and drop operations, even over SSH</p> <h2>Overview</h2>
<p><i>Drag and drop of files from the shell</i></p>
<p>The <b>dnd</b> kitten can be used to drag and drop files between the shell and arbitrary GUI programs, it even works over SSH, so you can easily and seamlessly transfer files from one computer to another, simply by dragging from one kitty window to another. Using it is as simple as:</p> 
<pre>kitten dnd file-to-drag.xyz
</pre>
<p>Then, start dragging with the mouse inside the window, and <b>file-to-drag.xyz</b> will be dragged and you can drop it onto a GUI file manager or another window running this kitten. You can specify directories as well to drag entire trees.</p>
<p>Similarly, dropping works by running the kitten:</p> 
<pre>kitten dnd
</pre>
<p>Then, drag some files from a GUI file manager or another window running the dnd kitten and drop them onto this window. The files will be copied or moved (depending on which area you drop them) into the current working directory.</p>
<p>The best part is this works even over SSH. So if you just want to quickly transfer some files from one computer to another all you need to so is ssh into the remote computer:</p> 
<pre>kitten ssh remote-computer-name
</pre>
<p>Then, run the dnd kitten on the remote computer:</p> 
<pre>kitten dnd files-or-dirs-to-drag
</pre>
<p>That's it, you can now drag form or drop to the remote computer. See below for customising the behavior of the kitten via command line flags.</p>
<p>This kitten uses a new protocol developed by kitty to function, for details, see The Drag and Drop protocol.</p> <h2>Source code for dnd</h2>
<p>The source code for this kitten is available on GitHub &lt;https://github.com/kovidgoyal/kitty/tree/master/kittens/dnd&gt;.</p> <h2>Command line interface</h2> 
<pre>kitten dnd [options] [files to drag]
</pre>
<p>Perform drag and drop operations, even over SSH.</p>
<p>Any arguments on the command line are assumed to be files and directories to drag. They will be dragged as the text/uri-list MIME type which can then be dropped into any file manager or similar program to copy the files.</p>
<p>If the text/uri-list MIME type is dropped onto this window, the files and directories in it are copied into the current working directory. When dragging from this window, if a move operation is performed when dropping and the drop is to a remote machine, the files and directories to drag and deleted.</p>
<p>If data is present on STDIN it is set as text/plain when dragging, unless text/plain is specified via --drag. Any text/plain data that is dropped onto this window is output to STDOUT, if STDOUT is connected to a file, otherwise it is discarded.</p>
<p>Press the Esc or Ctrl+C keys to quit the kitten at any time, cancelling any in progress drag.</p> <h3>Options</h3> <dl> 
<dt><b>--drag &lt;DRAG&gt;</b></dt> 
<dd>When starting a drag, use the specified file as the data source for the specified MIME type. Syntax is: mime-type:path/to/file. For example image/jpeg:mypic.jpg Can be specified multiple times to drag multiple MIME types.</dd>
</dl><dl> 
<dt><b>--drop &lt;DROP&gt;</b></dt> 
<dd>When receiving a drop, use the specified file as the data destination for the specified MIME type. Syntax is: mime-type:path/to/file. For example image/jpeg:mypic.jpg Can be specified multiple times to enable receiving multiple MIME types. If no path is specified, it will prevent that MIME type being dropped, useful to disable accepting text/plain and text/uri-list.</dd>
</dl><dl> 
<dt><b>--drop-dest &lt;DROP_DEST&gt;</b></dt> 
<dd>Path to the directory in which dropped data is saved. Defaults to the current working directory.</dd>
</dl><dl> 
<dt><b>--confirm-drop-overwrite [=no]</b></dt> 
<dd>Ask for confirmation when dropping text/uri-list data if the drop will cause any existing files to be overwritten. Note that confirmation is asked only for actual file conflicts, non conflicting files are automatically created.</dd>
</dl><dl> 
<dt><b>--drop-anywhere &lt;DROP_ANYWHERE&gt;</b></dt> 
<dd>Allow dropping anywhere, not just on the Copy or Move drop regions. Dropping anywhere will perform the specified action. Default: <b>disallowed</b> Choices: <b>copy</b>, <b>disallowed</b>, <b>move</b></dd>
</dl><dl> 
<dt><b>--drag-thumbnail &lt;DRAG_THUMBNAIL&gt;</b></dt> 
<dd>Path to an image to use as the drag icon when starting a drag. Must be in PNG/JPEG/GIF/WEBP formats. Other formats will require the presence of ImageMagick on the system to load the image. If not specified, an image is derived based on the data being dragged.</dd>
</dl><dl> 
<dt><b>--drag-thumbnail-size &lt;DRAG_THUMBNAIL_SIZE&gt;</b></dt> 
<dd>The thumbnail size for the image used as the drag icon. Images larger than this size are downscaled. Note that the terminal may reject the drag if the image is too large. Default: <b>512</b></dd>
</dl><dl> 
<dt><b>--exit-on &lt;EXIT_ON&gt;</b></dt> 
<dd>A comma separated list of events to exit on. Possible events are <b>drag-finish</b>, <b>drop-finish</b> and <b>esc-key</b>. The first two events refer to a successful completion of a drag or a drop respectively. <b>esc-key</b> means press the <b>Esc</b> key. Default: <b>esc-key</b></dd>
</dl><h2>Author</h2>
<p>Kovid Goyal</p> <h2>Copyright</h2>
<p>2026, Kovid Goyal</p>
