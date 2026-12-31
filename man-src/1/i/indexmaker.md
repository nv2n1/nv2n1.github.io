---

title: "indexmaker(1)"
name: "indexmaker"
section: "1"
letter: "i"
url: "/docs/linux/man/1-indexmaker/"
description: "indexmaker – Creates index files for mrtg web sites (mrtg-2.17.10)"
---

<p>indexmaker – Creates index files for mrtg web sites (mrtg-2.17.10)</p> <h2>SYNOPSIS</h2>
<pre><code>indexmaker [options] mrtg.cfg [other.cfg ...]</code></pre><h2>OPTIONS</h2>
<pre> --output=filename   set output filename (default: stdout)
 --filter title=~regexp  select targets by matching regexp against titles
 --filter pagetop=~regexp  select targets by matching regexp against pagetop
 --filter name=~regexp  select targets by matching regexp against name
 --addhead=text      insert this text between &lt;/TITLE&gt; and &lt;/HEAD&gt;
 --title=text        set title of generated index file
 --subtitle=text     add a subtitle to the generated index file
 --bodyopt=text      set body tag options
 --headlevel=number  use &lt;Hnumber&gt; at top of page (default: 1)
 --pagetop=text      insert this text between &lt;BODY&gt; and &lt;H1&gt;...&lt;/H1&gt;
 --pageend=text      insert this text after the main body
 --pagetopend=text   use this text for pagetop or pageend if undefined
 --nolegend          do not add the Mrtg legend at the end of the page
 --columns=number    show graphs in a table with x columns (default: 2)
 --perhost           show graphs of the same host on a row
 --compact           try to make a vertically more compact page
 --optlog            log the used command line in the page (default: log)
 --sort=title        sort graphs by title
 --sort=name         sort graphs by their name
 --sort=descr        sort graphs by their description
 --sort=original     leave as is (default)
 --enumerate         add a sequence number to the title of each graph
 --picfirst          place pictures before text (default: text first)
 --width=number      set width of graphs (default: not set)
 --height=number
 --sidebyside        place text / pictures side by side (default: above/below)
 --bold              use bold text (default: bold)
 --clicktext         make the text link to the inner page (like the image)
 --show=day          pick which graph to show in the index (default)
 --show=week
 --show=month
 --show=year
 --show=none
 --section=h1        h1 tag from pagetop as section heading (default)
 --section=title     title as section headings for graphs
 --section=name      graph name as section heading
 --section=descr     graph description as section heading
 --section=ifname    interface name (ifName) as section heading
 --section=portname  port name entry in pagetop as section heading
 --sectionhost       Try to prepend the host to the section heading if missing
 --rrdviewer=path    path to rrdviewer (default: /cgi-bin/14all.cgi)
 --icondir=path      path to icondir
 --prefix=path       path from the location of the index.html to the graphs
 --headeradd=string  add string to the html page header
 --autoprefix        try to set prefix automatically
 
 --&lt;opt&gt;-file=file   read string argument for option &lt;opt&gt; from file
</pre> <h2>DESCRIPTION</h2>
<p><b>Indexmaker</b> can create web pages which display the status of an array of mrtg interface status pages.</p>
<dl> 
<dt><b>--output</b> <i>filename</i></dt> 
<dd>set output filename (default: stdout)</dd> 
<dt><b>--filter</b> (<b>title</b>|<b>pagetop</b>|<b>name</b>)(<b>=~</b>|<b>!~</b>)<i>regexp</i></dt> 
<dd>Several filters may get set. Each filter can match against the contents of a specific section of the mrtg config file. <b>Name</b> refers to the bit in square brackets (option[name]: bla). <p>Depending on the match operator chosen (<b>=~</b> or <b>!~</b>) the match will be positive or negative.</p> <p>Note that some shells consider <b>!</b> a special character. It may be necessary to type <b>\!~</b> instead.</p> </dd> 
<dt><b>--title</b> <i>text</i></dt> 
<dd>Set title of generated index file (default: regexp)</dd> 
<dt><b>--bodyopt</b> <i>text</i></dt> 
<dd>The value of this argument gets appended to the &lt;BODY&gt; tag. This allows you to set document colors. By default this option is set to  <pre> bgcolor=&quot;#ffffff&quot; text=&quot;#000000&quot; link=&quot;#000000&quot; vlink=&quot;#000000&quot; alink=&quot;#000000&quot;
    </pre> </dd> 
