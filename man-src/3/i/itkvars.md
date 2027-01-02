---
title: "itkvars(3)"
name: "itkvars"
section: "3"
letter: "i"
url: "/docs/linux/man/3-itkvars/"
description: "itkvars – variables used by [incr Tk]"
---

<p>itkvars – variables used by [incr Tk]</p>

 <h2>DESCRIPTION</h2>
<p>The following global variables are created and managed automatically by the <b>[incr Tk]</b> library. Except where noted below, these variables should normally be treated as read-only by application-specific code and by users.</p>
<dl> 
<dt><b>itk::library</b></dt> 
<dd>When an interpreter is created, <b>[incr Tk]</b> initializes this variable to hold the name of a directory containing the system library of <b>[incr Tk]</b> scripts. The initial value of <b>itk::library</b> is set from the ITK_LIBRARY environment variable if it exists, or from a compiled-in value otherwise. <p>When <b>[incr Tk]</b> is added to an interpreter, it executes the script &quot;init.itk&quot; in this directory. This script, in turn, looks for other script files with the name &quot;init.<i>xxx</i>&quot;. Mega-widget libraries will be automatically initialized if they install a script named &quot;init.<i>xxx</i>&quot; in this directory, where &quot;<i>xxx</i>&quot; is the name of the mega-widget library. For example, the <b>[incr Widgets]</b> library installs the script &quot;init.iwidgets&quot; in this directory. This script establishes the &quot;iwidgets&quot; namespace, and sets up autoloading for all <b>[incr Widgets]</b> commands.</p>  </dd>
</dl> <h2>KEYWORDS</h2>
<p>itcl, itk, variables</p>
