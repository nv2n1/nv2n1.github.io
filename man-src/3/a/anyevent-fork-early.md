---
title: "AnyEvent::Fork::Early(3)"
name: "anyevent-fork-early"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-fork-early/"
description: "AnyEvent::Fork::Early – avoid having to exec another perl interpreter"
---

<p>AnyEvent::Fork::Early – avoid having to exec another perl interpreter</p> <h2>SYNOPSIS</h2>
<pre><code>   # only usable in the main program, and must be called
   # as early as possible
   #!/usr/bin/perl
   use AnyEvent::Fork::Early;
   # now you can do other stuff</code></pre><h2>DESCRIPTION</h2>
<p>AnyEvent::Fork normally spawns a new perl process by executing the perl binary. It does this because it is the only way to get a &quot;clean state&quot;, as the program using it might have loaded modules that are not fork friendly (event loops, X11 interfaces and so on).</p>
<p>However, in some cases, there is no external perl interpreter to execute, for example, when you use App::Staticperl or PAR::Packer to embed perl into another program, and that program runs on another system without perl installed.</p>
<p>And anyway, forking would still be more efficient, if it were possible.</p>
<p>And, as you hopefully guessed, this module makes this possible - it must be run by the main program (i.e. to cannot be used in a module), and as early as possible. How early? Well, early enough so that any other modules can still be loaded and used, that is, before modules such as AnyEvent or Gtk2 are being initialised.</p>
<p>Upon &quot;use&quot;'ing the module, the process is forked, and the resulting process is used as a template process for &quot;new&quot; and &quot;new_exec&quot;, so everything should just work out.</p>
<p>Please resist the temptation to delay &quot;use&quot;ing this module to preload more modules that could be useful for your own purposes, see AnyEvent::Fork::Template for that.</p> <h2>AUTHOR</h2>
<pre> Marc Lehmann &lt;schmorp@schmorp.de&gt;
 http://home.schmorp.de/
</pre>
