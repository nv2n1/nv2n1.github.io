---
title: "App::DocKnot::Generate(3)"
name: "app-docknot-generate"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-docknot-generate/"
description: "App::DocKnot::Generate – Generate documentation from package metadata"
---

<p>App::DocKnot::Generate – Generate documentation from package metadata</p> <h2>SYNOPSIS</h2>
<pre><code>    use App::DocKnot::Generate;
    my $docknot
      = App::DocKnot::Generate-&gt;new({ metadata =&gt; 'docs/docknot.yaml' });
    my $readme = $docknot-&gt;generate('readme');
    my $index = $docknot-&gt;generate('thread');
    $docknot-&gt;generate_output('readme');
    $docknot-&gt;generate_output('thread', 'www/index.th')</code></pre><h2>REQUIREMENTS</h2>
<p>Perl 5.24 or later and the modules File::BaseDir, File::ShareDir, Kwalify, Path::Tiny, Template (part of Template Toolkit), and YAML::XS, all of which are available from CPAN.</p> <h2>DESCRIPTION</h2>
<p>This component of DocKnot provides a system for generating consistent human-readable software package documentation from metadata files, primarily JSON and files containing documentation snippets. It takes as input a directory of metadata and a set of templates and generates a documentation file from the metadata given the template name.</p>
<p>The path to the metadata directory for a package is given as an explicit argument to the App::DocKnot::Generate constructor. All other data (currently templates and license information) is loaded via File::BaseDir and therefore uses XDG paths by default. This means that templates and other global configuration are found by searching the following paths in order:</p>
<dl> 
<dt>1.</dt> 
<dd><i>$HOME</i><i>/.config/docknot</i></dd> 
<dt>2.</dt> 
<dd><i>$XDG_CONFIG_DIRS</i><i>/docknot</i> (<i>/etc/xdg/docknot</i> by default)</dd> 
<dt>3.</dt> 
<dd>Files included in the package.</dd>
</dl>
<p>Default templates and license files are included with the App::DocKnot module and are used unless more specific configuration files exist.</p> <h2>CLASS METHODS</h2>
<dl> 
<dt>new(ARGS)</dt> 
<dd>Create a new App::DocKnot::Generate object. This should be used for all subsequent actions. ARGS should be a hash reference with one or more of the following keys:</dd>
</dl> <dl> 
<dt>metadata</dt> 
<dd>The path to the directory containing metadata for a package. Default: <i>docs/docknot.yaml</i> relative to the current directory.</dd> 
<dt>width</dt> 
<dd>The wrap width to use when generating documentation. Default: 74.</dd>
</dl>  <h2>INSTANCE METHODS</h2>
<dl> 
<dt>generate(TEMPLATE)</dt> 
<dd>Load the metadata from the path given in the constructor and generate the documentation file defined by TEMPLATE, which is the name of a template. The template itself will be loaded from the App::DocKnot configuration path as described in DESCRIPTION. Returns the generated documentation file as a string.</dd> 
<dt><b>generate_all()</b></dt> 
<dd>Generate all of the documentation files for a package. This is currently defined as the &quot;readme&quot; and &quot;readme-md&quot; templates. The output will be written to the default output locations, as described under <b>generate_output()</b>.</dd> 
<dt>generate_output(TEMPLATE [, OUTPUT])</dt> 
<dd>The same as <b>generate()</b> except that rather than returning the generated documentation file as a string, it will be written to the file named by OUTPUT. If that argument isn't given, a default based on the TEMPLATE argument is chosen as follows:  <pre>    readme     -&gt;  README
    readme-md  -&gt;  README.md
    </pre> <p>If TEMPLATE isn't one of the templates listed above, the OUTPUT argument is required.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Russ Allbery &lt;rra@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2013-2022 Russ Allbery &lt;rra@cpan.org&gt;</p>
<p>Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the &quot;Software&quot;), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:</p>
<p>The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p> <h2>SEE ALSO</h2>
<p><b>docknot</b>(1), App::DocKnot::Config</p>
<p>This module is part of the App-DocKnot distribution. The current version of DocKnot is available from CPAN, or directly from its web site at &lt;https://www.eyrie.org/~eagle/software/docknot/&gt;.</p>
