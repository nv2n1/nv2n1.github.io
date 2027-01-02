---
title: "SHARYANTO::File::Util(3)"
name: "sharyanto-file-util"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sharyanto-file-util/"
description: "SHARYANTO::File::Util – File-related utilities"
---

<p>SHARYANTO::File::Util – File-related utilities</p> <h2>VERSION</h2>
<p>version 0.56</p> <h2>SYNOPSIS</h2>
<pre><code> use SHARYANTO::File::Util qw(file_exists l_abs_path dir_empty);
 print "file exists" if file_exists("/path/to/file/or/dir");
 print "absolute path = ", l_abs_path("foo");
 print "dir exists and is empty" if dir_empty("/path/to/dir");</code></pre> <h2>FUNCTIONS</h2>
<p>None are exported by default, but they are exportable.</p> <h3>file_exists($path) =&gt; BOOL</h3>
<p>This routine is just like the <b>-e</b> test, except that it assume symlinks with non-existent target as existing. If &quot;sym&quot; is a symlink to a non-existing target:</p>

<pre> -e &quot;sym&quot;             # false, Perl performs stat() which follows symlink
</pre>
<p>but:</p>

<pre> -l &quot;sym&quot;             # true, Perl performs lstat()
 -e _                 # false
</pre>
<p>This function performs the following test:</p>

<pre> !(-l &quot;sym&quot;) &amp;&amp; (-e _) || (-l _)
</pre> <h3>l_abs_path($path) =&gt; STR</h3>
<p>Just like <b>Cwd::abs_path()</b>, except that it will not follow symlink if $path is symlink (but it will follow symlinks for the parent paths).</p>
<p>Example:</p>

<pre> use Cwd qw(getcwd abs_path);
 say getcwd();              # /home/steven
 # s is a symlink to /tmp/foo
 say abs_path(&quot;s&quot;);         # /tmp/foo
 say l_abs_path(&quot;s&quot;);       # /home/steven/s
 # s2 is a symlink to /tmp
 say abs_path(&quot;s2/foo&quot;);    # /tmp/foo
 say l_abs_path(&quot;s2/foo&quot;);  # /tmp/foo
</pre>
<p>Mnemonic: l_abs_path -&gt; abs_path is analogous to lstat -&gt; stat.</p>
<p>Note: currently uses hardcoded &quot;/&quot; as path separator.</p> <h3>dir_empty($dir) =&gt; BOOL</h3>
<p>Will return true if $dir exists and is empty.</p>
<p>None are exported by default, but they are exportable.</p> <h2>FAQ</h2> <h3>Where is <b>file_empty()</b>?</h3>
<p>For checking if some path exists, is a regular file, and is empty (content is zero-length), you can simply use the &quot;-z&quot; filetest operator.</p> <h2>AUTHOR</h2>
<p>Steven Haryanto &lt;stevenharyanto@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013 by Steven Haryanto.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
