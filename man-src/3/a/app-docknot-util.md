---
title: "App::DocKnot::Util(3)"
name: "app-docknot-util"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-docknot-util/"
description: "App::DocKnot::Util – Shared utility functions for other DocKnot modules"
---

<p>App::DocKnot::Util – Shared utility functions for other DocKnot modules</p> <h2>SYNOPSIS</h2>
<pre><code>    use App::DocKnot::Util qw(
        is_newer latest_tarball print_checked print_fh
    );
    use Path::Tiny qw(path);
    print_checked('some stdout output');
    my @inputs = (path('/input-1'), path('/input-2'));
    if (!is_newer(path('/output'), @inputs)) {
        open(my $fh, '&gt;', '/output');
        print_fh($fh, '/output', 'some stuff');
        close($fh);
    }
    my $latest_ref = latest_tarball(path('/archive'), 'App-Foo');</code></pre><h2>REQUIREMENTS</h2>
<p>Perl 5.24 or later and the modules List::SomeUtils, Path::Tiny, and Sort::Versions, available from CPAN.</p> <h2>DESCRIPTION</h2>
<p>This module collects utility functions used by other App::DocKnot modules. It is not really intended for use outside of DocKnot, but these functions can be used if desired.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>is_newer(FILE, SOURCE[, SOURCE ...])</dt> 
<dd>Returns a true value if FILE exists and has a last modified time that is newer or equal to the last modified times of all SOURCE files, and otherwise returns a false value. Used primarily to determine if a given output file is up-to-date with respect to its source files. All paths must be Path::Tiny objects.</dd> 
<dt>latest_tarball(PATH, NAME)</dt> 
<dd>Returns data including a file list for the latest tarballs (by version number) for a given software package NAME in the directory PATH (which must be a Path::Tiny object). Versions are compared using Sort::Versions. The return valid is a hash with the following keys:</dd>
</dl> <dl> 
<dt>files</dt> 
<dd>The list of files found for that version.</dd> 
<dt>version</dt> 
<dd>The version number extracted from this set of files.</dd>
</dl> 
<dl> 
<dt>print_checked(ARG[, ARG ...])</dt> 
<dd>The same as print (without a file handle argument), except that it throws a text exception on failure as if autodie affected print (which it unfortunately doesn't because print cannot be prototyped).</dd> 
<dt>print_fh(FH, NAME, DATA[, DATA ...])</dt> 
<dd>Writes the concatenation of the DATA elements (interpreted as scalar strings) to the file handle FH. NAME should be the name of (or Path::Tiny object for) the file open as FH, and is used for error reporting. <p>This is mostly equivalent to &quot;print {fh}&quot; but throws a text exception in the event of a failure.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Russ Allbery &lt;rra@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 1999-2011, 2013, 2021-2022, 2024 Russ Allbery &lt;rra@cpan.org&gt;</p>
<p>Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the &quot;Software&quot;), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:</p>
<p>The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p> <h2>SEE ALSO</h2>
<p>App::DocKnot</p>
<p>This module is part of the App-DocKnot distribution. The current version of DocKnot is available from CPAN, or directly from its web site at &lt;https://www.eyrie.org/~eagle/software/docknot/&gt;.</p>
