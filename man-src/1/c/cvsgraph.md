---

title: "cvsgraph(1)"
name: "cvsgraph"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cvsgraph/"
description: "cvsgraph – A CVS/RCS repository grapher"
---

<p>cvsgraph – A CVS/RCS repository grapher</p> <h2>SYNOPSIS</h2>
<pre><code>cvsgraph [options] [file]</code></pre><h2>DESCRIPTION</h2>
<p><b>CvsGraph</b> generates images and image maps from CVS/RCS repository files.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-b</b></dt> 
<dd>Deprecated, use -O'branch_dupbox=-1' for same functionality.</dd> 
<dt><b>-c</b> <i>file</i></dt> 
<dd>Read alternate config from <i>file</i>.</dd> 
<dt><b>-d</b> <i>level</i></dt> 
<dd>Enable debug mode at <i>level</i>. The amount of information is determined by a bitwise or of the following: 1=config lexer, 2=config parser, 4=rcsfile lexer, 8=rcsfile parser, 16=rcsfile structure. The <i>level</i> argument may be in decimal, octal or hexadecimal format.</dd> 
<dt><b>-h</b></dt> 
<dd>A brief description of possible options.</dd> 
<dt><b>-i</b></dt> 
<dd>Generate an image map instead of an image.</dd> 
<dt><b>-I</b> <i>file</i></dt> 
<dd>Also write an image map to <i>file</i>. This can be useful if you want to generate both image and image map simultaneously. This halves the total time spent on accessing the repository file because it is parsed only once. <br/> However, keeping track of auto-generated files can be a bit of a hack if used in HTTP requests (unless you pass both image and HTML file in one HTTP stream). <br/> Note 1: most time is used for the image-drawing routines (actually libgd), so you might want to think twice in CGI apps. <br/> Note 2: you can still use '<b>-o</b>' to specify an output file for the image. And, if you also specify '<b>-i</b>', then you'll get two image maps, for whatever purpose that might be.</dd> 
<dt><b>-k</b></dt> 
<dd>Deprecated, use -O'auto_stretch=-1' for same functionality. <br/> This function is <b>not</b> stable.</dd> 
<dt><b>-M</b> <i>name</i></dt> 
<dd>Deprecated, use -O'map_name=&quot;AMapName&quot;' for same functionality.</dd> 
<dt><b>-m</b> <i>mod</i></dt> 
<dd>Use <i>mod</i> as the CVS module. This option overrides <b>cvsmodule</b> in the configuration file.</dd> 
<dt><b>-O</b> <i>cfg_option=value[;opt=val[...]]</i></dt> 
<dd>Set <i>cfg_option</i> to <i>value</i>. Multiple <b>-O</b> are allowed as well as multiple options can be set simultaneously by separating them with ';'. See <b><a href="/docs/linux/man/5-cvsgraph-conf/">cvsgraph.conf</a>(5)</b> for a detailed list of options. See also <b>CONFIGURATION</b> below.</dd> 
<dt><b>-o</b> <i>file</i></dt> 
<dd>Output to <i>file</i>. Otherwise, output is written to standard output.</dd> 
<dt><b>-q</b></dt> 
<dd>Be quiet (i.e. no warnings)</dd> 
<dt><b>-r</b> <i>path</i></dt> 
<dd>Use <i>path</i> as the CVS root. This option overrides <b>cvsroot</b> in the configuration file.</dd> 
<dt><b>-s</b></dt> 
<dd>Deprecated, use -O'strip_untagged=-1' for same functionality.</dd> 
<dt><b>-S</b></dt> 
<dd>Deprecated, use -O'strip_first_rev=-1' for same functionality.</dd> 
<dt><b>-u</b></dt> 
<dd>Deprecated, use -O'upside_down=-1' for same functionality.</dd> 
<dt><b>-V</b></dt> 
<dd>Print version and exit.</dd> 
<dt><b>-x</b> <i>{3,4,x}</i></dt> 
<dd>Set the HTML level of compliance for image maps. Use <i>3</i> for HTML 3.x, <i>4</i> for HTML 4.x and <i>x</i> for XHTML. Default is HTML 3.x compatibility.</dd> 
<dt><b>-[0-9]</b> <i>txt</i></dt> 
<dd>Use <i>txt</i> for expansion</dd>
</dl> <h2>CONFIGURATION</h2>
<p><b>CvsGraph</b> starts with reading a configuration file. If the '<b>-c</b>' option is given on the command line, then it is read. Otherwise, <b>cvsgraph</b> first looks for a configuration file in the current directory using <i>./cvsgraph.conf</i> and, if not found, tries to open <i>/etc/cvsgraph/cvsgraph.conf</i>. Defaults and command line overrides will be used if no configuration file can be opened. The format of the configuration file is described in <b><a href="/docs/linux/man/5-cvsgraph-conf/">cvsgraph.conf</a>(5)</b>. Configuration parameters entered on the command line have always precedence over the configuration file. Configuration options are processed in the following order: <br/> - configuration file <br/> - '<b>-O</b>' command line options <br/> - other command line overrides (<b>-bkMmrSsu</b>) <br/> If you do not want to process any configuration file, then you can set option ´<b>-c /dev/null</b>', which will read an empty configuration file.</p>
<p>The location of a repository file is determined by the configuration parameters <b>cvsroot</b> and <b>cvsmodule</b> and the respective command line options '<b>-r</b>' and '<b>-m</b>'. The <b>cvsroot</b>, <b>cvsmodule</b> and <i>file</i> are concatenated with separating '/' path-separators forming the final location: <br/> &lt;cvsroot&gt;/&lt;cvsmodule&gt;/<i>file</i> <br/> No path-separator is appended if <b>cvsroot</b> and <b>cvsmodule</b> are empty strings. An error message is issued if the resulting path cannot be opened. Note that <b>cvsgraph</b> does not attempt to check any validity of the path components. This enables a user to open any file on the file-system by setting <b>cvsroot</b> and <b>cvsmodule</b> to empty strings. <br/> For example, <i>cvsgraph -r '' -m '' ../myfile,v</i> would try to open the file <i>../myfile,v</i>. Note that a variety of possibilities yield the same file and all have their advantages and drawbacks, which are mostly related to the possible use of the parameters in text expansions.</p>
<p>If no <i>file</i> is given on the command line, then input is read from standard input. This can make expansion strings somewhat strange looking, but they are composed with the information available. If no input file was given, then the input filename for expansion is set to <b>&lt;stdin&gt;</b>.</p>
 <h2>OUTPUT</h2>
<p>The output generated by <b>cvsgraph</b> can be either an image (default) or and HTML image map ('<b>-i</b>' and '<b>-I</b>' options). <br/> Images can have several formats, depending on the capabilities of the gd library on which the drawing is built. The configuration allows for GIF, PNG or JPEG type images. Some recent versions of gd do no longer support GIF and PNG will be used instead. GIF support in gd was added again after the lzw patent expired. <br/> Generation of image maps conforms to the HTML standard and maps rectangular regions of the image where revisions and branches are drawn. Additionally, an extra rectangular region is generated between revisions to support diff generation.</p> <h2>FILES</h2>
<dl> 
<dt><i>/etc/cvsgraph/cvsgraph.conf</i></dt> 
<dd>Configuration file read for default layout parameters.</dd>
</dl> <h2>AUTHOR</h2>
<p><b>CvsGraph</b> is written and maintained by B. Stultiens. <br/> Send comments and bug reports to <i>cvsgraph@akhphd.au.dk</i> (read the mailnote in the README file first) and visit the homepage at: <br/> <i>http://www.akhphd.au.dk/~bertho/cvsgraph/</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-cvsgraph-conf/">cvsgraph.conf</a>(5)</b></p>
