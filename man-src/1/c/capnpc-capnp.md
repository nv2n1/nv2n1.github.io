---
title: "capnpc-capnp(1)"
name: "capnpc-capnp"
section: "1"
letter: "c"
url: "/docs/linux/man/1-capnpc-capnp/"
description: "capnp – compiler for Cap'n Proto data interchange format definition files"
---

<p>capnp – compiler for Cap'n Proto data interchange format definition files</p> <h2>SYNOPSIS</h2>
<p>capnp [&lt;options&gt;] &lt;command&gt; [&lt;args&gt;]</p><p>capnp id</p><p>capnp [--help | --version]</p><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>capnp</b> command.</p>
<p>It was written for the Debian distribution because the original program does not have a manual page.</p>
<p><b>capnp</b> is wrapper for various tools used to manipulate the Cap'n Proto data interchange format. These tools include a definition file compiler, a C++ backend, a decoder for converting Cap'n Proto messages to text and a generator for Cap'n Proto definition IDs.</p> <h2>OPTIONS</h2>
<p>The program follows the usual GNU command line syntax, with long options starting with two dashes (`-'). A summary of options is included below.</p>
<p><b>-I</b><b></b><i>DIR</i>, <b>--import-path</b><b></b><i>DIR</i></p>
<p>Add DIR to the list of directories searched for non-relative imports (ones that start with a '/').</p>
<p><b>--no-standard-import</b></p>
<p>Do not add any default import paths; use only those specified by -I. Otherwise, typically /usr/include and /usr/local/include are added by default.</p>
<p><b>--verbose</b></p>
<p>Log informational messages to stderr; useful for debugging.</p>
<p><b>--help</b></p>
<p>Show summary of options.</p>
<p><b>--version</b></p>
<p>Show version of program.</p> <h2>COMMANDS</h2> <h3>compile</h3>
<p>Compile Cap'n Proto schema files &amp; generate corresponding source code in one or more languages.</p>
<p><b>OPTIONS</b> <br/>
</p> <p><b>-I</b><b></b><i>&lt;dir&gt;</i>, <b>--import-path=</b><b></b><i>&lt;dir&gt;</i></p>
<p>Add &lt;dir&gt; to the list of directories searched for non-relative imports (ones that start with a '/').</p>
<p><b>--no-standard-import</b></p>
<p>Do not add any default import paths; use only those specified by -I. Otherwise, typically /usr/include and /usr/local/include are added by default.</p>
<p><b>-o</b><b></b><i>lang[:</i><i></i><i>dir</i><i>]</i>, <b>--output=</b><b></b><i>lang[:</i><i></i><i>dir</i><i>]</i></p>
<p>Generate source code for language &lt;lang&gt; in directory &lt;dir&gt; (default: current directory). &lt;lang&gt; actually specifies a plugin to use. If &lt;lang&gt; is a simple word, the compiler for a plugin called 'capnpc-&lt;lang&gt;' in $PATH. If &lt;lang&gt; is a file path containing slashes, it is interpreted as the exact plugin executable file name, and $PATH is not searched.</p>
<p><b>--src-prefix=</b><b></b><i>&lt;prefix&gt;</i></p>
<p>If a file specified for compilation starts with &lt;prefix&gt;, remove the prefix for the purpose of deciding the names of output files. For example, the following command: capnp --src-prefix=foo/bar -oc++:corge foo/bar/baz/qux.capnp would generate the files corge/baz/qux.capnp.{h,c++}.</p> <h3>decode</h3>
<p>Decodes one or more encoded Cap'n Proto messages as text. Messages are read from standard input and by default are expected to be in standard Cap'n Proto serialization format.</p>
<p><b>OPTIONS</b> <br/>
</p> <p><b>-I</b><b></b><i>&lt;dir&gt;</i>, <b>--import-path=</b><b></b><i>&lt;dir&gt;</i></p>
<p>Add &lt;dir&gt; to the list of directories searched for non-relative imports (ones that start with a '/').</p>
<p><b>-f</b>, <b>--flat</b></p>
<p>Interpret the input as one large single-segment message rather than a stream in standard serialization format.</p>
<p><b>--no-standard-import</b></p>
<p>Do not add any default import paths; use only those specified by -I. Otherwise, typically /usr/include and /usr/local/include are added by default.</p>
<p><b>-p</b>, <b>--packed</b></p>
<p>Expect the input to be packed using standard Cap'n Proto packing, which deflates zero-valued bytes.</p>
<p><b>--short</b></p>
<p>Print in short (non-pretty) format. Each message will be printed on one line, without using whitespace to improve readability.</p> <h3>id</h3>
<p>Generates a unique identifier for Cap'n Proto schema files.</p> <h2>SEE ALSO</h2>
<p>More documentation about Cap'n Proto is available online at <b>http://capnproto.org</b>.</p> <h2>AUTHOR</h2>
<p><b>Tom Lee</b> &lt;debian@tomlee.co&gt;</p>
<p>Wrote this manpage for the Debian system.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2013 Tom Lee <br/>
</p>
<p>This manual page was written for the Debian system (and may be used by others).</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 or (at your option) any later version published by the Free Software Foundation.</p>
<p>On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL.</p>
