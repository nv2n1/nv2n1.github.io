---
title: "File::Basename(3)"
name: "file-basename"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-basename/"
description: "File::Basename – Parse file paths into directory, filename and suffix."
---

<p>File::Basename – Parse file paths into directory, filename and suffix.</p> <h2>SYNOPSIS</h2>
<pre><code>    use File::Basename;
    my ($name, $path, $suffix) = fileparse($fullname, @suffixlist);
    my $name = fileparse($fullname, @suffixlist);
    my $basename = basename($fullname, @suffixlist);
    my $dirname  = dirname($fullname);</code></pre><h2>DESCRIPTION</h2>
<p>These routines allow you to parse file paths into their directory, filename and suffix.</p>
<p><b>NOTE</b>: dirname() and basename() emulate the behaviours, and quirks, of the shell and C functions of the same name. See each function's documentation for details. If your concern is just parsing paths it is safer to use File::Spec's splitpath() and splitdir() methods.</p>
<p>It is guaranteed that</p>

<pre>    # Where $path_separator is / for Unix, \ for Windows, etc...
    dirname($path) . $path_separator . basename($path);
</pre>
<p>is equivalent to the original path for all systems but VMS.</p>
<dl> 
<dt>&quot;fileparse&quot;</dt> 
<dd> <pre>    my($filename, $dirs, $suffix) = fileparse($path);
    my($filename, $dirs, $suffix) = fileparse($path, @suffixes);
    my $filename                  = fileparse($path, @suffixes);
    </pre> <p>The fileparse() routine divides a file path into its $dirs, $filename and (optionally) the filename $suffix.</p> <p>$dirs contains everything up to and including the last directory separator in the $path including the volume (if applicable). The remainder of the $path is the $filename.</p>  <pre>     # On Unix returns (&quot;baz&quot;, &quot;/foo/bar/&quot;, &quot;&quot;)
     fileparse(&quot;/foo/bar/baz&quot;);
     # On Windows returns (&quot;baz&quot;, 'C:\foo\bar\', &quot;&quot;)
     fileparse('C:\foo\bar\baz');
     # On Unix returns (&quot;&quot;, &quot;/foo/bar/baz/&quot;, &quot;&quot;)
     fileparse(&quot;/foo/bar/baz/&quot;);
    </pre> <p>If @suffixes are given each element is a pattern (either a string or a &quot;qr//&quot;) matched against the end of the $filename. The matching portion is removed and becomes the $suffix.</p>  <pre>     # On Unix returns (&quot;baz&quot;, &quot;/foo/bar/&quot;, &quot;.txt&quot;)
     fileparse(&quot;/foo/bar/baz.txt&quot;, qr/\.[^.]*/);
    </pre> <p>If type is non-Unix (see &quot;fileparse_set_fstype&quot;) then the pattern matching for suffix removal is performed case-insensitively, since those systems are not case-sensitive when opening existing files.</p> <p>You are guaranteed that &quot;$dirs . $filename . $suffix&quot; will denote the same location as the original $path.</p> </dd> 
<dt>&quot;basename&quot;</dt> 
<dd> <pre>    my $filename = basename($path);
    my $filename = basename($path, @suffixes);
    </pre> <p>This function is provided for compatibility with the Unix shell command <a href="/docs/linux/man/1-basename/">basename</a>(1). It does <b>NOT</b> always return the file name portion of a path as you might expect. To be safe, if you want the file name portion of a path use fileparse().</p> <p>basename() returns the last level of a filepath even if the last level is clearly directory. In effect, it is acting like pop() for paths. This differs from fileparse()'s behaviour.</p>  <pre>    # Both return &quot;bar&quot;
    basename(&quot;/foo/bar&quot;);
    basename(&quot;/foo/bar/&quot;);
    </pre> <p>@suffixes work as in fileparse() except all regex metacharacters are quoted.</p>  <pre>    # These two function calls are equivalent.
    my $filename = basename(&quot;/foo/bar/baz.txt&quot;,  &quot;.txt&quot;);
    my $filename = fileparse(&quot;/foo/bar/baz.txt&quot;, qr/\Q.txt\E/);
    </pre> <p>Also note that in order to be compatible with the shell command, basename() does not strip off a suffix if it is identical to the remaining characters in the filename.</p> </dd> 
<dt>&quot;dirname&quot;</dt> 
<dd>This function is provided for compatibility with the Unix shell command <a href="/docs/linux/man/1-dirname/">dirname</a>(1) and has inherited some of its quirks. In spite of its name it does <b>NOT</b> always return the directory name as you might expect. To be safe, if you want the directory name of a path use fileparse(). <p>Only on VMS (where there is no ambiguity between the file and directory portions of a path) and AmigaOS (possibly due to an implementation quirk in this module) does dirname() work like fileparse($path), returning just the $dirs.</p>  <pre>    # On VMS and AmigaOS
    my $dirs = dirname($path);
    </pre> <p>When using Unix or MSDOS syntax this emulates the <a href="/docs/linux/man/1-dirname/">dirname</a>(1) shell function which is subtly different from how fileparse() works. It returns all but the last level of a file path even if the last level is clearly a directory. In effect, it is not returning the directory portion but simply the path one level up acting like chop() for file paths.</p> <p>Also unlike fileparse(), dirname() does not include a trailing slash on its returned path.</p>  <pre>    # returns /foo/bar.  fileparse() would return /foo/bar/
    dirname(&quot;/foo/bar/baz&quot;);
    # also returns /foo/bar despite the fact that baz is clearly a 
    # directory.  fileparse() would return /foo/bar/baz/
    dirname(&quot;/foo/bar/baz/&quot;);
    # returns '.'.  fileparse() would return 'foo/'
    dirname(&quot;foo/&quot;);
    </pre> <p>Under VMS, if there is no directory information in the $path, then the current default device and directory is used.</p> </dd> 
<dt>&quot;fileparse_set_fstype&quot;</dt> 
<dd> <pre>  my $type = fileparse_set_fstype();
  my $previous_type = fileparse_set_fstype($type);
    </pre> <p>Normally File::Basename will assume a file path type native to your current operating system (ie. /foo/bar style on Unix, \foo\bar on Windows, etc...). With this function you can override that assumption.</p> <p>Valid $types are &quot;MacOS&quot;, &quot;VMS&quot;, &quot;AmigaOS&quot;, &quot;OS2&quot;, &quot;RISCOS&quot;, &quot;MSWin32&quot;, &quot;DOS&quot; (also &quot;MSDOS&quot; for backwards bug compatibility), &quot;Epoc&quot; and &quot;Unix&quot; (all case-insensitive). If an unrecognized $type is given &quot;Unix&quot; will be assumed.</p> <p>If you've selected VMS syntax, and the file specification you pass to one of these routines contains a &quot;/&quot;, they assume you are using Unix emulation and apply the Unix syntax rules instead, for that function call only.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dirname/">dirname</a></b>(1), <b><a href="/docs/linux/man/1-basename/">basename</a></b>(1), File::Spec</p>
