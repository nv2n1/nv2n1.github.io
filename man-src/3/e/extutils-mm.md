---
title: "ExtUtils::MM(3)"
name: "extutils-mm"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extutils-mm/"
description: "ExtUtils::MM – OS adjusted ExtUtils::MakeMaker subclass"
---

<p>ExtUtils::MM – OS adjusted ExtUtils::MakeMaker subclass</p> <h2>SYNOPSIS</h2>
<pre><code>  require ExtUtils::MM;
  my $mm = MM-&gt;new(...);</code></pre><h2>DESCRIPTION</h2>
<p><b>FOR INTERNAL USE ONLY</b></p>
<p>ExtUtils::MM is a subclass of ExtUtils::MakeMaker which automatically chooses the appropriate OS specific subclass for you (ie. ExtUtils::MM_Unix, etc...).</p>
<p>It also provides a convenient alias via the MM class (I didn't want MakeMaker modules outside of ExtUtils/).</p>
<p>This class might turn out to be a temporary solution, but MM won't go away.</p>
