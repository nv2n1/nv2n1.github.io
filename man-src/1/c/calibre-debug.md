---

title: "calibre-debug(1)"
name: "calibre-debug"
section: "1"
letter: "c"
url: "/docs/linux/man/1-calibre-debug/"
description: "calibre-debug – calibre-debug"
---

<p>calibre-debug – calibre-debug</p> 
<pre>calibre-debug [options]
</pre>
<p>Various command line interfaces useful for debugging calibre. With no options, this command starts an embedded Python interpreter. You can also run the main calibre GUI, the calibre E-book viewer and the calibre editor in debug mode.</p>
<p>It also contains interfaces to various bits of calibre that do not have dedicated command line tools, such as font subsetting, the E-book diff tool and so on.</p>
<p>You can also use <b>calibre-debug</b> to run standalone scripts. To do that use it like this:</p> <p><b>calibre-debug</b> -e myscript.py <b>--</b> <b>--option1</b> <b>--option2</b> file1 file2 ...</p><p>Everything after the <b>--</b> is passed to the script. You can also use <b>calibre-debug</b> as a shebang in scripts, like this:</p> <p>#!/usr/bin/env -S <b>calibre-debug</b> -e <b>--</b> --</p><p>Whenever you pass arguments to <b>calibre-debug</b> that have spaces in them, enclose the arguments in quotation marks. For example: &quot;/some path/with spaces&quot;</p> <h2>[OPTIONS]</h2> <dl> 
<dt><b>--add-simple-plugin</b></dt> 
<dd>Add a simple plugin (i.e. a plugin that consists of only a .py file), by specifying the path to the py file containing the plugin code.</dd>
</dl><dl> 
<dt><b>--command, -c</b></dt> 
<dd>Run Python code.</dd>
</dl><dl> 
<dt><b>--debug-device-driver, -d</b></dt> 
<dd>Debug device detection</dd>
</dl><dl> 
<dt><b>--default-programs</b></dt> 
<dd>(Un)register calibre from Windows Default Programs. <b>--default-programs</b> = <b>(register|unregister)</b></dd>
</dl><dl> 
<dt><b>--diff</b></dt> 
<dd>Run the calibre diff tool. For example: calibre-debug <b>--diff</b> file1 file2</dd>
</dl><dl> 
<dt><b>--edit-book</b></dt> 
<dd>Launch the calibre <b>&quot;</b>Edit book<b>&quot;</b> tool in debug mode. As with -g use <b>--</b> to pass command line arguments.</dd>
</dl><dl> 
<dt><b>--exec-file, -e</b></dt> 
<dd>Run the Python code in file.</dd>
</dl><dl> 
<dt><b>--explode-book, -x</b></dt> 
<dd>Explode the book into the specified folder. Usage: -x file.epub output_dir Exports the book as a collection of HTML files and metadata, which you can edit using standard HTML editing tools. Works with EPUB, AZW3, HTMLZ and DOCX files.</dd>
</dl><dl> 
<dt><b>--export-all-calibre-data</b></dt> 
<dd>Export all calibre data (books/settings/plugins). Normally, you will be asked for the export folder and the libraries to export. You can also specify them as command line arguments to skip the questions. Use absolute paths for the export folder and libraries. The special keyword <b>&quot;</b>all<b>&quot;</b> can be used to export all libraries. Examples: calibre-debug <b>--export-all-calibre-data</b> # for interactive use calibre-debug <b>--export-all-calibre-data</b> /path/to/empty/export/folder /path/to/library/folder1 /path/to/library2 calibre-debug <b>--export-all-calibre-data</b> /export/folder all # export all known libraries</dd>
</dl><dl> 
<dt><b>--gui, -g</b></dt> 
<dd>Run the GUI with debugging enabled. Debug output is printed to stdout and stderr. To pass command line arguments use <b>--</b> followed by the arguments, for example: calibre-debug -g <b>--</b> /path/to/ebook</dd>
</dl><dl> 
<dt><b>--gui-debug</b></dt> 
<dd>Run the GUI with a debug console, logging to the specified path. For internal use only, use the -g option to run the GUI in debug mode</dd>
</dl><dl> 
<dt><b>--help, -h</b></dt> 
<dd>show this help message and exit</dd>
</dl><dl> 
<dt><b>--implode-book, -i</b></dt> 
<dd>Implode a previously exploded book. Usage: -i output_dir file.epub Imports the book from the files in output_dir which must have been created by a previous call to <b>--explode-book</b>. Be sure to specify the same file type as was used when exploding.</dd>
</dl><dl> 
<dt><b>--import-calibre-data</b></dt> 
<dd>Import previously exported calibre data</dd>
</dl><dl> 
<dt><b>--inspect-mobi, -m</b></dt> 
<dd>Inspect the MOBI file(s) at the specified path(s)</dd>
</dl><dl> 
<dt><b>--kepubify</b></dt> 
<dd>Convert the specified EPUB file to KEPUB without doing a full conversion. This is what the Kobo driver does when sending files to the device.</dd>
</dl><dl> 
<dt><b>--paths</b></dt> 
<dd>Output the paths necessary to setup the calibre environment</dd>
</dl><dl> 
<dt><b>--run-plugin, -r</b></dt> 
<dd>Run a plugin that provides a command line interface. For example: calibre-debug -r <b>&quot;</b>Plugin name<b>&quot;</b> <b>--</b> file1 <b>--option1</b> Everything after the <b>--</b> will be passed to the plugin as arguments.</dd>
</dl><dl> 
<dt><b>--run-test, -t</b></dt> 
<dd>Run the named test(s). Use the special value <b>&quot;</b>all<b>&quot;</b> to run all tests. If the test name starts with a period it is assumed to be a module name. If the test name starts with @ it is assumed to be a category name.</dd>
</dl><dl> 
<dt><b>--run-without-debug</b></dt> 
<dd>Don<b>'</b>t run with the DEBUG flag set</dd>
</dl><dl> 
<dt><b>--shutdown-running-calibre, -s</b></dt> 
<dd>Cause a running calibre instance, if any, to be shutdown. Note that if there are running jobs, they will be silently aborted, so use with care.</dd>
</dl><dl> 
<dt><b>--subset-font, -f</b></dt> 
<dd>Subset the specified font. Use <b>--</b> after this option to pass option to the font subsetting program.</dd>
</dl><dl> 
<dt><b>--test-build</b></dt> 
<dd>Test binary modules in build</dd>
</dl><dl> 
<dt><b>--un-kepubify</b></dt> 
<dd>Convert the specified KEPUB file to EPUB without doing a full conversion. This is what the Kobo driver does when importing files from the device.</dd>
</dl><dl> 
<dt><b>--version</b></dt> 
<dd>show program<b>'</b>s version number and exit</dd>
</dl><dl> 
<dt><b>--viewer, -w</b></dt> 
<dd>Run the E-book viewer in debug mode. As with -g use <b>--</b> to pass command line arguments.</dd>
</dl><h2>Author</h2>
<p>Kovid Goyal</p> <h2>Copyright</h2>
<p>Kovid Goyal</p>
