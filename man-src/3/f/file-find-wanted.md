---
title: "File::Find::Wanted(3)"
name: "file-find-wanted"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-find-wanted/"
description: "File::Find::Wanted – More obvious wrapper around File::Find"
---

<p>File::Find::Wanted – More obvious wrapper around File::Find</p> <h2>VERSION</h2>
<p>Version 1.00</p> <h2>SYNOPSIS</h2>
<p>File::Find is a great module, except that it doesn't actually find anything. Its find() function walks a directory tree and calls a callback function. Unfortunately, the callback function is deceptively called "wanted", which implies that it should return a boolean saying whether you want the file. That's not how it works.</p><p>Most of the time you call find(), you just want to build a list of files. There are other modules that do this for you, most notably Richard Clamp's great File::Find::Rule, but in many cases, it's overkill, and you need to learn a new syntax.</p><p>With the "find_wanted" function, you supply a callback sub and a list of starting directories, but the sub actually should return a boolean saying whether you want the file in your list or not.</p><p>To get a list of all files ending in .jpg:</p><pre><code>    my @files = find_wanted( sub { -f &amp;&amp; /\.jpg$/ }, $dir );</code></pre><p>For a list of all directories that are not CVS or .svn:</p><pre><code>    my @files = find_wanted( sub { -d &amp;&amp; !/^(CVS|\.svn)$/ }, $dir ) );</code></pre><p>It's easy, direct, and simple.</p><h2>WHY DO THIS?</h2>
<p>The cynical may say &quot;that's just the same as doing this&quot;:</p>

<pre>    my @files;
    find( sub { push @files, $File::Find::name if -f &amp;&amp; /\.jpg$/ }, $dir );
</pre>
<p>Sure it is, but File::Find::Wanted makes it more obvious, and saves a line of code. That's worth it to me. I'd like it if <b>find_wanted()</b> made its way into the File::Find distro, but for now, this will do.</p> <h2>FUNCTIONS</h2> <h3>find_wanted( <i>&amp;wanted</i>, <i></i><i>@directories</i><i></i> )</h3>
<p>Descends through <i>@directories</i><i></i>, calling the <i>wanted</i> function as it finds each file. The function returns a list of all the files and directories for which the <i>wanted</i> function returned a true value.</p>
<p>This is just a wrapper around File::Find::find(). See File::Find for details on how to modify its behavior.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2005-2012 Andy Lester.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the Artistic License v2.0.</p>
