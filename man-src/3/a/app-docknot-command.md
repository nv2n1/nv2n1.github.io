---
title: "App::DocKnot::Command(3)"
name: "app-docknot-command"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-docknot-command/"
description: "App::DocKnot::Command – Run DocKnot commands"
---

<p>App::DocKnot::Command – Run DocKnot commands</p> <h2>SYNOPSIS</h2>
<pre><code>    my $docknot = App::DocKnot::Command-&gt;new();
    $docknot-&gt;run();</code></pre><h2>REQUIREMENTS</h2>
<p>Perl 5.24 or later and the modules Date::Language, Date::Parse (both part of TimeDate), File::BaseDir, File::ShareDir, Git::Repository, Image::Size, IO::Compress::Xz (part of IO-Compress-Lzma), IO::Uncompress::Gunzip (part of IO-Compress), IPC::Run, IPC::System::Simple, JSON::MaybeXS, Kwalify, List::SomeUtils, Path::Iterator::Rule, Path::Tiny, Perl6::Slurp, Template (part of Template Toolkit), and YAML::XS, all of which are available from CPAN.</p> <h2>DESCRIPTION</h2>
<p>The App::DocKnot::Command module implements the <b>docknot</b> command-line interface to all of the functions of DocKnot. It is an implementation detail of the <b>docknot</b> command-line tool and is normally only called by that program.</p>
<p>For full documentation, see <b>docknot</b>(1).</p> <h2>CLASS METHODS</h2>
<dl> 
<dt><b>new()</b></dt> 
<dd>Create a new App::DocKnot::Command object.</dd>
</dl> <h2>INSTANCE METHODS</h2>
<dl> 
<dt>run([ARGS])</dt> 
<dd>Run the DocKnot action specified by ARGS, which are parsed as command-line arguments to <b>docknot</b>. If ARGS is not given or is empty, @ARGV will be parsed instead.</dd>
</dl> <h2>AUTHOR</h2>
<p>Russ Allbery &lt;rra@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2018-2022 Russ Allbery &lt;rra@cpan.org&gt;</p>
<p>Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the &quot;Software&quot;), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:</p>
<p>The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p> <h2>SEE ALSO</h2>
<p><b>docknot</b>(1)</p>
<p>This module is part of the App-DocKnot distribution. The current version of DocKnot is available from CPAN, or directly from its web site at &lt;https://www.eyrie.org/~eagle/software/docknot/&gt;.</p>
