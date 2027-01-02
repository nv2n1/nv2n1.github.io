---
title: "App::DocKnot::Update(3)"
name: "app-docknot-update"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-docknot-update/"
description: "App::DocKnot::Update – Update DocKnot input or package configuration"
---

<p>App::DocKnot::Update – Update DocKnot input or package configuration</p> <h2>SYNOPSIS</h2>
<pre><code>    use App::DocKnot::Update;
    my $update = App::DocKnot::Update-&gt;new(
        {
            metadata =&gt; 'docs/metadata',
            output   =&gt; 'docs/docknot.yaml',
        }
    );
    $update-&gt;update();
    $update-&gt;update_spin('/path/to/spin/input');</code></pre><h2>REQUIREMENTS</h2>
<p>Perl 5.24 or later and the modules Git::Repository, File::BaseDir, File::ShareDir, JSON::MaybeXS, Path::Iterator::Rule, Path::Tiny, Perl6::Slurp, and YAML::XS, all of which are available from CPAN.</p> <h2>DESCRIPTION</h2>
<p>This component of DocKnot updates package configuration from older versions. Currently, its main purpose is to convert from the JSON format used prior to DocKnot 4.0 to the current YAML syntax.</p> <h2>CLASS METHODS</h2>
<dl> 
<dt>new(ARGS)</dt> 
<dd>Create a new App::DocKnot::Update object. This should be used for all subsequent actions. ARGS should be a hash reference with one or more of the following keys:</dd>
</dl> <dl> 
<dt>metadata</dt> 
<dd>The path to the directory containing the legacy JSON metadata for a package. Default: <i>docs/metadata</i> relative to the current directory.</dd> 
<dt>output</dt> 
<dd>The path to which to write the new YAML configuration. Default: <i>docs/docknot.yaml</i> relative to the current directory.</dd>
</dl>  <h2>INSTANCE METHODS</h2>
<dl> 
<dt><b>update()</b></dt> 
<dd>Load the legacy JSON metadata and write out the YAML equivalent.</dd> 
<dt>update_spin([PATH])</dt> 
<dd>Update the input tree for App::DocKnot::Spin to follow current expectations. PATH is the path to the input tree, which defaults to the current directory if not given. If the input tree is the working tree for a Git repository, any changes are also registered with Git (but not committed).</dd>
</dl> <h2>AUTHOR</h2>
<p>Russ Allbery &lt;rra@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2013-2022, 2024 Russ Allbery &lt;rra@cpan.org&gt;</p>
<p>Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the &quot;Software&quot;), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:</p>
<p>The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p> <h2>SEE ALSO</h2>
<p><b>docknot</b>(1), App::DocKnot::Config</p>
<p>This module is part of the App-DocKnot distribution. The current version of DocKnot is available from CPAN, or directly from its web site at &lt;https://www.eyrie.org/~eagle/software/docknot/&gt;.</p>
