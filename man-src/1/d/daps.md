---
title: "daps(1)"
name: "daps"
section: "1"
letter: "d"
url: "/docs/linux/man/1-daps/"
description: "daps – A complete environment to build HTML, PDF, ePUB and other formats from DocBook XML."
---

<p>daps – A complete environment to build HTML, PDF, ePUB and other formats from DocBook XML.</p> <h2>SYNOPSIS</h2>
<p>daps -d DC-file [GLOBAL OPTIONS] subcommand [COMMAND OPTIONS]</p><p>daps --main MAIN-file [GLOBAL OPTIONS] subcommand [COMMAND OPTIONS]</p><h2>DESCRIPTION</h2>
<p>DAPS contains a set of stylesheets, scripts and Makefiles that enable you to create HTML, PDF, ePUB and other formats from DocBook XML with a single command. It also contains tools to generate profiled source tarballs for distributing your XML sources for translation or review.</p>
<p>DAPS also includes tools that assist you when writing DocBook XML: linkchecker, validator, spellchecker, editor macros and stylesheets for converting DocBook XML.</p>
<p>Most of DAPS' functionality can be accessed with the command <b>daps</b>. Run <b>daps </b><b></b><b>help</b> to access the built-in tool documentation. If you want information about a specific command, you can run <b>daps </b><b></b><i>subcommand</i><b> </b><b></b><b>help</b></p> <h2>GLOBAL OPTIONS</h2>
<p><b>--adocattr=&quot;NAME=VALUE&quot;</b></p>
<p>Overwrite, define or delete an AsciiDoc document attribute. &gt;To overwrite an attribute already defined in the AsciiDoc document, use <i>NAME</i>=<i>VALUE</i>, or just <i>NAME</i> for attributes without a value. To delete a value set in the document use <i>NAME</i>!. To set a value that is not already set in the document, use <i>NAME</i>=<i>VALUE</i>@.</p><p>Default: unset.</p>
<p>This option can be specified multiple times. Only works with AsciiDoc sources and is ignored otherwise.</p> <p><b>--adocimgdir=</b><b></b><i>IMAGE_DIR</i></p>
<p>Specify a directory for the images used in the AsciiDoc sources. Must contain all images, subdirectories are ignored. Not required if the images reside in the directory structure required for DocBook projects (see DAPS manual).</p><p>Default: unset.</p>
<p>Only works with AsciiDoc sources and is ignored otherwise.</p> <p><b>--builddir=</b><b></b><i>BUILDDIR</i></p>
<p>Directory where every output DAPS generates will end up.</p><p>Default: <i>DOC DIR</i>/build/</p> <p><b>--color=(0|1)</b></p>
<p>By default errors, results, warnings and certain info messages are printed in color using bash color codes. Set to '0' to turn off colors.</p><p>Default: 1 (when the output does not go to a terminal, colored output will be disabled automatically).</p> <p><b>--commands</b></p>
<p>Show a list of available DAPS sub commands.</p>
<p><b>--debug</b></p>
<p>Print debugging messages. Alternatively see the --verbosity options for an output that is better readable.</p>
<p><b>--docconfig=</b><b></b><i>DC-FILE</i><b>, -d </b><b></b><i>DC-FILE</i></p>
<p>Path to doc config file to use. Mandatory unless there is only a single <i>DC-FILE</i> in the current directory or unless you have configured a default value (<b>DOCCONF_DEFAULT</b>) in ~/.config/daps/dapsrc.</p><p>Default: unset.</p>
<p>Note: Options <b>--docconfig</b> and <b>--main</b> exclude each other.</p> <p><b>--fb_styleroot=</b><b></b><i>PATH_TO_STYLESHEET</i></p>
<p>Fallback styleroot directories. Can only be used in conjunction with <b>--styleroot</b>. By default, the DocBook stylesheets are used as a fallback if custom styles for an output format are not present. With this option you can specify a list of alternative fallbacks (space separated absolute paths). The directories will be tested in the order specified, the first one that applies to the requested format, will be used. The original DocBook stylesheets will be used as a last resort. Useful if you have forks of your custom stylesheets.</p><p>Default: unset.</p> <p><b>--force</b></p>
<p>Force a rebuild of the document even when an up-to-date version exists.</p>
<p><b>--help, -h</b></p>
<p>Help</p>
<p><b>--jobs</b></p>
<p>Specify how many parallel jobs to use. Higher numbers will significantly increase the processing speed, but will also set your machine under heavy load, up to a point where it may become (temporarily) unresponsive.</p><p>Default: Use as many jobs as CPU cores are available.</p> <p><b>--main=</b><b></b><i>FILE</i><b>, -m </b><b></b><i>FILE</i></p>
<p>Path to the main file defining your document.</p><p>Note: Options <b>--main</b> and <b>--docconfig</b> exclude each other.</p> <p><b>--schema=</b><b></b><i>URN</i></p>
<p>URN to a DocBook 5 schema that is to be used for validation. Will be ignored when validating DocBook 4 documents. Note: To validate with a local schema, specify an absolute path with the file:// prefix (e.g. file:///foo/schema.rnc)</p>
<p><b>--styleroot=</b><b></b><i>PATH_TO_STYLESHEET</i></p>
<p>By default, DAPS uses the DocBook Stylesheets to create output. If you have your own set of stylesheets, specify the absolute path to the stylesheet directory here. The DocBook stylesheets will be used as a fallback in case styles are not defined for all output formats.</p>
<p><b>--verbosity=0, -v0</b></p>
<p>Verbosity Level 0 (print 1 line of results)</p>
<p><b>--verbosity=1, -v1, -v</b></p>
<p>Verbosity Level 1 (print intermediate results)</p>
<p><b>--verbosity=2, -v2, -vv</b></p>
<p>Verbosity Level 2 (print all files created)</p>
<p><b>--verbosity=3, -v3, -vvv</b></p>
<p>Verbosity Level 3 (print all commands, very verbose). Parallelization of jobs will be turned off, to increase the readability.</p>
<p><b>--version</b></p>
<p>Print the version number</p>
<p><b>--xsltprocessor=</b><b></b><i>PROCESSOR</i></p>
<p>Specify an XSLT processor that is used to transform the XML files. Currently supported are &quot;xsltproc&quot; and &quot;saxon&quot; (version 6).</p><p>Default: xsltproc</p> <h2>SUBCOMMANDS</h2>
<p><b>help</b></p>
<p>Print this help</p> <h3>Generate Documents</h3>
<p><b>epub</b></p>
<p>Generates an ePUB book</p>
<p><b>html</b></p>
<p>Generates an HTML book (chunked or single file HTML)</p>
<p><b>man</b></p>
<p>Generates a man page</p>
<p><b>mobi</b></p>
<p>Generates an Amazon Kindle eBook</p>
<p><b>pdf</b></p>
<p>Generates a PDF book (color, grayscale, printable)</p>
<p><b>text</b></p>
<p>Generates an ASCII book</p>
<p><b>webhelp</b></p>
<p>Generates an HTML book with collapsible TOC and search (experimental)</p> <h3>File Lists</h3>
<p><b>list-file</b></p>
<p>Lists the filename that contains the ID specified with the mandatory parameter <b>--rootid</b>.</p>
<p><b>list-srcfiles</b></p>
<p>List source files (XML sources, images, entity declarations, DC-file) used by the document reference by the DC-file</p>
<p><b>list-srcfiles-unused</b></p>
<p>List files from the xml/ and images/src/ directories not used by the document reference by the DC-file.</p>
<p><b>list-images-missing</b></p>
<p>List images referenced in the XML sources but missing in the images' source directory</p>
<p><b>list-images-multisrc</b></p>
<p>List images for which have the same basename (e.g. <i>foo.svg</i> and <i>foo.png</i>). Refer to the DAPS manual for more information.</p> <h3>Cleaning up</h3>
<p><b>clean</b></p>
<p>Remove all profiled sources and temporary files</p>
<p><b>clean-images</b></p>
<p>Remove all generated images</p>
<p><b>clean-package</b></p>
<p>Remove all generated package data for the given DC-file. Generated images and profiled sources will <i>not</i> be deleted.</p>
<p><b>clean-results</b></p>
<p>Remove all generated books, archives, and log files for the given DC-file. Generated images and profiled sources will <i>not</i> be deleted.</p>
<p><b>clean-all</b>, <b>real-clean</b></p>
<p>Remove everything generated by DAPS.</p> <h3>Packaging</h3>
<p><b>package-html</b></p>
<p>Provide an HTML tarball (chunked HTML or single HTML), desktop, document, and/or page files (for KDE and GNOME).</p>
<p><b>package-pdf</b></p>
<p>Provide a PDF, desktop, document, and/or page files (for KDE and GNOME)</p>
<p><b>package-src</b></p>
<p>Provide a TAR archive with profiled XML sources or AsciiDoc sources and graphics files.</p> <h3>Deploying</h3>
<p><b>locdrop</b></p>
<p>Provide everything that is needed to translate the sources.</p>
<p><b>unpack-locdrop</b></p>
<p>Unpack a localization drop packages source.</p><p>Not supported for AsciiDoc projects.</p> <h3>Other Commands</h3>
<p><b>getimages</b></p>
<p>List or display images from a profiled DocBook XML file.</p>
<p><b>linkcheck</b></p>
<p>Checks URLs within &lt;ulink&gt; and &lt;link&gt; tags.</p>
<p><b>optipng</b></p>
<p>Optimize (size) source PNGs.</p>
<p><b>profile</b></p>
<p>Profile XML sources.</p>
<p><b>spellcheck</b></p>
<p>Spellchecks the file specified with <b>--file</b> or the document specified by <b>--rootid</b>.</p>
<p><b>stylecheck</b></p>
<p>Performs a style check on the given DC-file or rootid.</p><p>Not supported for AsciiDoc projects.</p> <p><b>validate</b></p>
<p>Validate profiled XML sources. Automatically profiles the XML sources if needed.</p><p>Not supported for AsciiDoc projects.</p> <p><b>xmlformat</b></p>
<p>Prettify the XML source files using <b>daps-xmlformat</b>.</p><p>Not supported for AsciiDoc projects.</p> <h3>File and Directory Names</h3>
<p><b></b><i>target</i><b>-name</b></p>
<p>Print resulting file name for <i>target</i>. <i>target</i> may be one of pdf, epub, pdf, txt</p>
<p><b></b><i>target</i><b>-dir-name</b></p>
<p>Print resulting directory name for <i>target</i>. <i>target</i> may be html, man or webhelp</p> <h3>Debugging</h3>
<p><b>bigfile</b></p>
<p>Creates a single “big” XML file by resolving xi:includes. Useful for detecting validation errors that cannot be found otherwise.</p><p>Not supported for AsciiDoc projects.</p> <p><b>dapsenv</b></p>
<p>Print a list of the most important make variables and their value</p>
<p><b>images</b></p>
<p>Generates all images for the given DC-file or rootid</p>
<p><b>showvariable</b></p>
<p>Print value of a given make variable: daps showvariable VARIABLE=<i>VARIABLE_NAME</i></p> <h2>EXAMPLES</h2>
<p>Generate a single HTML page:</p>
<p><b>daps </b><b></b><b>-d DC-example html --single</b></p>
<p>Generate ePUB using custom stylesheets:</p>
<p><b>daps </b><b></b><b>-d DC-example --styleroot /usr/share/xml/docbook/stylesheets/daps2013 epub</b></p>
<p>Generate PDF for the print shop using the XEP formatter</p>
<p><b>daps </b><b></b><b>-d DC-example pdf --formmatter=xep --grayscale --cropmarks</b></p>
<p>Check links and show the result in a browser</p>
<p><b>daps </b><b></b><b>-d DC-example linkcheck --show</b></p> <h2>FILES</h2>
<p>/etc/daps/config</p>
<p>The system wide configuration file. See the file's inline documentation for detailed information.</p>
<p>~/.config/daps/dapsrc</p>
<p>The per user configuration file. See the inline documentation of /etc/daps/config for detailed information.</p> <h2>SEE ALSO</h2>
<p><b>https://opensuse.github.io/daps/</b></p>
<p>DAPS project homepage</p>
<p><b>DAPS Quick Start</b>[1]</p>
<p>Contains an overview of basic concepts and how to create your documents.</p>
<p><b>DAPS User Guide</b>[2]</p>
<p>Is intended for users who want to make efficient use of DocBook XML for editing and publishing their documentation. Key knowledge of XML and DocBook is expected, as well as key knowledge of using the Bash Shell (or command line interfaces in general).</p> <h2>AUTHORS</h2>
<p><b>Frank Sundermeyer</b> &lt;fsundermeyer@opensuse.org&gt;</p>
<p>Developer</p>
<p><b>Thomas Schraitle</b> &lt;toms@opensuse.org&gt;</p>
<p>Developer</p>
<p><b>Stefan Knorr</b></p>
<p>Developer</p>
<p><b>Berthold Gunreben</b></p>
<p>Previous Developer of susedoc</p>
<p><b>Jana Jaeger</b></p>
<p>Previous Developer of susedoc</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>DAPS Quick Start</dd>
</dl>
<p>https://opensuse.github.io/daps/doc/art.daps.quick.html</p>
<dl> 
<dt> 2.</dt> 
<dd>DAPS User Guide</dd>
</dl>
<p>https://opensuse.github.io/daps/doc/book.daps.user.html</p>
