---
title: "Cwd(3)"
name: "cwd"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cwd/"
description: "Cwd – get pathname of current working directory"
---

<p>Cwd – get pathname of current working directory</p> <h2>SYNOPSIS</h2>
<pre><code>    use Cwd;
    my $dir = getcwd;
    use Cwd 'abs_path';
    my $abs_path = abs_path($file);</code></pre><h2>DESCRIPTION</h2>
<p>This module provides functions for determining the pathname of the current working directory. It is recommended that getcwd (or another *<b>cwd()</b> function) be used in <i>all</i> code to ensure portability.</p>
<p>By default, it exports the functions <b>cwd()</b>, <b>getcwd()</b>, <b>fastcwd()</b>, and <b>fastgetcwd()</b> (and, on Win32, <b>getdcwd()</b>) into the caller's namespace.</p> <h3>getcwd and friends</h3>
<p>Each of these functions are called without arguments and return the absolute path of the current working directory.</p>
<dl> 
<dt>getcwd</dt> 
<dd> <pre>    my $cwd = getcwd();
    </pre> <p>Returns the current working directory. On error returns &quot;undef&quot;, with $! set to indicate the error.</p> <p>Exposes the POSIX function <b><a href="/docs/linux/man/3-getcwd/">getcwd</a></b>(3) or re-implements it if it's not available.</p> </dd> 
<dt>cwd</dt> 
<dd> <pre>    my $cwd = cwd();
    </pre> <p>The <b>cwd()</b> is the most natural form for the current architecture. For most systems it is identical to `pwd` (but without the trailing line terminator).</p> </dd> 
<dt>fastcwd</dt> 
<dd> <pre>    my $cwd = fastcwd();
    </pre> <p>A more dangerous version of <b>getcwd()</b>, but potentially faster.</p> <p>It might conceivably <b>chdir()</b> you out of a directory that it can't <b>chdir()</b> you back into. If fastcwd encounters a problem it will return undef but will probably leave you in a different directory. For a measure of extra security, if everything appears to have worked, the <b>fastcwd()</b> function will check that it leaves you in the same directory that it started in. If it has changed it will &quot;die&quot; with the message &quot;Unstable directory path, current directory changed unexpectedly&quot;. That should never happen.</p> </dd> 
<dt>fastgetcwd</dt> 
<dd> <pre>  my $cwd = fastgetcwd();
    </pre> <p>The <b>fastgetcwd()</b> function is provided as a synonym for <b>cwd()</b>.</p> </dd> 
<dt>getdcwd</dt> 
<dd> <pre>    my $cwd = getdcwd();
    my $cwd = getdcwd('C:');
    </pre> <p>The <b>getdcwd()</b> function is also provided on Win32 to get the current working directory on the specified drive, since Windows maintains a separate current working directory for each drive. If no drive is specified then the current drive is assumed.</p> <p>This function simply calls the Microsoft C library <b>_getdcwd()</b> function.</p> </dd>
</dl> <h3>abs_path and friends</h3>
<p>These functions are exported only on request. They each take a single argument and return the absolute pathname for it. If no argument is given they'll use the current working directory.</p>
<dl> 
<dt>abs_path</dt> 
<dd> <pre>  my $abs_path = abs_path($file);
    </pre> <p>Uses the same algorithm as <b>getcwd()</b>. Symbolic links and relative-path components (&quot;.&quot; and &quot;..&quot;) are resolved to return the canonical pathname, just like <b><a href="/docs/linux/man/3-realpath/">realpath</a></b>(3). On error returns &quot;undef&quot;, with $! set to indicate the error.</p> </dd> 
<dt>realpath</dt> 
<dd> <pre>  my $abs_path = realpath($file);
    </pre> <p>A synonym for <b>abs_path()</b>.</p> </dd> 
<dt>fast_abs_path</dt> 
<dd> <pre>  my $abs_path = fast_abs_path($file);
    </pre> <p>A more dangerous, but potentially faster version of abs_path.</p> </dd>
</dl> <h3>$ENV{PWD}</h3>
<p>If you ask to override your <b>chdir()</b> built-in function,</p>

<pre>  use Cwd qw(chdir);
</pre>
<p>then your PWD environment variable will be kept up to date. Note that it will only be kept up to date if all packages which use chdir import it from Cwd.</p> <h2>NOTES</h2>
<ul> <li>Since the path separators are different on some operating systems ('/' on Unix, ':' on MacPerl, etc...) we recommend you use the File::Spec modules wherever portability is a concern.</li> <li>Actually, on Mac OS, the getcwd(), fastgetcwd() and fastcwd() functions are all aliases for the cwd() function, which, on Mac OS, calls `pwd`. Likewise, the abs_path() function is an alias for fast_abs_path().</li>
</ul> <h2>AUTHOR</h2>
<p>Maintained by perl5-porters &lt;<i>perl5-porters@perl.org</i>&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 by the Perl 5 Porters. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>Portions of the C code in this library are copyright (c) 1994 by the Regents of the University of California. All rights reserved. The license on this code is compatible with the licensing of the rest of the distribution - please see the source code in <i>Cwd.xs</i> for the details.</p> <h2>SEE ALSO</h2>
<p>File::chdir</p>
