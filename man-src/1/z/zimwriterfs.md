---
title: "zimwriterfs(1)"
name: "zimwriterfs"
section: "1"
letter: "z"
url: "/docs/linux/man/1-zimwriterfs/"
description: "zimwriterfs – creates ZIM files from a locally-stored directory"
---

<p>zimwriterfs – creates ZIM files from a locally-stored directory</p> <h2>SYNOPSIS</h2>
<pre><code>zimwriterfs [mandatory arguments] [optional arguments] HTML_DIRECTORY ZIM_FILE</code></pre><h2>DESCRIPTION</h2> <h3>Mandatory arguments:</h3>
<dl> 
<dt><b>-w</b>, <b>--welcome</b></dt> 
<dd>path of default/main HTML page. The path must be relative to HTML_DIRECTORY.</dd> 
<dt><b>-f</b>, <b>--favicon</b></dt> 
<dd>path of ZIM file favicon. The path must be relative to HTML_DIRECTORY and the image a 48x48 PNG.</dd> 
<dt><b>-l</b>, <b>--language</b></dt> 
<dd>language code of the content in ISO639-3</dd> 
<dt><b>-t</b>, <b>--title</b></dt> 
<dd>title of the ZIM file</dd> 
<dt><b>-d</b>, <b>--description</b></dt> 
<dd>short description of the content</dd> 
<dt><b>-c</b>, <b>--creator</b></dt> 
<dd>creator(s) of the content</dd> 
<dt><b>-p</b>, <b>--publisher</b></dt> 
<dd>creator of the ZIM file itself</dd> 
<dt>HTML_DIRECTORY</dt> 
<dd>is the path of the directory containing the HTML pages you want to put in the ZIM file,</dd> 
<dt>ZIM_FILE</dt> 
<dd>is the path of the ZIM file you want to obtain.</dd>
</dl> <h3>Optional arguments:</h3>
<dl> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>print processing details on STDOUT</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>print this help</dd> 
<dt><b>-m</b>, <b>--minChunkSize</b></dt> 
<dd>number of bytes per ZIM cluster (default: 2048)</dd> 
<dt><b>-x</b>, <b>--inflateHtml</b></dt> 
<dd>try to inflate HTML files before packing (*.html, *.htm, ...)</dd> 
<dt><b>-u</b>, <b>--uniqueNamespace</b></dt> 
<dd>put everything in the same namespace 'A'. Might be necessary to avoid problems with dynamic/javascript data loading.</dd> 
<dt><b>-r</b>, <b>--redirects</b></dt> 
<dd>path to the TSV file with the list of redirects (url, title, target_url tab separated).</dd>
</dl>
<p><b>-i</b>, <b>--withFullTextIndex</b> index the content and add it to the ZIM.</p>
<dl> 
<dt><b>-a</b>, <b>--tags</b></dt> 
<dd>tags - semicolon separated</dd> 
<dt><b>-n</b>, <b>--name</b></dt> 
<dd>custom (version independent) identifier for the content</dd>
</dl> <h2>EXAMPLE</h2>
<dl> 
<dt>zimwriterfs <b>--welcome</b>=<i>index</i>.html <b>--favicon</b>=<i>m</i>/favicon.png <b>--language</b>=<i>fra</i> <b>--title</b>=<i>foobar</i> <b>--description</b>=<i>mydescription</i> <b>--creator</b>=<i>Wikipedia</i> <b>--publisher</b>=<i>Kiwix</i> ./my_project_html_directory my_project.zim</dt> 

</dl> <h2>REPORTING BUGS</h2>
<dl> 
<dt>Report bugs to &lt;https://github.com/openzim/zimwriterfs&gt;.</dt> 

</dl>
