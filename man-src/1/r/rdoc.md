---

title: "rdoc(1)"
name: "rdoc"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rdoc/"
description: "rdoc3.0 – Generate documentation from Ruby script files"
---

<p> rdoc3.0 &#8211; Generate documentation from Ruby script files </p>
<h2>SYNOPSIS</h2>
<p> rdoc3.0 [options] [names&#8230;]</p>
<h2>DESCRIPTION</h2>
<p> Files are parsed, and the information they contain collected, before any output is produced. This allows cross references between all files to be resolved. If a name is a directory, it is traversed. If no names are specified, all Ruby files in the current directory (and subdirectories) are processed. </p>
<p> Available output formatters: chm, html, ri, xml </p>
<p> For information on where the output goes, use: </p>
<pre>
    rdoc --help-output
</pre>
<h2>OPTIONS</h2>
<dl>
<dd> <code>--accessor, -A accessorname[,..]</code> comma separated list of additional class methods that should be treated like &#8216;attr_reader&#8217; and friends. Option may be repeated. Each accessorname may have &#8216;=text&#8217; appended, in which case that text appears where the r/w/rw appears for normal accessors.</dd>
<dd> <code>--all, -a</code> include all methods (not just public) in the output.</dd>
<dd> <code>--charset, -c charset</code> specifies HTML character-set</dd>
<dd> <code>--debug, -D</code> displays lots on internal stuff</dd>
<dd> <code>--diagram, -d</code> generate diagrams showing modules and classes. You need dot V1.8.6 or later to use the &#8211;diagram option correctly. Dot is available from &lt;URL:<a rel="nofollow" href="http://www.research.att.com/sw/tools/graphviz/">http://www.research.att.com/sw/tools/graphviz/</a>&gt;.</dd>
<dd> <code>--exclude, -x pattern</code> do not process files or directories matching pattern. Files given explicitly on the command line will never be excluded.</dd>
<dd> <code>--extension, -E new = old</code> treat files ending with .new as if they ended with .old. Using &#8216;-E cgi=rb&#8217; will cause xxx.cgi to be parsed as a Ruby file</dd>
<dd> <code>--fileboxes, -F</code> classes are put in boxes which represents files, where these classes reside. Classes shared between more than one file are shown with list of files that sharing them. Silently discarded if &#8211;diagram is not given Experimental.</dd>
<dd> <code>--fmt, -f formatname</code> set the output formatter (see below).</dd>
<dd> <code>--help, -h</code> print usage.</dd>
<dd> <code>--help-output, -O</code> explain the various output options.</dd>
<dd> <code>--image-format, -I gif|png|jpg|jpeg</code> sets output image format for diagrams. Can be png, gif, jpeg, jpg. If this option is omitted, png is used. Requires &#8211;diagram.</dd>
<dd> <code>--include, -i dir[,dir&#8230;]</code> set (or add to) the list of directories to be searched when satisfying :include: requests. Can be used more than once.</dd>
<dd> <code>--inline-source, -S</code> show method source code inline, rather than via a popup link.</dd>
<dd> <code>--line-numbers, -N</code> include line numbers in the source code</dd>
<dd> <code>--main, -m name</code> name will be the initial page displayed.</dd>
<dd> <code>--merge, -M</code> when creating ri output, merge processed classes into previously documented classes of the name name.</dd>
<dd> <code>--one-file, -1</code> put all the output into a single file.</dd>
<dd> <code>--op, -o dir</code> set the output directory.</dd>
<dd> <code>--opname, -n name</code> set the name of the output. Has no effect for HTML.</dd>
<dd> <code>--promiscuous, -p</code> When documenting a file that contains a module or class also defined in other files, show all stuff for that module/class in each files page. By default, only show stuff defined in that particular file.</dd>
<dd> <code>--quiet, -q</code> don&#8217;t show progress as we parse.</dd>
<dd> <code>--ri, -r</code> generate output for use by &#8216;ri.&#8217; The files are stored in the &#8216;.rdoc&#8217; directory under your home directory unless overridden by a subsequent &#8211;op parameter, so no special privileges are needed.</dd>
<dd> <code>--ri-site, -R</code> generate output for use by &#8216;ri.&#8217; The files are stored in a site-wide directory, making them accessible to others, so special privileges are needed.</dd>
<dd> <code>--ri-system, -Y</code> generate output for use by &#8216;ri.&#8217; The files are stored in a system-level directory, making them accessible to others, so special privileges are needed. This option is intended to be used during Ruby installations.</dd>
<dd> <code>--show-hash, -H</code> a name of the form #name in a comment is a possible hyperlink to an instance method name. When displayed, the &#8216;#&#8217; is removed unless this option is specified.</dd>
<dd> <code>--style, -s stylesheet-url</code> specifies the URL of a separate stylesheet.</dd>
<dd> <code>--tab-width, -w n</code> set the width of tab characters (default 8).</dd>
<dd> <code>--template, -T template-name</code> set the template used when generating output.</dd>
<dd> <code>--title, -t text</code> set text as the title for the output.</dd>
<dd> <code>--version, -v</code> display RDoc&#8217;s version.</dd>
<dd> <code>--webcvs, -W url</code> specify a URL for linking to a web frontend to CVS. If the URL contains a contain a &#8216;%s&#8217;, the filename will be appended to it. </dd>
</dl>