<dt><b>--columns</b> <i>number</i></dt> 
<dd>Display graphs in a table with <i>number</i> columns (default: 2)</dd> 
<dt><b>--sort</b> <b>title</b>|<b>name</b>|<b>descr</b>|<b>original</b></dt> 
<dd>Sort the graphs in the page either by <b>title</b>, by <b>name</b>, by interface <b>descr</b>iption, or leave them as is.</dd> 
<dt><b>--enumerate</b></dt> 
<dd>Add a sequence number to the title of each graph</dd> 
<dt><b>--width</b> <i>number</i></dt> 
<dd>Set width of graphs</dd> 
<dt><b>--height</b> <i>number</i></dt> 
<dd>Set the height of the graphs</dd> 
<dt><b>--show</b> <b>day</b>|<b>week</b>|<b>month</b>|<b>year</b>|<b>none</b></dt> 
<dd>Select which graph to show in the index page. You can suppress images completely with <b>--show=none</b>.</dd> 
<dt><b>--section</b> <b>h1</b>|<b>title</b>|<b>name</b>|<b>description</b>|<b>portname</b></dt> 
<dd>Select what to use as the title for each graph in the page. <b>h1</b> is the H1 section from pagetop, <b>title</b> is the graph title, <b>name</b> is the bit in square brackets (option[name]: bla), and <b>descr</b> or <b>description</b> is the text from the Description field of the PageTop (the Cisco description text if it's available, otherwise just the interface description). <b>portname</b> is the &quot;Port Name:&quot; from pagetop.</dd> 
<dt><b>--sectionhost</b></dt> 
<dd>Extract the hostname from the target line (this does not work if the target is a mathematical expression). Prepend the hostname (and a colon) to the section if not already present.</dd> 
<dt><b>--rrdviewer</b> <i>path</i></dt> 
<dd>If you have set the <b>LogFormat: rrdtool</b> property in the mrtg.cfg file, the index will take this into account. The only thing you must tell it is the path to your grapher cgi. (default: /cgi-bin/14all.cgi)</dd> 
<dt><b>--prefix</b> <i>path</i></dt> 
<dd>By default we assume that the file generated by indexmaker is stored in <i>WorkDir</i>. If you want to store it somewhere else, specify how to reach <i>WorkDir</i> from the place where the Index is stored. Note that you have to use '/' as path separator as this will be used in urls. Speaking of which, you can even enter a whole url.</dd> 
<dt><b>--autoprefix</b> <i>path</i></dt> 
<dd>Requires --output. Try to generate the prefix automatically by comparison of the path to the output file set with --output and the Htmldir set in the configuration files. Particularly useful when multiple configuration files are specified, with different Htmldir settings.</dd> 
<dt><b>--optlog</b></dt> 
<dd>Default is logging in the generated page the command line, suppress with --nooptlog . Useful if the commandline contains a complex --pagetop=string which could confuse simple browsers.</dd> 
<dt><b>--someoption-file</b> <i>filename</i></dt> 
<dd>For any someoption which takes a <i>string</i> as parameter you can read the string from a file by adding &lt;-file&gt; to the option keyword. The whole content of the file will be read and used as the <i>string</i>. The file must exist.</dd>
</dl> <h2>AUTHOR</h2>
<p>Tobias Oetiker &lt;tobi@oetiker.ch&gt;</p> <h2>LICENSE</h2>
<p>GNU General Public License</p> <h2>COPYRIGHT</h2>
<p>2000-2001 Tobias Oetiker &lt;tobi@oetiker.ch&gt;</p>
