---
title: "docknot(1)"
name: "docknot"
section: "1"
letter: "d"
url: "/docs/linux/man/1-docknot/"
description: "docknot – Static web site and documentation generator"
---

<p>docknot – Static web site and documentation generator</p> <h2>SYNOPSIS</h2>
<p>docknot -h</p><p>docknot dist [-d distdir] [-m metadata] [-p pgp-key]</p><p>docknot generate [-m metadata] [-w width] template [output]</p><p>docknot generate-all [-m metadata] [-w width]</p><p>docknot release [-a archivedir] [-d distdir] [-m metadata]</p><p>docknot spin [-d] [-e pattern ...] [-s url] source output</p><p>docknot spin-rss [-b base] file</p><p>docknot spin-text [-lu] [-s url] [-t title] [source [output]]</p><p>docknot spin-thread [-f] [-s url] [source [output]]</p><p>docknot update [-m metadata] [-o output]</p><p>docknot update-spin [path]</p><h2>DESCRIPTION</h2>
<p><b>docknot</b> is a static web site generator with special support for managing the documentation and releases of software packages. Its actions are organized into subcommands. The supported subcommands are:</p>
<dl> 
<dt>dist</dt> 
<dd>Build, test, and generate a distribution tarball of the package in the current directory. The exact commands used is determined by the package metadata (see App::DocKnot::Config for format documentation). <p>After the distribution is built, it will be checked against the source tree and <b>docknot</b> will report an error and exit with a non-zero status if there are any expected files missing.</p> </dd> 
<dt>generate</dt> 
<dd>Use metadata files and templates to generate human-readable documentation files for a package. See App::DocKnot::Config for documentation on the metadata format, configuration files, and paths.</dd> 
<dt>generate-all</dt> 
<dd>Like &quot;generate&quot;, but generates all of the package documentation for which default output files are configured. This is a quick short-cut to generating all documentation that's shipped with the package.</dd> 
<dt>release</dt> 
<dd>Copy a distribution tarball into a release area, archiving old versions, and optionally updating configuration for &quot;spin&quot;.</dd> 
<dt>spin</dt> 
<dd>Spin a tree of files written in the macro language thread into an HTML web site. See App::DocKnot::Spin for documentation on the input format and details of the site generation.</dd> 
<dt>spin-rss</dt> 
<dd>Process a single <i>.rss</i> file with App::DocKnot::Spin::RSS (normally done as part of using &quot;spin&quot; to process a tree of files). See that module's documentation for more details.</dd> 
<dt>spin-text</dt> 
<dd>Convert a text file to HTML.</dd> 
<dt>spin-thread</dt> 
<dd>Like &quot;spin&quot;, but convert a single file written in thread to HTML.</dd> 
<dt>update</dt> 
<dd>Update the DocKnot package configuration from an older format.</dd> 
<dt>update-spin</dt> 
<dd>Update an input tree for &quot;spin&quot; to the latest expectations. This will, for example, convert old-style <i>*.rpod</i> pointer files to new-style <i>*.spin</i> pointer files.</dd>
</dl> <h2>OPTIONS</h2>
<p>Each <b>docknot</b> subcommand takes its own options. Many also read global configuration options from DocKnot's configuration. See &quot;Global Configuration&quot; in App::DocKnot::Config for more details.</p> <h3>Global Options</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print out usage information and exit.</dd>
</dl> <h3>dist</h3>
<dl> 
<dt><b>-d</b> <i>distdir</i>, <b>--distdir</b>=<i>distdir</i></dt> 
<dd>The directory into which to put the generated distribution tarball. This is also used as a working directory for a temporary copy of the package source. This should point to a trusted directory, not one where an attacker could have written files; see &quot;<b>make_distribution()</b>&quot; in App::DocKnot::Dist for more information. Default: The &quot;destdir&quot; option in the global DocKnot configuration file. This option is required if there is no configuration file or if this option is not set.</dd> 
<dt><b>-m</b> <i>metadata</i>, <b>--metadata</b>=<i>metadata</i></dt> 
<dd>The path to the metadata file for the package whose distribution tarball is being generated. Default: <i>docs/docknot.yaml</i> relative to the current directory (which is the recommended metadata path for a project).</dd> 
<dt><b>-p</b> <i>pgp-key</i>, <b>--pgp-key</b>=<i>pgp-key</i></dt> 
<dd>The name of the PGP key to use to sign the generated distribution tarballs. The key can be named in any way that the <b>-u</b> option of GnuPG understands. The generated signature will be armored and stored in a file named by appending &quot;.asc&quot; to the name of the tarball. Default: The &quot;pgp_key&quot; option in the global DocKnot configuration file.</dd>
</dl> <h3>generate</h3>
<dl> 
<dt><b>-m</b> <i>metadata</i>, <b>--metadata</b>=<i>metadata</i></dt> 
<dd>The path to the metadata file for the package whose documentation is being generated. Default: <i>docs/docknot.yaml</i> relative to the current directory (which is the recommended metadata path for a project).</dd> 
<dt><b>-w</b> <i>width</i>, <b>--width</b>=<i>width</i></dt> 
<dd>Column width at which the generated output is wrapped. Default: 74.</dd> 
<dt><i>template</i></dt> 
<dd>The template to use when generating the output file.</dd> 
<dt><i>output</i></dt> 
<dd>The path to the output file to generate. If this argument isn't given, the output file will be chosen based on the template as follows:  <pre>    readme     -&gt;  README
    readme-md  -&gt;  README.md
    </pre> <p>If the template isn't listed above, this argument is required.</p> </dd>
