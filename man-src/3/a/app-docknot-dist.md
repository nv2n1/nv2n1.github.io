---
title: "App::DocKnot::Dist(3)"
name: "app-docknot-dist"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-docknot-dist/"
description: "App::DocKnot::Dist – Prepare a distribution tarball"
---

<p>App::DocKnot::Dist – Prepare a distribution tarball</p> <h2>SYNOPSIS</h2>
<pre><code>    use App::DocKnot::Dist;
    my $docknot = App::DocKnot::Dist-&gt;new({ distdir =&gt; '/path/to/dist' });
    $docknot-&gt;make_distribution();</code></pre><h2>REQUIREMENTS</h2>
<p>Git, Perl 5.24 or later, and the modules File::BaseDir, File::ShareDir, Git::Repository, IO::Compress::Xz (part of IO-Compress-Lzma), IO::Uncompress::Gunzip (part of IO-Compress), IPC::Run, IPC::System::Simple, Kwalify, List::SomeUtils, Path::Tiny, and YAML::XS, all of which are available from CPAN.</p>
<p>The tools to build whatever type of software distribution is being prepared are also required, since the distribution is built and tested as part of preparing the tarball.</p>
<p>To sign distribution tarballs, the GnuPG command-line program <b>gpg</b> is required. (Any version, either GnuPG v1 or GnuPG v2, should work.)</p> <h2>DESCRIPTION</h2>
<p>This component of DocKnot generates distribution tarballs for a package. This is a bit of an odd inclusion in the DocKnot suite, since it's not about generating documentation, but it uses the same configuration and metadata as the rest of DocKnot.</p>
<p>Specifically, App::DocKnot::Dist exports the current branch from Git into a separate working directory, runs the commands appropriate to create a distribution (based on the build system configured in the package metadata), and cleans up the working directory.</p> <h2>CLASS METHODS</h2>
<dl> 
<dt>new(ARGS)</dt> 
<dd>Create a new App::DocKnot::Dist object. This should be used for all subsequent actions. ARGS should be a hash reference with one or more of the following keys:</dd>
</dl> <dl> 
<dt>distdir</dt> 
<dd>The path to the directory into which to put the distribution tarball. This should point to a trusted directory, not one where an attacker could have written files (see <b>make_distribution()</b> below). Required if not set in the global configuration file.</dd> 
<dt>gpg</dt> 
<dd>The path to the <b>gpg</b> binary, used to sign generated tarballs if &quot;pgp_key&quot; is present in the global configuration or provided as a constructor argument. Default: The binary named &quot;gpg&quot; on the user's PATH.</dd> 
<dt>metadata</dt> 
<dd>The path to the metadata for the package on which to operate. Default: <i>docs/docknot.yaml</i> relative to the current directory.</dd> 
<dt>perl</dt> 
<dd>The path to the Perl executable to use for build steps that require it. Used primarily in the test suite. Default: The binary named &quot;perl&quot; on the user's PATH.</dd> 
<dt>pgp_key</dt> 
<dd>Sign generated tarballs with the provided PGP key. The key can be named in any way that the <b>-u</b> option of GnuPG understands. This can also be set in the global configuration file. There is no default; if this option is not set, either as a constructor parameter or in the global configuration file, the generated tarballs will not be signed.</dd>
</dl>  <h2>INSTANCE METHODS</h2>
<dl> 
<dt>check_dist(SOURCE, TARBALL)</dt> 
<dd>Given the path to a source directory and the path to a gzip-compressed distribution tarball made from that directory, return the list of files that should be in the tarball but aren't. An empty list means that all files in the source tree expected to be in the distribution are present. <p>This method is provided primarily for testing convenience and is normally just an implementation detail of <b>make_distribution()</b>.</p> </dd> 
<dt><b>commands()</b></dt> 
<dd>Return the commands that should be run to generate a distribution tarball as a reference to an array of arrays. Each included array is a single command. <p>This method is provided primarily for testing convenience and is normally just an implementation detail of <b>make_distribution()</b>.</p> </dd> 
<dt><b>make_distribution()</b></dt> 
<dd>Generate distribution tarballs in the &quot;destdir&quot; directory provided to <b>new()</b>. The distribution will be generated from the first branch found named either &quot;main&quot; or &quot;master&quot;. <p>If &quot;destdir&quot; already contains a subdirectory whose name matches the &quot;tarname&quot; of the distribution, it will be forcibly removed. In order to successfully remove trees that result from Automake's &quot;make distcheck&quot; failing partway through, App::DocKnot::Dist will change permissions as needed to remove an existing directory. For security reasons, the &quot;distdir&quot; parameter of this module should therefore only be pointed to a trusted directory, not one where an attacker could have written files.</p> <p>If the native distribution tarball generation commands for the package generate a gzip-compressed tarball but not an xz-compressed tarball, an xz-compressed tarball will be created.</p> <p>After the distribution is created, <b>check_dist()</b> will be run on it. If any files are missing from the distribution, they will be reported to standard output and then an exception will be thrown.</p> <p>If the &quot;pgp_key&quot; constructor parameter or global configuration option is set, the generated tarballs will then be signed with that key, using <b>gpg</b>. The generated signature will be armored and stored in a file named by appending &quot;.asc&quot; to the name of the tarball.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Russ Allbery &lt;rra@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2019-2022 Russ Allbery &lt;rra@cpan.org&gt;</p>
<p>Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the &quot;Software&quot;), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:</p>
<p>The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p> <h2>SEE ALSO</h2>
<p><b>docknot</b>(1), App::DocKnot::Config</p>
<p>This module is part of the App-DocKnot distribution. The current version of DocKnot is available from CPAN, or directly from its web site at &lt;https://www.eyrie.org/~eagle/software/docknot/&gt;.</p>
