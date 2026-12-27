---
title: "File::Glob(3)"
name: "file-glob"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-glob/"
description: "File::Glob – Perl extension for BSD glob routine"
---

<p>File::Glob – Perl extension for BSD glob routine</p> <h2>SYNOPSIS</h2>
<pre><code>  use File::Glob ':bsd_glob';
  @list = bsd_glob('*.[ch]');
  $homedir = bsd_glob('~gnat', GLOB_TILDE | GLOB_ERR);
  if (GLOB_ERROR) {
    # an error occurred reading $homedir
  }
  ## override the core glob (CORE::glob() does this automatically
  ## by default anyway, since v5.6.0)
  use File::Glob ':globally';
  my @sources = &lt;*.{c,h,y}&gt;;
  ## override the core glob, forcing case sensitivity
  use File::Glob qw(:globally :case);
  my @sources = &lt;*.{c,h,y}&gt;;
  ## override the core glob forcing case insensitivity
  use File::Glob qw(:globally :nocase);
  my @sources = &lt;*.{c,h,y}&gt;;
  ## glob on all files in home directory
  use File::Glob ':globally';
  my @sources = &lt;~gnat/*&gt;;</code></pre><h2>DESCRIPTION</h2>
<p>The glob angle-bracket operator &quot;&lt;&gt;&quot; is a pathname generator that implements the rules for file name pattern matching used by Unix-like shells such as the Bourne shell or C shell.</p>
<p><b>File::Glob::bsd_glob()</b> implements the FreeBSD <b><a href="/docs/linux/man/3-glob/">glob</a></b>(3) routine, which is a superset of the POSIX <b>glob()</b> (described in IEEE Std 1003.2 &quot;POSIX.2&quot;). <b>bsd_glob()</b> takes a mandatory &quot;pattern&quot; argument, and an optional &quot;flags&quot; argument, and returns a list of filenames matching the pattern, with interpretation of the pattern modified by the &quot;flags&quot; variable.</p>
<p>Since v5.6.0, Perl's <b>CORE::glob()</b> is implemented in terms of <b>bsd_glob()</b>. Note that they don't share the same prototype--<b>CORE::glob()</b> only accepts a single argument. Due to historical reasons, <b>CORE::glob()</b> will also split its argument on whitespace, treating it as multiple patterns, whereas <b>bsd_glob()</b> considers them as one pattern. But see &quot;:bsd_glob&quot; under &quot;EXPORTS&quot;, below.</p> <h3>META CHARACTERS</h3>
<pre>  \       Quote the next metacharacter
  []      Character class
  {}      Multiple pattern
  *       Match any string of characters
  ?       Match any single character
  ~       User name home directory
</pre>
<p>The metanotation &quot;a{b,c,d}e&quot; is a shorthand for &quot;abe ace ade&quot;. Left to right order is preserved, with results of matches being sorted separately at a low level to preserve this order. As a special case &quot;{&quot;, &quot;}&quot;, and &quot;{}&quot; are passed undisturbed.</p> <h3>EXPORTS</h3>
<p>See also the &quot;POSIX FLAGS&quot; below, which can be exported individually.</p>
<p><i>&quot;:bsd_glob&quot;</i><i></i></p>
<p>The &quot;:bsd_glob&quot; export tag exports <b>bsd_glob()</b> and the constants listed below. It also overrides <b>glob()</b> in the calling package with one that behaves like <b>bsd_glob()</b> with regard to spaces (the space is treated as part of a file name), but supports iteration in scalar context; i.e., it preserves the core function's feature of returning the next item each time it is called.</p>
<p><i>&quot;:glob&quot;</i><i></i></p>
<p>The &quot;:glob&quot; tag, now discouraged, is the old version of &quot;:bsd_glob&quot;. It exports the same constants and functions, but its <b>glob()</b> override does not support iteration; it returns the last file name in scalar context. That means this will loop forever:</p>

<pre>    use File::Glob ':glob';
    while (my $file = &lt;* copy.txt&gt;) {
        ...
    }
</pre>
<p><i>&quot;bsd_glob&quot;</i><i></i></p>
<p>This function, which is included in the two export tags listed above, takes one or two arguments. The first is the glob pattern. The second, if given, is a set of flags ORed together. The available flags and the default set of flags are listed below under &quot;POSIX FLAGS&quot;.</p>
<p>Remember that to use the named constants for flags you must import them, for example with &quot;:bsd_glob&quot; described above. If not imported, and &quot;use strict&quot; is not in effect, then the constants will be treated as bareword strings, which won't do what you what.</p>
<p><i>&quot;:nocase&quot;</i><i> and </i><i>&quot;:case&quot;</i><i></i></p>
<p>These two export tags globally modify the default flags that <b>bsd_glob()</b> and, except on VMS, Perl's built-in &quot;glob&quot; operator use. &quot;GLOB_NOCASE&quot; is turned on or off, respectively.</p>
<p><i>&quot;csh_glob&quot;</i><i></i></p>
<p>The <b>csh_glob()</b> function can also be exported, but you should not use it directly unless you really know what you are doing. It splits the pattern into words and feeds each one to <b>bsd_glob()</b>. Perl's own <b>glob()</b> function uses this internally.</p> <h3>POSIX FLAGS</h3>
<p>If no flags argument is given then &quot;GLOB_CSH&quot; is set, and on VMS and Windows systems, &quot;GLOB_NOCASE&quot; too. Otherwise the flags to use are determined solely by the flags argument. The POSIX defined flags are:</p>
<dl> 
<dt>&quot;GLOB_ERR&quot;</dt> 
<dd>Force <b>bsd_glob()</b> to return an error when it encounters a directory it cannot open or read. Ordinarily <b>bsd_glob()</b> continues to find matches.</dd> 
<dt>&quot;GLOB_LIMIT&quot;</dt> 
<dd>Make <b>bsd_glob()</b> return an error (GLOB_NOSPACE) when the pattern expands to a size bigger than the system constant &quot;ARG_MAX&quot; (usually found in limits.h). If your system does not define this constant, <b>bsd_glob()</b> uses sysconf(_SC_ARG_MAX) or &quot;_POSIX_ARG_MAX&quot; where available (in that order). You can inspect these values using the standard &quot;POSIX&quot; extension.</dd> 
<dt>&quot;GLOB_MARK&quot;</dt> 
<dd>Each pathname that is a directory that matches the pattern has a slash appended.</dd> 
<dt>&quot;GLOB_NOCASE&quot;</dt> 
<dd>By default, file names are assumed to be case sensitive; this flag makes <b>bsd_glob()</b> treat case differences as not significant.</dd> 
<dt>&quot;GLOB_NOCHECK&quot;</dt> 
<dd>If the pattern does not match any pathname, then <b>bsd_glob()</b> returns a list consisting of only the pattern. If &quot;GLOB_QUOTE&quot; is set, its effect is present in the pattern returned.</dd> 
<dt>&quot;GLOB_NOSORT&quot;</dt> 
<dd>By default, the pathnames are sorted in ascending ASCII order; this flag prevents that sorting (speeding up <b>bsd_glob()</b>).</dd>
</dl>
<p>The FreeBSD extensions to the POSIX standard are the following flags:</p>
<dl> 
<dt>&quot;GLOB_BRACE&quot;</dt> 
<dd>Pre-process the string to expand &quot;{pat,pat,...}&quot; strings like <b><a href="/docs/linux/man/1-csh/">csh</a></b>(1). The pattern '{}' is left unexpanded for historical reasons (and <b><a href="/docs/linux/man/1-csh/">csh</a></b>(1) does the same thing to ease typing of <b><a href="/docs/linux/man/1-find/">find</a></b>(1) patterns).</dd> 
<dt>&quot;GLOB_NOMAGIC&quot;</dt> 
<dd>Same as &quot;GLOB_NOCHECK&quot; but it only returns the pattern if it does not contain any of the special characters &quot;*&quot;, &quot;?&quot; or &quot;[&quot;. &quot;NOMAGIC&quot; is provided to simplify implementing the historic <b><a href="/docs/linux/man/1-csh/">csh</a></b>(1) globbing behaviour and should probably not be used anywhere else.</dd> 
<dt>&quot;GLOB_QUOTE&quot;</dt> 
<dd>Use the backslash ('\') character for quoting: every occurrence of a backslash followed by a character in the pattern is replaced by that character, avoiding any special interpretation of the character. (But see below for exceptions on DOSISH systems).</dd> 
<dt>&quot;GLOB_TILDE&quot;</dt> 
<dd>Expand patterns that start with '~' to user name home directories.</dd> 
<dt>&quot;GLOB_CSH&quot;</dt> 
<dd>For convenience, &quot;GLOB_CSH&quot; is a synonym for &quot;GLOB_BRACE | GLOB_NOMAGIC | GLOB_QUOTE | GLOB_TILDE | GLOB_ALPHASORT&quot;.</dd>
</dl>
<p>The POSIX provided &quot;GLOB_APPEND&quot;, &quot;GLOB_DOOFFS&quot;, and the FreeBSD extensions &quot;GLOB_ALTDIRFUNC&quot;, and &quot;GLOB_MAGCHAR&quot; flags have not been implemented in the Perl version because they involve more complex interaction with the underlying C structures.</p>
<p>The following flag has been added in the Perl implementation for csh compatibility:</p>
<dl> 
<dt>&quot;GLOB_ALPHASORT&quot;</dt> 
<dd>If &quot;GLOB_NOSORT&quot; is not in effect, sort filenames is alphabetical order (case does not matter) rather than in ASCII order.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<p><b>bsd_glob()</b> returns a list of matching paths, possibly zero length. If an error occurred, &amp;File::Glob::GLOB_ERROR will be non-zero and $! will be set. &amp;File::Glob::GLOB_ERROR is guaranteed to be zero if no error occurred, or one of the following values otherwise:</p>
<dl> 
<dt>&quot;GLOB_NOSPACE&quot;</dt> 
<dd>An attempt to allocate memory failed.</dd> 
<dt>&quot;GLOB_ABEND&quot;</dt> 
<dd>The glob was stopped because an error was encountered.</dd>
</dl>
<p>In the case where <b>bsd_glob()</b> has found some matching paths, but is interrupted by an error, it will return a list of filenames <b>and</b> set &amp;File::Glob::ERROR.</p>
<p>Note that <b>bsd_glob()</b> deviates from POSIX and FreeBSD <b><a href="/docs/linux/man/3-glob/">glob</a></b>(3) behaviour by not considering &quot;ENOENT&quot; and &quot;ENOTDIR&quot; as errors - <b>bsd_glob()</b> will continue processing despite those errors, unless the &quot;GLOB_ERR&quot; flag is set.</p>
<p>Be aware that all filenames returned from File::Glob are tainted.</p> <h2>NOTES</h2>
<ul> <li>If you want to use multiple patterns, e.g. &quot;bsd_glob(&quot;a* b*&quot;)&quot;, you should probably throw them in a set as in &quot;bsd_glob(&quot;{a*,b*}&quot;)&quot;. This is because the argument to <b>bsd_glob()</b> isn't subjected to parsing by the C shell. Remember that you can use a backslash to escape things.</li> <li>On DOSISH systems, backslash is a valid directory separator character. In this case, use of backslash as a quoting character (via GLOB_QUOTE) interferes with the use of backslash as a directory separator. The best (simplest, most portable) solution is to use forward slashes for directory separators, and backslashes for quoting. However, this does not match &quot;normal practice&quot; on these systems. As a concession to user expectation, therefore, backslashes (under GLOB_QUOTE) only quote the glob metacharacters '[', ']', '{', '}', '-', '~', and backslash itself. All other backslashes are passed through unchanged.</li> <li>Win32 users should use the real slash. If you really want to use backslashes, consider using Sarathy's File::DosGlob, which comes with the standard Perl distribution.</li>
</ul> <h2>SEE ALSO</h2>
<p>&quot;glob&quot; in perlfunc, <b><a href="/docs/linux/man/3-glob/">glob</a></b>(3)</p> <h2>AUTHOR</h2>
<p>The Perl interface was written by Nathan Torkington &lt;gnat@frii.com&gt;, and is released under the artistic license. Further modifications were made by Greg Bacon &lt;gbacon@cs.uah.edu&gt;, Gurusamy Sarathy &lt;gsar@activestate.com&gt;, and Thomas Wegner &lt;wegner_thomas@yahoo.com&gt;. The C glob code has the following copyright:</p>
<p>Copyright (c) 1989, 1993 The Regents of the University of California. All rights reserved.</p>
<p>This code is derived from software contributed to Berkeley by Guido van Rossum.</p>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<dl> 
<dt>1.</dt> 
<dd>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</dd> 
<dt>2.</dt> 
<dd>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</dd> 
<dt>3.</dt> 
<dd>Neither the name of the University nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</dd>
</dl>
<p>THIS SOFTWARE IS PROVIDED BY THE REGENTS AND CONTRIBUTORS &quot;AS IS&quot; AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL THE REGENTS OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
