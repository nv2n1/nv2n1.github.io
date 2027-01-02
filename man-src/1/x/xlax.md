---
title: "xlax(1)"
name: "xlax"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xlax/"
description: "xlax – X window system program to send keyboard input to multiple windows"
---

<p>xlax – X window system program to send keyboard input to multiple windows</p> <h2>SYNOPSIS</h2>
<pre><code>xlax [-find] [-prefix string] [-toolkit options]</code></pre><h2>DESCRIPTION</h2>
<p><i>Xlax</i> is an X Window System program that will send keyboard input it receives to multiple selected windows. When run, <i>Xlax</i> will bring up its main window. There will be six buttons on it, &quot;Quit&quot;, &quot;Add Windows&quot;, &quot;Find xlax:&quot;, &quot;Send String&quot;, &quot;Paste&quot;, and &quot;Kill Window.&quot;</p>
<p>&quot;Quit&quot; will terminate <i>xlax</i> and &quot;Add windows&quot; will change the cursor to a cross-hair and allow the user to select any window on the screen by pressing a mouse button. The user will be able to continue selecting windows until either the <i>xlax</i> window or a window that has already been selected, is selected.</p>
<p>When a window is selected, its name will appear in the <i>xlax</i> window. Clicking the mouse on the window name will toggle whether that window should receive input. When the user types anywhere in the <i>xlax</i> window, those keystrokes will be sent to all selected windows.</p>
<p>&quot;Kill Window&quot; will allow the user to select a window and remove it from <i>xlax's</i> list (note: the user must click on the actual window, not the name that appears in <i>xlax).</i></p>
<p>There is a window to the right of each name, which may display text assigned to this window name. When &quot;Send String&quot; is selected, the specific string associated with each window will be sent to those windows. Clicking the first mouse button in this area will bring up a popup window that allows you to change the assigned text. Up to 150 characters are allowed. The software records all characters including backspace and carriage return, so there is no editing this field -- if you make a mistake, click on &quot;Clear&quot; to start over.</p>
<p>The &quot;Paste&quot; button sends the currently (or most recently) selected text to all active windows.</p>
<p>The &quot;Find xlax:&quot; button searches all X11 windows for those with a class hint that begins with &quot;xlax:&quot; (or alternately, a string specified by the user with the -prefix option). These windows are added automatically, and their sendstring is automatically set to whatever follows &quot;xlax:&quot; (or the alternate prefix value).</p>
<p>This tool tends to be useful for system administration tasks that require almost the same thing to be done in several different windows, but require some human intervention (e.g. some tape backups or building multiple servers). The string area is useful for machine or platform specific strings (such as machine names or machine type).</p>
 <h2>EXAMPLES</h2>
<p>This starts up three xterms, and then xlax automatically finds them.</p> <pre>example% xterm -xrm 'XTerm*allowSendEvents: true' -name xlax:string1 &amp;
[1] 555
example% xterm -xrm 'XTerm*allowSendEvents: true' -name xlax:string2 &amp;
[2] 556
example% xterm -xrm 'XTerm*allowSendEvents: true' -name xlax:string3 &amp;
[3] 557
example% xlax -find
</pre> <p>If you want more than one xlax, to automatically find different windows, specify a different prefix:</p> <pre>example% xterm -xrm 'XTerm*allowSendEvents: true' -name foo:string1 &amp;
[1] 555
example% xterm -xrm 'XTerm*allowSendEvents: true' -name foo:string2 &amp;
[2] 556
example% xterm -xrm 'XTerm*allowSendEvents: true' -name bar:string3 &amp;
[3] 557
example% xterm -xrm 'XTerm*allowSendEvents: true' -name bar:string3 &amp;
[4] 558
example% xlax -prefix foo: -find &amp;
[5] 559
example% xlax -prefix bar: -find &amp;
[6] 560
</pre>  <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>DISPLAY</b></dt> 
<dd>To get default host and display number.  </dd>
</dl> <h2>CAVEATS</h2>
<p>For <i>xlax</i> to work on an xterm, &quot;allowSendEvents&quot; must be enabled on the xterm. Note that this means that anyone can send keystrokes to that xterm, so this should not be run in an insecure or unmonitored environment.</p>
 <h2>BUGS</h2>
<p>Probably something, but nothing that comes to mind.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-xterm/">xterm</a>(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright 1992, Frank Adelstein.</p>
