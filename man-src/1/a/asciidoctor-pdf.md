---
title: "asciidoctor-pdf(1)"
name: "asciidoctor-pdf"
section: "1"
letter: "a"
url: "/docs/linux/man/1-asciidoctor-pdf/"
description: "asciidoctor-pdf – converts AsciiDoc source files to PDF format"
---

<p>asciidoctor-pdf – converts AsciiDoc source files to PDF format</p> <h2>SYNOPSIS</h2>
<pre><code>asciidoctor-pdf [OPTION]... FILE...</code></pre><h2>DESCRIPTION</h2>
<p>The asciidoctor-pdf(1) command converts the AsciiDoc source file(s) <i>FILE</i> to PDF format.</p>
<p>If <i>FILE</i> is <i>-</i> then the AsciiDoc source is read from standard input.</p> <h2>OPTIONS</h2> <h3>Security Settings</h3>
<p><b>-B, --base-dir</b>=<i>DIR</i></p>
<p>Base directory containing the document and resources. Defaults to the directory containing the source file, or the working directory if the source is read from a stream. When combined with the safe mode setting, can be used to chroot the execution of the program.</p>
<p><b>-S, --safe-mode</b>=<i>SAFE_MODE</i></p>
<p>Set safe mode level: <i>unsafe</i>, <i>safe</i>, <i>server</i> or <i>secure</i>. Disables potentially dangerous macros in source files, such as include::[]. If not set, the safe mode level defaults to <i>unsafe</i> when Asciidoctor-pdf is invoked using this script.</p>
<p><b>--safe</b></p>
<p>Set safe mode level to <i>safe</i>. Enables include directives, but prevents access to ancestor paths of source file. Provided for compatibility with the asciidoc command. If not set, the safe mode level defaults to <i>unsafe</i> when Asciidoctor-pdf is invoked using this script.</p> <h3>Document Settings</h3>
<p><b>-a, --attribute</b>=<i>ATTRIBUTE</i></p>
<p>Define, override or delete a document attribute. Command-line attributes take precedence over attributes defined in the source file unless the value ends with <i>@</i>.</p><p><i>ATTRIBUTE</i> is normally formatted as a key-value pair, in the form <i>NAME=VALUE</i>. Alternate acceptable forms are <i>NAME</i> (where the <i>VALUE</i> defaults to an empty string), <i>NAME!</i> (unassigns the <i>NAME</i> attribute) and <i>NAME=VALUE@</i> (where <i>VALUE</i> does not override value of <i>NAME</i> attribute if it’s already defined in the source document). Values containing spaces should be enclosed in quotes.</p>
<p>This option may be specified more than once.</p> <p><b>-d, --doctype</b>=<i>DOCTYPE</i></p>
<p>Document type: <i>article</i>, <i>book</i>, <i>manpage</i> or <i>inline</i>. The <i>book</i> document type allows multiple level-0 section titles in a single document. The <i>manpage</i> document type enables parsing of metadata necessary to produce a man page. The <i>inline</i> document type allows the content of a single paragraph to be formatted and returned without wrapping it in a containing element. Defaults to <i>article</i>.</p> <h3>Document Conversion</h3>
<p><b>-D, --destination-dir</b>=<i>DIR</i></p>
<p>Destination output directory. Defaults to the directory containing the source file, or the working directory if the source is read from a stream. If specified, the directory is resolved relative to the working directory.</p>
<p><b>-E, --template-engine</b>=<i>NAME</i></p>
<p>Template engine to use for the custom converter templates. The gem with the same name as the engine will be loaded automatically. This name is also used to build the full path to the custom converter templates. If a template engine is not specified, it will be auto-detected based on the file extension of the custom converter templates found.</p>
<p><b>-e, --eruby</b></p>
<p>Specifies the eRuby implementation to use for executing the custom converter templates written in ERB. Supported values are <i>erb</i> and <i>erubis</i>. Defaults to <i>erb</i>.</p>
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
<p>The minimum logging level that triggers a non-zero exit code (failure). If this option is not set (default: FATAL), the program exits with a status code zero even if warnings or errors have been logged.</p>
<p><b>-q, --quiet</b></p>
<p>Silence warnings.</p>
<p><b>--trace</b></p>
<p>Include backtrace information on errors. Not enabled by default.</p>
<p><b>-v, --verbose</b></p>
<p>Verbosely print processing information and configuration file checks to stderr.</p>
<p><b>-t, --timings</b></p>
<p>Display timings information (time to read, parse and convert).</p> <h3>Program Information</h3>
<p><b>-h, --help</b> [<i>TOPIC</i>]</p>
<p>Print the help message. Show the command usage if <i>TOPIC</i> is not specified (or not recognized).</p>
<p><b>-V, --version</b></p>
<p>Print program version number.</p><p>-v can also be used if no other flags or arguments are present.</p> <h2>ENVIRONMENT</h2>
<p><b>Asciidoctor-pdf</b> honors the <b>SOURCE_DATE_EPOCH</b> environment variable. If this variable is assigned an integer value, that value is used as the epoch of all input documents and as the local date and time. See <i></i> &lt;https://reproducible-builds.org/specs/source-date-epoch/&gt; for more information about this environment variable.</p> <h2>EXIT STATUS</h2>
<p><b>0</b></p>
<p>Success.</p>
<p><b>1</b></p>
<p>Failure (syntax or usage error; configuration error; document processing failure; unexpected error).</p> <h2>BUGS</h2>
<p>Refer to the <b>Asciidoctor</b> issue tracker at <i></i> &lt;https://github.com/asciidoctor/asciidoctor/issues?q=is%3Aopen&gt;.</p> <h2>AUTHORS</h2>
<p><b>Asciidoctor-pdf</b> was written by Dan Allen, Ryan Waldron, Jason Porter, Nick Hengeveld and other contributors.</p>
<p><b>Asciidoctor</b> was written by Dan Allen, Ryan Waldron, Jason Porter, Nick Hengeveld and other contributors.</p>
<p><b>AsciiDoc</b> was written by Stuart Rackham and has received contributions from many other individuals.</p> <h2>RESOURCES</h2>
<p><b>Project web site:</b> <i></i> &lt;https://asciidoctor.org&gt;</p>
<p><b>Git source repository on GitHub:</b> <i></i> &lt;https://github.com/asciidoctor/asciidoctor-pdf&gt;</p>
<p><b>GitHub organization:</b> <i></i> &lt;https://github.com/asciidoctor&gt;</p>
<p><b>Discussion list / forum:</b> <i></i> &lt;http://discuss.asciidoctor.org&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2012-2018 Dan Allen, Ryan Waldron and the Asciidoctor Project. Free use of this software is granted under the terms of the MIT License.</p> <h2>AUTHORS</h2>
<p>Dan Allen</p>
<p>Sarah White</p>
<p>Ryan Waldron</p>
