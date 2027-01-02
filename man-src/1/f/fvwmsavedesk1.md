---
title: "FvwmSaveDesk1(1)"
name: "fvwmsavedesk1"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fvwmsavedesk1/"
description: "FvwmSaveDesk – another FVWM desktop-layout saving module"
---

<p>FvwmSaveDesk – another FVWM desktop-layout saving module</p> <h2>SYNOPSIS</h2>
<pre><code>FvwmSaveDesk is spawned by fvwm, so no command line invocation will work.</code></pre><h2>DESCRIPTION</h2>
<p>When called, this module will attempt to save your current desktop layout as a fvwm function definition into the file <i>.fvwmdesk</i> in your home directory. The function is named <i>StartupFunction.</i> This Function can be called in Function <i>InitFunction</i> to startup all Programs on all Workspaces. If fvwm is compiled with the M4 option, you can include this file in <i>.fvmrc</i> else you have to insert this file by hand. Your applications must supply certain hints to the X window system. Emacs, for example, does not, so FvwmSaveDesk can't get any information from it.</p>
<p>Also, FvwmSaveDesk assumes that certain command line options are globally accepted by applications, which may not be the case.</p>
 <h2>SETUP IF FVWM IS COMPILED WITH THE M4 OPTION</h2>
<p>Fvwm has to be called with the option</p>
<p>-m4opt -I$HOME.</p>
<p>The first line in .fvwmrc should be</p>
<p>undefine(`include`),</p>
<p>to avoid problems. You can the include the file <i>.fvwmdesk</i> with</p>
<p>sinclude(`.fvwmdesk') .</p>
<p>Insert the following line into the Function <i>InitFunction</i></p>
<p>Function &quot;I&quot; StartupFunction</p>
<p>If you have GNU's m4 another possiblity is to compile fvwm with GNU_M4_OPTION_P and use</p>
<p>m4_include(`.fvwmdesk')m4_dnl</p>
<p>So you don't need to undefine `include'.</p>
 <h2>INVOCATION</h2>
<p>FvwmSaveDesk can be invoked by inserting the line 'Module FvwmSaveDesk' in the <i>.fvwmrc</i> file. This should be bound to a menu or mouse button or keystroke to invoke it later. Fvwm will search directory specified in the ModulePath configuration option to attempt to locate FvwmSaveDesk.</p>
 <h2>AUTHOR</h2>
<p>Carsten Paeth (calle@calle.in-berlin.de)</p>
<p>based on FvwmSave written by Robert Nation and Mr. Per Persson &lt;pp@solace.mh.se&gt; (Omnion on IRC)</p>
