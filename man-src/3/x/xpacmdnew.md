---
title: "xpacmdnew(3)"
name: "xpacmdnew"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xpacmdnew/"
description: "XPACmdNew – create a new XPA public access point for commands"
---

<p><b>XPACmdNew - create a new XPA public access point for commands</b></p> <h2>SYNOPSIS</h2>
<pre><code>  #include &lt;xpa.h&gt;
  XPA XPACmdNew(char *class, char *name);</code></pre><h2>DESCRIPTION</h2>
<p>Create a new XPA public access point for commands that will share a common identifier class:name. Enter this access point into the XPA name server, so that it can be accessed by external processes. <i>XPACmdNew()</i> returns an XPA struct.</p>
<p>It often is more convenient to have one public access point that can manage a number of commands, rather than having individual access points for each command. For example, it is easier to command the ds9 image display using:</p>

<pre>  echo &quot;colormap I8&quot;   | xpaset ds9
  echo &quot;scale log&quot;     | xpaset ds9
  echo &quot;file foo.fits&quot; | xpaset ds9
</pre>
<p>then to use:</p>

<pre>  echo &quot;I8&quot;       | xpaset ds9_colormap
  echo &quot;log&quot;      | xpaset ds9_scale
  echo &quot;foo.fits&quot; | xpaset ds9_file
</pre>
<p>In the first case, the commands remain the same regardless of the target XPA name. In the second case, the command names must change for each instance of ds9. That is, if a second instance of ds9 called DS9 were running, it would be commanded either as:</p>

<pre>  echo &quot;colormap I8&quot;   | xpaset DS9
  echo &quot;scale log&quot;     | xpaset DS9
  echo &quot;file foo.fits&quot; | xpaset DS9
</pre>
<p>or as:</p>

<pre>  echo &quot;I8&quot;       | xpaset DS9_colormap
  echo &quot;log&quot;      | xpaset DS9_scale
  echo &quot;foo.fits&quot; | xpaset DS9_file
</pre>
<p>Thus, in cases where a program is going to manage many commands, it generally is easier to define them as commands associated with the <i>XPACmdNew()</i> routine, rather than as separate access points using <i>XPANew()</i>.</p>
<p>When <i>XPACmdNew()</i> is called, only the class:name identifier is specified. Each sub-command is subsequently defined using the <i>XPACmdAdd()</i> routine.</p> <h2>SEE ALSO</h2>
<p>See xpa(n) for a list of XPA help pages</p>
