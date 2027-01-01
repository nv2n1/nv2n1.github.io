---
title: "Tk::Xrm(3)"
name: "tk-xrm"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk-xrm/"
description: "Tk::Xrm – X Resource/Defaults/Options routines that obey the rules."
---

<p>Tk::Xrm – X Resource/Defaults/Options routines that obey the rules.</p> <h2>SYNOPSIS</h2>
<pre><code>   use Tk;
   use Tk::Xrm;</code></pre><h2>DESCRIPTION</h2>
<p>Using this modules causes Tk's Option code to be replaced by versions which use routines from &lt;X11/Xresource.h&gt; - i.e. same ones every other X toolkit uses.</p>
<p>Result is that &quot;matching&quot; of name/Class with the options database follows the same rules as other X toolkits. This makes it more predictable, and makes it easier to have a single ~/.Xdefaults file which gives sensible results for both Tk and (say) Motif applications.</p> <h2>BUGS</h2>
<p>Currently <b>optionAdd</b>(<i>key</i> =&gt; <i>value</i>?, <i>priority</i>?) ignores optional priority completely and just does <b>XrmPutStringResource()</b>. Perhaps it should be more subtle and do <b>XrmMergeDatabases()</b> or <b>XrmCombineDatabase()</b>.</p>
<p>This version is a little slower than Tk's re-invention but there is more optimization that can be done.</p> <h2>SEE ALSO</h2>
<p>Tk::option</p> <h2>KEYWORDS</h2>
<p>database, option, priority, retrieve</p>
