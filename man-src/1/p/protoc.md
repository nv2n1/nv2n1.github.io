---

title: "protoc(1)"
name: "protoc"
section: "1"
letter: "p"
url: "/docs/linux/man/1-protoc/"
description: "protoc – compile protocol buffer description files"
---

<p>protoc – compile protocol buffer description files</p> <h2>SYNOPSIS</h2>
<p>protoc [--cpp_out=OUT_DIR] [--java_out=OUT_DIR] [--python_out=OUT_DIR] [-IPATH | --proto_path=PATH] PROTO_FILE</p><p>protoc {-h | --help}</p><p>protoc --version</p><h2>DESCRIPTION</h2>
<p><b>protoc</b> is a compiler for protocol buffers definitions files. It can can generate C++, Java and Python source code for the classes defined in <i>PROTO_FILE</i>.</p> <h2>OPTIONS</h2>
<p><b>-I</b><b></b><i>PATH</i>, <b>--proto_path=</b><b></b><i>PATH</i></p>
<p>Specify the directory in which to search for imports. May be specified multiple times; directories will be searched in order. If not given, the current working directory is used.</p>
<p><b>--cpp_out=</b><b></b><i>OUT_DIR</i></p>
<p>Enable generation of C++ bindings and store them in <i>OUT_DIR</i>.</p>
<p><b>--java_out=</b><b></b><i>OUT_DIR</i></p>
<p>Enable generation of Java bindings and store them in <i>OUT_DIR</i>.</p>
<p><b>--python_out=</b><b></b><i>OUT_DIR</i></p>
<p>Enable generation of Python bindings and store them in <i>OUT_DIR</i>.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Show summary of options.</p>
<p><b>--version</b></p>
<p>Show version of program.</p>
<p>Note that at least one of the <b>--cpp_out</b>, <b>--java_out</b> and <b>--python_out</b> options must be given (otherwise the program has nothing to do). It's also possible to specify more than one.</p> <h2>BUGS</h2>
<p>The program currently exits with code 255 for all errors, which makes it hard to differentiante from scripts the actual error.</p>
<p>The upstreams BTS can be found at <b>http://code.google.com/p/protobuf/issues/list</b>.</p> <h2>SEE ALSO</h2>
<p>More documentation about protocol buffers syntax and APIs is available online at <b>http://code.google.com/apis/protocolbuffers/docs/overview.html</b>.</p> <h2>AUTHOR</h2>
<p><b>Iustin Pop</b> &lt;iustin@debian.org&gt;</p>
<p>Wrote this manpage for the Debian system.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007 Iustin Pop <br/>
</p>
<p>This manual page was written for the Debian system (but may be used by others).</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 or (at your option) any later version published by the Free Software Foundation.</p>
<p>On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL.</p>
