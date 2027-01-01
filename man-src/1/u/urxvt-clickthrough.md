---
title: "urxvt-clickthrough(1)"
name: "urxvt-clickthrough"
section: "1"
letter: "u"
url: "/docs/linux/man/1-urxvt-clickthrough/"
description: "clickthrough – make window \"transparent\" with respect to input events"
---

<p>clickthrough – make window &quot;transparent&quot; with respect to input events</p> <h2>SYNOPSIS</h2>
<pre><code>   # create a transparent non-interactable overlay
   urxvt -override-redirect -depth 32 -bg "[0]black" -clickthrough on -e top</code></pre><h2>DESCRIPTION</h2>
<p>This extension can toggle the terminal window between &quot;normal&quot; and &quot;clickthrough&quot; states. In the latter state, input events such as clicks will go &quot;through&quot; the window, as if it weren't there. This can be used to put a (preferably partially transparent) window in front of other windows and let clicks and other events go through the underlying window.</p>
<p>See &lt;https://shallowsky.com/blog/2017/Apr/06/&gt; for an example.</p>
<p>This extension is loaded automatically when the &quot;-clickthrough mode&quot; command line argument is given, and operates in one of three modes:</p>
<dl> 
<dt>&quot;disable&quot; (the default)</dt> 
<dd>In this mode, everything works normally and the OSC sequence is not active.</dd> 
<dt>&quot;on&quot;</dt> 
<dd>In this mode, events go through the window, and this can be toggled via an OSC sequence.</dd> 
<dt>&quot;off&quot;</dt> 
<dd>In this mode, events act normally, but this can be toggled via an OSC sequence.</dd>
</dl> <h3>OSC SEQUENCE</h3>
<p>When enabled, the OSC sequence &quot;777;clickthrough<i>mode</i>&quot; can be used to change the clickthrough mode. Example, switch it on, and then switch it off again:</p>

<pre>   printf '\033]777;clickthrough:on\007'
   printf '\033]777;clickthrough:off\007'
</pre> <h3>BUGS</h3>
<p>For this to work as expected, your window manager needs to support shaped windows fully, but most only have partial support. The only window manager known to handle this correctly is openbox 3.7.</p>
<p>A workaround is to also use &quot;-override-redirect&quot;.</p>
<p>In addition, input shapes don't seem to be well supported in Xorg, which sometimes does not generate the necessary events for window managers. This is currently being worked around in this extension by re-setting the input shape after every map event.</p>
