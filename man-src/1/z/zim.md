---

title: "zim(1)"
name: "zim"
section: "1"
letter: "z"
url: "/docs/linux/man/1-zim/"
description: "zim – A Desktop Wiki Editor"
---

<p> zim &#8211; A Desktop Wiki Editor </p>
<h2>SYNOPSIS</h2>
<p> usage: zim [OPTIONS] [NOTEBOOK [PAGE]]<br/>
or: zim &#8211;server&nbsp;[OPTIONS]&nbsp;[NOTEBOOK]<br/>
or: zim &#8211;export&nbsp;[OPTIONS]&nbsp;NOTEBOOK&nbsp;[PAGE]<br/>
or: zim &#8211;search NOTEBOOK QUERY<br/>
or: zim &#8211;index&nbsp;&nbsp;NOTEBOOK<br/>
or: zim &#8211;plugin PLUGIN&nbsp;[ARGUMENTS]<br/>
or: zim &#8211;manual&nbsp;[OPTIONS]&nbsp;[PAGE]<br/>
or: zim &#8211;help </p>
<h2>DESCRIPTION</h2>
<p> Zim is a graphical text editor used to maintain a collection of wiki pages. Each page can contain links to other pages, simple formatting and images. Pages are stored in a folder structure, like in an outliner, and can have attachments. Creating a new page is as easy as linking to a nonexistent page. All data is stored in plain text files with wiki formatting. Various plugins provide additional functionality, like a task list manager, an equation editor, a tray icon, and support for version control. </p>
<p> Zim can be used to: * Keep an archive of notes * Take notes during meetings or lectures * Organize task lists * Draft blog entries and emails * Do brainstorming</p>
<h2>OPTIONS</h2>
<p> General Options:<br/>
&nbsp;&nbsp;&#8211;gui&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;run the editor&nbsp;(this is the default)<br/>
&nbsp;&nbsp;&#8211;server&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;run the web server<br/>
&nbsp;&nbsp;&#8211;export&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;export to a different format<br/>
&nbsp;&nbsp;&#8211;search&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;run a search query on a notebook<br/>
&nbsp;&nbsp;&#8211;index&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;build an index for a notebook<br/>
&nbsp;&nbsp;&#8211;plugin&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;call a specific plugin function<br/>
&nbsp;&nbsp;&#8211;manual&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;open the user manual<br/>
&nbsp;&nbsp;-V, &#8211;verbose&nbsp;&nbsp;&nbsp;&nbsp;print information to terminal<br/>
&nbsp;&nbsp;-D, &#8211;debug&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;print debug messages<br/>
&nbsp;&nbsp;-v, &#8211;version&nbsp;&nbsp;&nbsp;&nbsp;print version and exit<br/>
&nbsp;&nbsp;-h, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;print this text </p>
<p> GUI Options:<br/>
&nbsp;&nbsp;&#8211;list&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;show the list with notebooks instead of<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;opening the default notebook<br/>
&nbsp;&nbsp;&#8211;geometry&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;window size and position as WxH+X+Y<br/>
&nbsp;&nbsp;&#8211;fullscreen&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;start in fullscreen mode<br/>
&nbsp;&nbsp;&#8211;standalone&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;start a single instance, no background process </p>
<p> Server Options:<br/>
&nbsp;&nbsp;&#8211;port&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;port to use&nbsp;(defaults to 8080)<br/>
&nbsp;&nbsp;&#8211;template&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;name of the template to use<br/>
&nbsp;&nbsp;&#8211;gui&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;run the gui wrapper for the server </p>
<p> Export Options:<br/>
&nbsp;&nbsp;-o, &#8211;output&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;output directory&nbsp;(mandatory option)<br/>
&nbsp;&nbsp;&#8211;format&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;format to use&nbsp;(defaults to&nbsp;&#8216;html&#8217;)<br/>
&nbsp;&nbsp;&#8211;template&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;name of the template to use<br/>
&nbsp;&nbsp;&#8211;root-url&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;url to use for the document root<br/>
&nbsp;&nbsp;&#8211;index-page&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;index page name<br/>
&nbsp;&nbsp;-r, &#8211;recursive&nbsp;&nbsp;when exporting a page, also export sub-pages<br/>
&nbsp;&nbsp;-s, &#8211;singlefile export all pages to a single output file<br/>
&nbsp;&nbsp;-O, &#8211;overwrite&nbsp;&nbsp;force overwriting existing file(s) </p>
<p> Search Options:<br/>
&nbsp;&nbsp;None </p>
<p> Index Options:<br/>
&nbsp;&nbsp;None </p>
<p> Try &#8216;zim &#8211;manual&#8217; for more help. </p>
<h2>AUTHOR</h2>
<p> Jaap Karssenberg &lt;jaap.karssenberg [at] gmail.com&gt; </p>
<h2>SEE ALSO</h2>
<p> The full documentation for <code>zim</code> is maintained as a zim notebook. The command</p>
<dl>
<dd> <code>zim --manual</code></dd></dl>
<p> should give you access to the complete manual. </p>
<p> The website for <code>zim</code> can be found at <i><a rel="nofollow" href="http://www.zim-wiki.org">http://www.zim-wiki.org</a></i> </p>
