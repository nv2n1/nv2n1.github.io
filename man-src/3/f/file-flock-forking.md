---
title: "File::Flock::Forking(3)"
name: "file-flock-forking"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-flock-forking/"
description: "File::Flock::Forking – The purpose of File::Flock::Forking is to change the implementation of File::Flock to handle locking on systems that do not hold locks across calls to fork()."
---

<pre> File::Flock::Forking - adjust File::Flock to handle fork()
</pre> <h2>SYNOPSIS</h2>
<pre><code> use File::Flock::Forking;
 use File::Flock;</code></pre><h2>DESCRIPTION</h2>
<p>The purpose of File::Flock::Forking is to change the implementation of File::Flock to handle locking on systems that do not hold locks across calls to <b>fork()</b>.</p>
<p>If you are using File::Flock or any module that uses File::Flock then and your program uses <b>fork()</b>, then you should import File::Flock::Forking before you import File::Flock or any module that uses File::Flock.</p>
<p>On most operating systems, File::Flock::Forking does nothing. On Solaris, it changes the behavior of File::Flock to be implemented by File::Flock::Subprocess.</p>
<p>You can also force it to use FIle::Flock::Subprocess by with</p>

<pre>        $ENV{FLOCK_FORKING_USE} = 'subprocess'
</pre>
<p>Or force it to use File::Flock with</p>

<pre>        $ENV{FLOCK_FORKING_USE} = 'flock'
</pre> <h2>LICENSE</h2>
<p>Copyright (C) 2013 Google, Inc. This module may be used/copied/etc on the same terms as Perl itself.</p>