</dl> <h3>generate-all</h3>
<dl> 
<dt><b>-m</b> <i>metadata</i>, <b>--metadata</b>=<i>metadata</i></dt> 
<dd>The path to the metadata file for the package whose documentation is being generated. Default: <i>docs/docknot.yaml</i> relative to the current directory (which is the recommended metadata path for a project).</dd> 
<dt><b>-w</b> <i>width</i>, <b>--width</b>=<i>width</i></dt> 
<dd>Column width at which the generated output is wrapped. Default: 74.</dd>
</dl> <h3>release</h3>
<dl> 
<dt><b>-a</b> <i>archivedir</i>, <b>--archivedir</b>=<i>archivedir</i></dt> 
<dd>The release area into which to put the distribution tarball. The current distribution will be put in a subdirectory named after the &quot;distribution.section&quot; key in the package configuration. Older versions will be moved to the <i>ARCHIVE</i> subdirectory of <i>archivedir</i>. Default: The &quot;archivedir&quot; option in the global DocKnot configuration file. This option is required if there is no configuration file or if this option is not set.</dd> 
<dt><b>-d</b> <i>distdir</i>, <b>--distdir</b>=<i>distdir</i></dt> 
<dd>The directory from which to get the new distribution tarball, normally generated by &quot;dist&quot;. The latest version in this directory will be used. Default: The &quot;destdir&quot; option in the global DocKnot configuration file. This option is required if there is no configuration file or if this option is not set.</dd> 
<dt><b>-m</b> <i>metadata</i>, <b>--metadata</b>=<i>metadata</i></dt> 
<dd>The path to the metadata file for the package whose distribution tarball is being generated. Default: <i>docs/docknot.yaml</i> relative to the current directory (which is the recommended metadata path for a project).</dd>
</dl> <h3>spin</h3>
<dl> 
<dt><b>-d</b>, <b>--delete</b></dt> 
<dd>After populating the <i>output</i> tree with the results of converting or copying all the files in the <i>source</i> tree, delete all files and directories in the <i>output</i> tree that do not have a corresponding file in the <i>source</i> tree.</dd> 
<dt><b>-e</b> <i>pattern</i>, <b>--exclude</b>=<i>pattern</i></dt> 
<dd>Exclude files matching the given regular expression <i>pattern</i> from being converted. The pattern is matched only against the file name, not its full path. This flag may be given multiple times.</dd> 
<dt><b>-s</b> <i>url</i>, <b>--style-url</b>=<i>url</i></dt> 
<dd>The base URL for style sheets. All style sheets specified in &quot;\heading&quot; commands will be considered to be relative to this URL and this URL will be prepended to them. If this option is not given, the name of the style sheet will be used verbatim as its URL, except with &quot;.css&quot; appended. This will also be used as the base URL to style sheets for the output of <b>cl2xhtml</b>, <b>cvs2xhtml</b>, and <b>faq2html</b>.</dd> 
<dt><i>source</i></dt> 
<dd>The input tree of files to spin into a web site. This must be a directory.</dd> 
<dt><i>output</i></dt> 
<dd>The output location to write the generated web site. If this directory does not exist, it will be created. If it exists, it must be a directory.</dd>
</dl> <h3>spin-rss</h3>
<dl> 
<dt><b>-b</b> <i>base</i>, <b>--base</b>=<i>base</i></dt> 
<dd>By default, output files are relative to the current working directory. If this option is given, output files will be relative to <i>base</i> instead. Output files specified as absolute paths will not be affected.</dd> 
<dt><i>file</i></dt> 
<dd>The <i>.rss</i> file to process. See App::DocKnot::Spin::RSS for the details of the file format.</dd>
</dl> <h3>spin-text</h3>
<dl> 
<dt><b>-m</b>, <b>--modified</b></dt> 
<dd>Add a last modified subheading to the converted document based on the last modification timestamp of the source file. This is only done if no RCS/CVS Id string is found in the file. If there is one, it is used in preference. This option is ignored if the input is not a file.</dd> 
<dt><b>-s</b> <i>style</i>, <b>--style</b>=<i>style</i></dt> 
<dd>Use <i>style</i> as the URL of a style sheet for the generated web page. Unless this argument is given, no style sheet will be referred to in the generated web page.</dd> 
<dt><b>-t</b> <i>title</i>, <b>--title</b>=<i>title</i></dt> 
<dd>Use <i>title</i> as the page title rather than whatever may be determined from looking at the input file.</dd>
</dl> <h3>spin-thread</h3>
<dl> 
<dt><b>-s</b> <i>url</i>, <b>--style-url</b>=<i>url</i></dt> 
<dd>The base URL for style sheets. A style sheet specified in a &quot;\heading&quot; command will be considered to be relative to this URL and this URL will be prepended to it. If this option is not given, the name of the style sheet will be used verbatim as its URL, except with &quot;.css&quot; appended.</dd> 
<dt><i>source</i></dt> 
<dd>The input file. If not given, standard input will be used.</dd> 
<dt><i>output</i></dt> 
<dd>The output file. If not given, standard output will be used.</dd>
</dl> <h3>update</h3>
<dl> 
<dt><b>-m</b> <i>metadata</i>, <b>--metdata</b>=<i>metadata</i></dt> 
<dd>The path to the JSON metadata files for the package that should be converted to the new YAML format. This should be a directory containing all the package metadata files required by App::DocKnot. Default: <i>docs/metadata</i> relative to the current directory.</dd> 
<dt><b>-o</b> <i>output</i>, <b>--output</b>=<i>output</i></dt> 
<dd>The output file for the updated package configuration. Default: <i>docs/docknot.yaml</i> relative to the current directory (which is the recommended metadata path for a project).</dd>
</dl> <h3>update-spin</h3>
<dl> 
<dt><i>path</i></dt> 
<dd>The path to the spin input tree to update. If not given, defaults to the current directory.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>If <b>docknot</b> fails with errors, see the underlying module for that subcommand for information about what those errors might mean. Internally, it can also produce the following diagnostics:</p>
<dl> 
<dt>cannot write to %s: %s</dt> 
<dd>(F) The output file specified with <b>-o</b> could not be written to.</dd> 
<dt>missing required option %s</dt> 
<dd>(F) One of the required command-line options was not given.</dd> 
<dt>no subcommand given</dt> 
<dd>(F) No subcommand was given after <b>docknot</b> on the command line.</dd> 
<dt>unknown command %s</dt> 
<dd>(F) The given subcommand was not recognized.</dd>
</dl>
<p>In addition, other Getopt::Long error messages may result from invalid command-line options.</p> <h2>AUTHOR</h2>
<p>Russ Allbery &lt;rra@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2016, 2018-2022 Russ Allbery &lt;rra@cpan.org&gt;</p>
<p>Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the &quot;Software&quot;), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:</p>
<p>The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p> <h2>SEE ALSO</h2>
<p>App::DocKnot::Config, App::DocKnot::Dist, App::DocKnot::Generate, App::DocKnot::Spin, App::DocKnot::Spin::RSS, App::DocKnot::Spin::Thread, App::DocKnot::Update</p>
<p>This program is part of the App-DocKnot distribution. The current version of DocKnot is available from CPAN, or directly from its web site at &lt;https://www.eyrie.org/~eagle/software/docknot/&gt;.</p>
