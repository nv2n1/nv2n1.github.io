---

title: "xmlto(1)"
name: "xmlto"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xmlto/"
description: "xmlto – apply an XSL stylesheet to an XML document"
---

<p>xmlto – apply an XSL stylesheet to an XML document</p> <h2>SYNOPSIS</h2>
<p>xmlto [-o output_dir] [-x custom_xsl] [-m xsl_fragment] [-v] [-p postprocessor_opts] [--extensions] [--searchpath path] [--skip-validation] [--stringparam paramname=paramvalue] [--noclean] [--noautosize] [--noextensions] [--profile] [--with-fop] [--with-dblatex] {format} {file}</p><p>xmlto {[--help] | [--version]}</p><h2>DESCRIPTION</h2>
<p>The purpose of <b>xmlto</b> is to convert an XML <i>file</i> to the desired <i>format</i> using whatever means necessary. This may involve two steps:</p>

<p>1.The application of an appropriate XSL stylesheet using an XSL-T processor.</p>

<p>2.Further processing with other tools. This step may not be necessary.</p>
<p>To decide which stylesheet to use and what, if any, needs to be done to post-process the output, <b>xmlto</b> makes use of format scripts, which are simple shell scripts that <b>xmlto</b> calls during the conversion.</p>
<p>The appropriate format script is selected based on the type of XML file and the desired output format. <b>xmlto</b> comes with some format scripts for converting DocBook XML files to a variety of formats. You may specify your own format script by using an absolute filename for <i>format</i> on the command line.</p>
<p>Firstly, if <b>xmlto</b> has not been told explicitly which stylesheet to use (with the <b>-x</b> option), the format script will be called with <b>$1</b> set to stylesheet. The environment variable <b>XSLT_PROCESSOR</b> contains the base name of the executable that will be used to perform the XSL-T transformation (for example xsltproc). The format script should write the name of the stylesheet to use to standard output and exit successfully, or exit with a non-zero return code if there is no appropriate stylesheet to use (for example, if the only available stylesheet is known not to work with the XSL-T processor that will be used). If nothing is written to standard output but the script exits successfully, no XSL-T transformation will be performed.</p>
<p>Secondly, after an XSL-T processor has been run using the stylesheet, the format script will be called again, this time with <b>$1</b> set to post-process. The format script should perform any necessary steps to translate the XSL-T processed output into the desired output format, including copying the output to the desired output directory. For post-processing, the format script is run in a temporary directory containing just the processed output (whose name is stored in <b>XSLT_PROCESSED</b> and whose basename is that of the original XML file with any filename extension replaced with .proc). <b>INPUT_FILE</b> is set to the name of the original XML file, <b>OUTPUT_DIR</b> is set to the name of the directory that the output (and only the output) must end up in, and <b>SEARCHPATH</b> is set to a colon-separate list of fallback directories in which to look for input (for images, for example). If this step is unsuccessful the format script should exit with a non-zero return code.</p> <h2>OPTIONS</h2>
<p><b>-v</b></p>
<p>Be verbose (<b>-vv</b> for very verbose).</p>
<p><b>-x</b> <i>stylesheet</i></p>
<p>Use <i>stylesheet</i> instead of asking the format script to choose one.</p>
<p><b>-m</b> <i>fragment</i></p>
<p>Use the provided XSL <i>fragment</i> to modify the stylesheet.</p>
<p><b>-o</b> <i>directory</i></p>
<p>Put output in the specified <i>directory</i> instead of the current working directory.</p>
<p><b>-p</b> <i>postprocessor_opts</i></p>
<p>Pass <i>postprocessor_opts</i> to processing stages after stylesheet application (e.g. lynx or links when going through HTML to text, or xmltex when going from through TeX to DVI). If <b>-p</b> is specified a second time, the options specified will be passed to second-stage postprocessing; presently this is only applicable when going through xmltex and dvips to PostScript.</p>
<p><b>--extensions</b></p>
<p>Turn on stylesheet extensions for the tool chain in use (<i>use.extensions</i> is turned on). The variables turned on are the ones used by Norman Walsh's DocBook XSL stylesheets.</p>
<p><b>--searchpath</b> <i>path</i></p>
<p>Add the colon-separated list of directories in <i>path</i> as fallback directories for including input.</p>
<p><b>--skip-validation</b></p>
<p>Skip the validation step that is normally performed.</p>
<p><b>--stringparam</b> <i>paramname</i>=<i>paramvalue</i></p>
<p>Pass a named parameter <i>paramname</i> with value <i>paramvalue</i> to stylesheet from the command line.</p>
<p><b>--noclean</b></p>
<p>Temporary files are not deleted(their names are shown and kept in tmp directory). It could help with analyzing problems.</p>
<p><b>--noautosize</b></p>
<p>By default, some XSL variables are overridden by autodetection (<i>page.width</i> and <i>page.height</i> for paperconf (libpaper) use, <i>paper.type</i> for locale-based (<b>LC_PAPER</b>) selection). With this option, <b>xmlto</b> doesn’t use this autodetection and user is able to modify defaults himself (either via default param.xsl modification or by user-defined XSL fragment).</p>
<p><b>--noextensions</b></p>
<p>By default, <b>xmlto</b> enables XSL params <i>passivetex.extensions</i> for passivetex backend and <i>fop.extensions</i> and <i>fop1.extensions</i> for fop backend. This usually produces better results. If you for some reason don't want to use these parameters, just disable them using this option.</p>
<p><b>--profile</b></p>
<p>Pre-process the XML document with the profiling stylesheet.</p>
<p><b>--with-fop</b></p>
<p>Use fop for formatting. It is an experimental option, expects fop in specific location(detected at configured time), could be changed manually in <b>xmlto</b> script by modification of <i>FOP_PATH</i></p>
<p><b>--with-dblatex</b></p>
<p>Use dblatex for formatting. It is an experimental option, expects dblatex in specific location(detected at configured time), could be changed manually in <b>xmlto</b> script by modification of <i>DBLATEX_PATH</i></p>
<p><b>--help</b></p>
<p>Display a short usage message. It will describe xmlto's options, and the available output formats.</p>
<p><b>--version</b></p>
<p>Display the version number of xmlto.</p> <h2>ENVIRONMENT</h2>
<p><b>XSLT_PROCESSOR</b></p>
<p>Base name of the executable that will be used to perform the XSL-T transformation (default: <b><a href="/docs/linux/man/1-xsltproc/">xsltproc</a></b>(1)).</p>
<p><b>TMPDIR</b></p>
<p>Directory, where to create temporary stylesheets (default: /tmp).</p> <h2>DIAGNOSTICS</h2>
<p><b>0</b></p>
<p>Everything went fine. This is the expected exit code.</p>
<p><b>1</b></p>
<p><b>xmlto</b> was called with insufficient arguments.</p>
<p><b>2</b></p>
<p><b><a href="/docs/linux/man/1-mktemp/">mktemp</a></b>(1) failed to create a file/directory. Make sure /tmp or <b>TMPDIR</b> is writable.</p>
<p><b>3</b></p>
<p><b>xmlto</b> failed to find some binary on configured location. Make sure that all required packages are installed and paths in xmlto script are set properly.</p>
<p><b>10+(Validation non-zero error code)</b></p>
<p><b>xmlto</b> tried to validate a xml document, but validation failed. For better diagnostic, validation output and xmllint exit code is provided. Consider either fixing your document or using <b>--skip-validation</b>.</p> <h2>EXAMPLES</h2>
<p>To convert a DocBook XML document to PDF, use:</p>
 <pre><b>xmlto pdf mydoc.xml</b></pre> <p>To convert a DocBook XML document to HTML and store the resulting HTML files in a separate directory use:</p>
 <pre><b>xmlto -o html-dir html mydoc.xml</b></pre> <p>To convert a DocBook XML document to a single HTML file use:</p>
 <pre><b>xmlto html-nochunks mydoc.xml</b></pre> <p>To modify the output using an XSL fragment use:</p>
 <pre><b>xmlto -m ulink.xsl pdf mydoc.xml</b></pre> <p>To specify which stylesheet to use (overriding the one that the format script would choose) use:</p>
 <pre><b>xmlto -x mystylesheet.xsl pdf mydoc.xml</b></pre> <h2>AUTHORS</h2>
<p><b>Tim Waugh</b> &lt;twaugh@redhat.com&gt;</p>
<p>Original author, maintainer until 0.0.18</p>
<p><b>Ondřej Vaík</b> &lt;ovasik@redhat.com&gt;</p>
<p>Maintainer since 0.0.19</p>
