---
title: "App::DocKnot::Spin::Versions(3)"
name: "app-docknot-spin-versions"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-docknot-spin-versions/"
description: "App::DocKnot::Spin::Versions – Parse package release information for spin"
---

<p>App::DocKnot::Spin::Versions – Parse package release information for spin</p> <h2>SYNOPSIS</h2>
<pre><code>    use App::DocKnot::Spin::Versions;
    my $versions = App::DocKnot::Spin::Versions('/path/to/.versions');
    my $version = $versions-&gt;version('some-package');
    my $release_date = $versions-&gt;release_date('some-package');
    my $timestamp = $versions-&gt;latest_release('some/file/index.th');</code></pre><h2>REQUIREMENTS</h2>
<p>Perl 5.24 or later and the Path::Tiny module, available from CPAN.</p> <h2>DESCRIPTION</h2>
<p>App::DocKnot::Spin supports a database of release information for packages that may be referenced in the generated web site. This is stored as the file named <i>.versions</i> at the top of the source tree. This module parses that file and provides an API to the information it contains.</p>
<p>The file should consist of lines (except for continuation lines, see below) in the form:</p>

<pre>    &lt;package&gt;  &lt;version&gt;  &lt;date&gt;  &lt;time&gt;  &lt;files&gt;
</pre>
<p>starting in the first column. Each field is separated by one or more spaces except the last, &lt;files&gt;, which is all remaining space-separated words of the line. Blank lines and lines starting with &quot;#&quot; in the first column are ignored.</p>
<p>The fields are:</p>
<dl> 
<dt>&lt;package&gt;</dt> 
<dd>The name of a package.</dd> 
<dt>&lt;version&gt;</dt> 
<dd>The version number of the latest release of that package.</dd> 
<dt>&lt;date&gt;</dt> 
<dd>The date of the latest release of that package in YYYY-MM-DD format in the local time zone.</dd> 
<dt>&lt;time&gt;</dt> 
<dd>The time of the latest release of that package in HH:MM:SS format in the local time zone.</dd> 
<dt>&lt;files&gt;</dt> 
<dd>Any number of thread input files affected by this release, separated by spaces. The file names should be relative to the top of the source tree for the web site.</dd>
</dl>
<p>The &lt;files&gt; field can be continued on the following line by starting the line with whitespace. Each whitespace-separated word in a continuation line is taken as an additional affected file for the previous line.</p>
<p>This information is used for the &quot;\version&quot; and &quot;\release&quot; thread commands and to force regeneration of files affected by a release with a timestamp newer than the timestamp of the corresponding output file.</p> <h2>CLASS METHODS</h2>
<dl> 
<dt>new(PATH)</dt> 
<dd>Create a new App::DocKnot::Spin::Versions object for the <i>.versions</i> file specified by PATH.</dd>
</dl> <h2>INSTANCE METHODS</h2>
<dl> 
<dt>latest_release(PATH)</dt> 
<dd>Return the timestamp (in seconds since epoch) for the latest release affecting PATH, or 0 if no releases affect that file.</dd> 
<dt>release_date(PACKAGE)</dt> 
<dd>Return the release date of the latest release of PACKAGE (in UTC), or &quot;undef&quot; if there is no release information for PACKAGE.</dd> 
<dt>update_version(PACKAGE, VERSION, TIMESTAMP)</dt> 
<dd>Given a new VERSION and TIMESTAMP (in seconds since epoch) for a release of PACKAGE, update the release information in the <i>.versions</i> file for that package accordingly. If the <i>.versions</i> file is at the root of a Git repository, this change will be staged with &quot;git add&quot;.</dd> 
<dt>version(PACKAGE)</dt> 
<dd>Return the version of the latest release of PACKAGE, or &quot;undef&quot; if there is no release information for PACKAGE.</dd>
</dl> <h2>AUTHOR</h2>
<p>Russ Allbery &lt;rra@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2004, 2021-2022 Russ Allbery &lt;rra@cpan.org&gt;</p>
<p>Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the &quot;Software&quot;), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:</p>
<p>The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p> <h2>SEE ALSO</h2>
<p><b>docknot</b>(1), App::DocKnot::Spin</p>
<p>This module is part of the App-DocKnot distribution. The current version of DocKnot is available from CPAN, or directly from its web site at &lt;https://www.eyrie.org/~eagle/software/docknot/&gt;.</p>
