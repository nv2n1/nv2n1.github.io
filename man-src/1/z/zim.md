---

title: "zim(1)"
name: "zim"
section: "1"
letter: "z"
url: "/docs/linux/man/1-zim/"
description: "zim – A Desktop Wiki Editor"
---

<p>zim – A Desktop Wiki Editor</p>
 <h2>SYNOPSIS</h2>
<p>usage: zim [OPTIONS] [NOTEBOOK [PAGE_LINK]] or: zim --gui [OPTIONS] [NOTEBOOK [PAGE_LINK]] or: zim --server [OPTIONS] [NOTEBOOK] or: zim --export [OPTIONS] NOTEBOOK [PAGE] or: zim --import [OPTIONS] NOTEBOOK PAGE FILES or: zim --search [OPTIONS] NOTEBOOK QUERY or: zim --index [OPTIONS] NOTEBOOK or: zim --plugin PLUGIN [ARGUMENTS] or: zim --manual [OPTIONS] [PAGE_LINK] or: zim --help</p><p>NOTEBOOK can be a local file path, a local file URI or a notebook name PAGE is be a fully specified page name PAGE_LINK is a fully specified page name optionally extended with an anchor ID</p><h2>DESCRIPTION</h2>
<p>Zim is a graphical text editor used to maintain a collection of wiki pages. Each page can contain links to other pages, simple formatting, and images. Pages are stored in a folder structure, like in an outliner, and can have attachments. Creating a new page is as easy as linking to a nonexistent page. All data is stored in plain text files with wiki formatting. Various plugins provide additional functionality, like a task list manager, an equation editor, a tray icon, and support for version control.</p>

<p>Zim can be used to:</p>

<dl> 
<dt>•</dt> 
<dd>Keep an archive of notes</dd> 
<dt>•</dt> 
<dd>Keep a daily or weekly journal</dd> 
<dt>•</dt> 
<dd>Take notes during meetings or lectures</dd> 
<dt>•</dt> 
<dd>Organize task lists</dd> 
<dt>•</dt> 
<dd>Draft blog entries and emails</dd> 
<dt>•</dt> 
<dd>Do brainstorming</dd>
</dl> <h2>OPTIONS</h2>
<p>General Options: <br/> --gui run the editor (this is the default) <br/> --server run the web server <br/> --export export to a different format <br/> --import import one or more files into a notebook <br/> --search run a search query on a notebook <br/> --index build an index for a notebook <br/> --plugin call a specific plugin function <br/> --manual open the user manual <br/> -V, --verbose print information to terminal <br/> -D, --debug print debug messages <br/> -v, --version print version and exit <br/> -h, --help print this text</p>
<p>GUI Options: <br/> --list show the list with notebooks instead of <br/> opening the default notebook <br/> --geometry window size and position as WxH+X+Y <br/> --fullscreen start in fullscreen mode <br/> --non-unique start a new process, do not connect to an existing process <br/> --standalone start a new process per notebook, implies --non-unique</p>
<p>Server Options: <br/> --port port to use (defaults to 8080) <br/> --template name or filepath of the template to use <br/> --private serve only to localhost <br/> --gui run the gui wrapper for the server</p>
<p>Export Options: <br/> -o, --output output directory (mandatory option) <br/> --format format to use (defaults to 'html') <br/> --template name or filepath of the template to use <br/> --root-url url to use for the document root <br/> --index-page index page name <br/> -r, --recursive when exporting a page, also export sub-pages <br/> -s, --singlefile export all pages to a single output file <br/> -O, --overwrite force overwriting existing file(s)</p>
<p>Import Options: <br/> --format format to read (defaults to 'wiki') <br/> --assubpage import files as sub-pages of PATH, this is implicit true <br/> when PATH ends with a &quot;:&quot; or when multiple files are given</p>
<p>Search Options: <br/> -s, --with-scores print score for each page, sort by score</p>
<p>Index Options: <br/> -f, --flush flush the index first and force re-building</p>
<p>Try 'zim --manual' for more help.</p>
 <h2>AUTHOR</h2>
<p>Jaap Karssenberg &lt;jaap.karssenberg@gmail.com&gt;</p>
 <h2>SEE ALSO</h2>
<p>The full documentation for <b>zim</b> is maintained as a zim notebook. The command</p>
<dl> 
 
<dd><b>zim --manual</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
<p>The website for <b>zim</b> can be found at <i>https://www.zim-wiki.org</i></p>
