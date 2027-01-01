---
title: "Tk::IO(3)"
name: "tk-io"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk-io/"
description: "Tk::IO – high level interface to Tk's 'fileevent' mechanism"
---

<p>Tk::IO – high level interface to Tk's 'fileevent' mechanism</p> <h2>SYNOPSIS</h2>
<pre><code>  my $fh = Tk::IO-&gt;new(-linecommand =&gt; callback, -childcommand =&gt; callback);
  $fh-&gt;exec("command")
  $fh-&gt;wait
  $fh-&gt;kill</code></pre><h2>WARNING</h2>
<p>INTERFACES TO THIS MODULE MAY CHANGE AS PERL'S IO EVOLVES AND WITH PORT OF TK4.1</p> <h2>DESCRIPTION</h2>
<p>Tk::IO is now layered on perl's IO::Handle class. Interfaces have changed, and are still evolving.</p>
<p>In theory C methods which enable non-blocking IO as in earlier Tk-b* release(s) are still there. I have not changed them to use perl's additional Configure information, or tested them much.</p>
<p>Assumption is that <b>exec</b> is used to fork a child process and a callback is called each time a complete line arrives up the implied pipe.</p>
<p>&quot;line&quot; should probably be defined in terms of perl's input record separator but is not yet.</p>
<p>The -childcommand callback is called when end-of-file occurs.</p>
<p>$fh-&gt;<b>wait</b> can be used to wait for child process while processing other Tk events.</p>
<p>$fh-&gt;<b>kill</b> can be used to send signal to child process.</p> <h2>BUGS</h2>
<p>Still not finished. Idea is to use &quot;exec&quot; to emulate &quot;system&quot; in a non-blocking manner.</p>
