---
title: "asciidoctor(1)"
name: "asciidoctor"
section: "1"
letter: "a"
url: "/docs/linux/man/1-asciidoctor/"
description: "asciidoctor – converts AsciiDoc source files to HTML, DocBook, and other formats"
---

<p>asciidoctor – converts AsciiDoc source files to HTML, DocBook, and other formats</p> <h2>SYNOPSIS</h2>
<pre><code>asciidoctor [OPTION]... FILE...</code></pre><h2>DESCRIPTION</h2>
<p>The asciidoctor(1) command converts the AsciiDoc source file(s) <i>FILE</i> to HTML5, DocBook 5, man(ual) page, and other custom output formats.</p>
<p>If <i>FILE</i> is <i>-</i> then the AsciiDoc source is read from standard input.</p> <h2>OPTIONS</h2> <h3>Security Settings</h3>
<p><b>-B, --base-dir</b>=<i>DIR</i></p>
<p>Base directory containing the document and resources. Defaults to the directory containing the source file or, if the source is read from a stream, the working directory. When combined with the safe mode setting, can be used to chroot the execution of the program.</p>
<p><b>-S, --safe-mode</b>=<i>SAFE_MODE</i></p>
<p>Set safe mode level: <i>unsafe</i>, <i>safe</i>, <i>server</i>, or <i>secure</i>. Disables potentially dangerous macros in source files, such as include::[]. If not set, the safe mode level defaults to <i>unsafe</i> when Asciidoctor is invoked using this script.</p>
<p><b>--safe</b></p>
<p>Set safe mode level to <i>safe</i>. Enables include directives, but prevents access to ancestor paths of source file. Provided for compatibility with the asciidoc command. If not set, the safe mode level defaults to <i>unsafe</i> when Asciidoctor is invoked using this script.</p> <h3>Document Settings</h3>
<p><b>-a, --attribute</b>=<i>ATTRIBUTE</i></p>
<p>Define, override, or unset a document attribute. Command-line attributes take precedence over attributes defined in the source file unless either the name or value ends in <i>@</i>. No substitutions are applied to the value.</p><p><i>ATTRIBUTE</i> is normally formatted as a key-value pair, in the form <i>NAME=VALUE</i>. Alternate forms are <i>NAME</i> (where the <i>VALUE</i> defaults to an empty string), <i>NAME!</i> (unsets the <i>NAME</i> attribute), and <i>NAME=VALUE@</i> (or <i>NAME@=VALUE</i>) (where <i>VALUE</i> does not override the <i>NAME</i> attribute if it’s already defined in the source document). A value containing spaces must be enclosed in quotes, in the form <i>NAME=&quot;VALUE WITH SPACES&quot;</i>.</p>
<p>This option may be specified more than once.</p> <p><b>-b, --backend</b>=<i>BACKEND</i></p>
<p>Backend output file format: <i>html5</i>, <i>docbook5</i>, and <i>manpage</i> are supported out of the box. You can also use the backend alias names <i>html</i> (aliased to <i>html5</i>) or <i>docbook</i> (aliased to <i>docbook5</i>). Other values can be passed, but if Asciidoctor cannot resolve the backend to a converter, it will fail. Defaults to <i>html5</i>.</p>
<p><b>-d, --doctype</b>=<i>DOCTYPE</i></p>
<p>Document type: <i>article</i>, <i>book</i>, <i>manpage</i>, or <i>inline</i>. Sets the root element when using the <i>docbook</i> backend and the style class on the HTML body element when using the <i>html</i> backend. The <i>book</i> document type allows multiple level-0 section titles in a single document. The <i>manpage</i> document type enables parsing of metadata necessary to produce a man page. The <i>inline</i> document type allows the content of a single paragraph to be formatted and returned without wrapping it in a containing element. Defaults to <i>article</i>.</p> <h3>Document Conversion</h3>
<p><b>-D, --destination-dir</b>=<i>DIR</i></p>
<p>Destination output directory. Defaults to the directory containing the source file or, if the source is read from a stream, the working directory. If specified, the directory is resolved relative to the working directory.</p>
<p><b>-E, --template-engine</b>=<i>NAME</i></p>
<p>Template engine to use for the custom converter templates. The gem with the same name as the engine will be loaded automatically. This name is also used to build the full path to the custom converter templates. If a template engine is not specified, it will be auto-detected based on the file extension of the custom converter templates found.</p>
<p><b>-e, --embedded</b></p>
<p>Output an embeddable document, which excludes the header, the footer, and everything outside the body of the document. This option is useful for producing documents that can be inserted into an external template.</p>
<p><b>-I, --load-path</b>=<i>DIRECTORY</i></p>
<p>Add the specified directory to the load path, so that <i>-r</i> can load extensions from outside the default Ruby load path. This option may be specified more than once.</p>
<p><b>-n, --section-numbers</b></p>
<p>Auto-number section titles. Synonym for <b>--attribute sectnums</b>.</p>
<p><b>-o, --out-file</b>=<i>OUT_FILE</i></p>
<p>Write output to file <i>OUT_FILE</i>. Defaults to the base name of the input file suffixed with <i>backend</i> extension. The file is resolved relative to the working directory. If the input is read from standard input or a named pipe (fifo), then the output file defaults to stdout. If <i>OUT_FILE</i> is <i>-</i>, then the output file is written to standard output.</p>
<p><b>-R, --source-dir</b>=<i>DIR</i></p>
<p>Source directory. Currently only used if the destination directory is also specified. Used to preserve the directory structure of files converted within this directory in the destination directory. If specified, the directory is resolved relative to the working directory.</p>
<p><b>-r, --require</b>=<i>LIBRARY</i></p>
<p>Require the specified library before executing the processor, using the standard Ruby require. This option may be specified more than once.</p>
<p><b>-s, --no-header-footer</b></p>
<p>Output an embeddable document, which excludes the header, the footer, and everything outside the body of the document. This option is useful for producing documents that can be inserted into an external template.</p>
<p><b>-T, --template-dir</b>=<i>DIR</i></p>
<p>A directory containing custom converter templates that override one or more templates from the built-in set. (requires <i>tilt</i> gem)</p><p>If there is a subfolder that matches the engine name (if specified), that folder is appended to the template directory path. Similarly, if there is a subfolder in the resulting template directory that matches the name of the backend, that folder is appended to the template directory path.</p>
<p>This option may be specified more than once. Matching templates found in subsequent directories override ones previously discovered.</p> <h3>Processing Information</h3>
<p><b>--failure-level</b>=<i>LEVEL</i></p>
<p>Set the minimum logging level (default: FATAL) that yields a non-zero exit code (i.e., failure). If this option is not set, the program exits with a zero exit code even if warnings or errors have been logged.</p>
<p><b>-q, --quiet</b></p>
<p>Silence application log messages and script warnings.</p>
<p><b>--trace</b></p>
<p>Include backtrace information when reporting errors.</p>
<p><b>-v, --verbose</b></p>
<p>Sets log level to DEBUG so application messages logged at INFO or DEBUG level are printed to stderr.</p>
<p><b>-w, --warnings</b></p>
<p>Turn on script warnings (applies to executed code).</p>
<p><b>-t, --timings</b></p>
<p>Print timings report to stderr (time to read, parse, and convert).</p> <h3>Program Information</h3>
<p><b>-h, --help</b> [<i>TOPIC</i>]</p>
<p>Print a help message. Show the command usage if <i>TOPIC</i> is not specified or recognized. Dump the Asciidoctor man page (in troff/groff format) if <i>TOPIC</i> is <i>manpage</i>. Print an AsciiDoc syntax crib sheet (in AsciiDoc) if <i>TOPIC</i> is <i>syntax</i>.</p>
<p><b>-V, --version</b></p>
<p>Print program version number.</p><p><b>-v</b> can also be used if no source files are specified.</p> <h2>ENVIRONMENT</h2>
<p><b>Asciidoctor</b> honors the <b>SOURCE_DATE_EPOCH</b> environment variable. If this variable is assigned an integer value, that value is used as the epoch of all input documents and as the local date and time. See <i></i> &lt;https://reproducible-builds.org/specs/source-date-epoch/&gt; for more information about this environment variable.</p> <h2>EXIT STATUS</h2>
<p><b>0</b></p>
<p>Success.</p>
<p><b>1</b></p>
<p>Failure (syntax or usage error; configuration error; document processing failure; unexpected error).</p> <h2>BUGS</h2>
<p>Refer to the <b>Asciidoctor</b> issue tracker at <i></i> &lt;https://github.com/asciidoctor/asciidoctor/issues?q=is%3Aopen&gt;.</p> <h2>AUTHORS</h2>
<p><b>Asciidoctor</b> is led and maintained by Dan Allen and Sarah White and has received contributions from many individuals in the Asciidoctor community. The project was started in 2012 by Ryan Waldron based on a prototype written by Nick Hengeveld for the Git website. Jason Porter wrote the first implementation of the CLI interface provided by this command.</p>
<p><b>AsciiDoc.py</b> was created by Stuart Rackham and has received contributions from many individuals in the AsciiDoc.py community.</p> <h2>RESOURCES</h2>
<p><b>Project website:</b> <i></i> &lt;https://asciidoctor.org&gt;</p>
<p><b>Project documentation:</b> <i></i> &lt;https://docs.asciidoctor.org&gt;</p>
<p><b>Community chat:</b> <i></i> &lt;https://chat.asciidoctor.org&gt;</p>
<p><b>Source repository:</b> <i></i> &lt;https://github.com/asciidoctor/asciidoctor&gt;</p>
<p><b>Mailing list archive:</b> <i></i> &lt;https://discuss.asciidoctor.org&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2012-present Dan Allen, Sarah White, Ryan Waldron, and the individual contributors to Asciidoctor. Use of this software is granted under the terms of the MIT License.</p>
