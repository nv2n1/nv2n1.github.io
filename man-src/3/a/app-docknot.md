---
title: "App::DocKnot(3)"
name: "app-docknot"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-docknot/"
description: "App::DocKnot – Documentation and software release management"
---

<p>App::DocKnot – Documentation and software release management</p> <h2>REQUIREMENTS</h2>
<p>Perl 5.24 or later and the modules File::BaseDir, File::ShareDir, Kwalify, Path::Tiny, and YAML::XS, all of which are available from CPAN.</p> <h2>DESCRIPTION</h2>
<p>DocKnot is a system for documentation and software release management. Its functionality is provided by various submodules, often invoked via the <b>docknot</b> command-line program. For more information, see <b>docknot</b>(1).</p>
<p>This module only provides helper functions to load configuration and metadata that are used by its various submodules.</p> <h2>INSTANCE METHODS</h2>
<dl> 
<dt>appdata_path(PATH[, ...])</dt> 
<dd>Return the path of a file from the application data. The file is specified as one or more path components. <p>These data files are installed with App::DocKnot, but each file can be overridden by the user via files in <i>$HOME</i><i>/.config/docknot</i> or <i>/etc/xdg/docknot</i> (or whatever $XDG_CONFIG_HOME and $XDG_CONFIG_DIRS are set to). Raises a text exception if the desired file could not be located.</p> </dd> 
<dt>load_yaml_file(PATH, SCHEMA)</dt> 
<dd>Load a YAML file with schema checking. PATH is the path to the file. SCHEMA is the name of the schema, which will be loaded from the <i>schema</i> directory using <b>appdata_path()</b>. See the description of that method for the paths that are searched.</dd>
</dl> <h2>AUTHOR</h2>
<p>Russ Allbery &lt;rra@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2013-2022 Russ Allbery &lt;rra@cpan.org&gt;</p>
<p>Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the &quot;Software&quot;), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:</p>
<p>The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p> <h2>SEE ALSO</h2>
<p><b>docknot</b>(1)</p>
<p>This module is part of the App-DocKnot distribution. The current version of DocKnot is available from CPAN, or directly from its web site at &lt;https://www.eyrie.org/~eagle/software/docknot/&gt;.</p>
