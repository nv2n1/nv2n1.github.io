---

title: "rdoc(1)"
name: "rdoc"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rdoc/"
description: "rdoc3.3 – Generate documentation from Ruby script files"
---

<p>rdoc3.3 – Generate documentation from Ruby script files</p> <h2>SYNOPSIS</h2>
<pre><code>rdoc3.3 [options] [names...]</code></pre><h2>DESCRIPTION</h2>
<p>Files are parsed, and the information they contain collected, before any output is produced. This allows cross references between all files to be resolved. If a name is a directory, it is traversed. If no names are specified, all Ruby files in the current directory (and subdirectories) are processed.</p>
<p>Available output formatters: chm, html, ri, xml</p>
<p>For information on where the output goes, use:</p>
<pre>    rdoc --help-output</pre> <h2>OPTIONS</h2>
<dl> 
<dt> <br/> <b>--accessor, -A accessorname[,..]</b></dt> 
<dd>comma separated list of additional class methods that should be treated like 'attr_reader' and friends. Option may be repeated. Each accessorname may have '=text' appended, in which case that text appears where the r/w/rw appears for normal accessors.</dd> 
<dt> <br/> <b>--all, -a</b></dt> 
<dd>include all methods (not just public) in the output.</dd> 
<dt> <br/> <b>--charset, -c charset</b></dt> 
<dd>specifies HTML character-set</dd> 
<dt> <br/> <b>--debug, -D</b></dt> 
<dd>displays lots on internal stuff</dd> 
<dt> <br/> <b>--diagram, -d</b></dt> 
<dd>generate diagrams showing modules and classes. You need dot V1.8.6 or later to use the --diagram option correctly. Dot is available from &lt;URL:http://www.research.att.com/sw/tools/graphviz/&gt;.</dd> 
<dt> <br/> <b>--exclude, -x pattern</b></dt> 
<dd>do not process files or directories matching pattern. Files given explicitly on the command line will never be excluded.</dd> 
<dt> <br/> <b>--extension, -E new = old</b></dt> 
<dd>treat files ending with .new as if they ended with .old. Using '-E cgi=rb' will cause xxx.cgi to be parsed as a Ruby file</dd> 
<dt> <br/> <b>--fileboxes, -F</b></dt> 
<dd>classes are put in boxes which represents files, where these classes reside. Classes shared between more than one file are shown with list of files that sharing them. Silently discarded if --diagram is not given Experimental.</dd> 
<dt> <br/> <b>--fmt, -f formatname</b></dt> 
<dd>set the output formatter (see below).</dd> 
<dt> <br/> <b>--help, -h</b></dt> 
<dd>print usage.</dd> 
<dt> <br/> <b>--help-output, -O</b></dt> 
<dd>explain the various output options.</dd> 
<dt> <br/> <b>--image-format, -I gif|png|jpg|jpeg</b></dt> 
<dd>sets output image format for diagrams. Can be png, gif, jpeg, jpg. If this option is omitted, png is used. Requires --diagram.</dd> 
<dt> <br/> <b>--include, -i dir[,dir...]</b></dt> 
<dd>set (or add to) the list of directories to be searched when satisfying :include: requests. Can be used more than once.</dd> 
<dt> <br/> <b>--inline-source, -S</b></dt> 
<dd>show method source code inline, rather than via a popup link.</dd> 
<dt> <br/> <b>--line-numbers, -N</b></dt> 
<dd>include line numbers in the source code</dd> 
<dt> <br/> <b>--main, -m name</b></dt> 
<dd>name will be the initial page displayed.</dd> 
<dt> <br/> <b>--merge, -M</b></dt> 
<dd>when creating ri output, merge processed classes into previously documented classes of the name name.</dd> 
<dt> <br/> <b>--one-file, -1</b></dt> 
<dd>put all the output into a single file.</dd> 
<dt> <br/> <b>--op, -o dir</b></dt> 
<dd>set the output directory.</dd> 
<dt> <br/> <b>--opname, -n name</b></dt> 
<dd>set the name of the output. Has no effect for HTML.</dd> 
<dt> <br/> <b>--promiscuous, -p</b></dt> 
<dd>When documenting a file that contains a module or class also defined in other files, show all stuff for that module/class in each files page. By default, only show stuff defined in that particular file.</dd> 
<dt> <br/> <b>--quiet, -q</b></dt> 
<dd>don't show progress as we parse.</dd> 
<dt> <br/> <b>--ri, -r</b></dt> 
<dd>generate output for use by 'ri.' The files are stored in the '.rdoc' directory under your home directory unless overridden by a subsequent --op parameter, so no special privileges are needed.</dd> 
<dt> <br/> <b>--ri-site, -R</b></dt> 
<dd>generate output for use by 'ri.' The files are stored in a site-wide directory, making them accessible to others, so special privileges are needed.</dd> 
<dt> <br/> <b>--ri-system, -Y</b></dt> 
<dd>generate output for use by 'ri.' The files are stored in a system-level directory, making them accessible to others, so special privileges are needed. This option is intended to be used during Ruby installations.</dd> 
<dt> <br/> <b>--show-hash, -H</b></dt> 
<dd>a name of the form #name in a comment is a possible hyperlink to an instance method name. When displayed, the '#' is removed unless this option is specified.</dd> 
<dt> <br/> <b>--style, -s stylesheet-url</b></dt> 
<dd>specifies the URL of a separate stylesheet.</dd> 
<dt> <br/> <b>--tab-width, -w n</b></dt> 
<dd>set the width of tab characters (default 8).</dd> 
<dt> <br/> <b>--template, -T template-name</b></dt> 
<dd>set the template used when generating output.</dd> 
<dt> <br/> <b>--title, -t text</b></dt> 
<dd>set text as the title for the output.</dd> 
<dt> <br/> <b>--version, -v</b></dt> 
<dd>display RDoc's version.</dd> 
<dt> <br/> <b>--webcvs, -W url</b></dt> 
<dd>specify a URL for linking to a web frontend to CVS. If the URL contains a contain a '%s', the filename will be appended to it.  </dd>
</dl>
