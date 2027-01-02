---
title: "ellcc.xemacs21(1)"
name: "ellcc-xemacs21"
section: "1"
letter: "e"
url: "/docs/linux/man/1-ellcc-xemacs21/"
description: "ellcc – Program to compile an emacs dynamic module"
---

<p>ellcc – Program to compile an emacs dynamic module</p> <h2>SYNOPSIS</h2>
<pre><code>ellcc [--mode={compile,link,init,verbose}] [--mod-name=NAME] [--mod-title=TITLE] [--mod-version=VERSION] [Any compiler command line args]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>ellcc</b>, command. This manual page was written for the Debian GNU/Linux distribution because the original program does not have a manual page.</p>
<p>The following is taken directly from the comments in the source.</p>
<p>Here's the scoop. We would really like this to be a shell script, but the various Windows platforms don't have reliable scripting that suits our needs. We don't want to rely on perl or some other such language so we have to roll our own executable to act as a front-end for the compiler.</p>
<p>This program is used to invoke the compiler, the linker and to generate the module specific documentation and initialization code. We assume we are in 'compile' mode unless we encounter an argument which tells us that we're not. We take all arguments and pass them on directly to the compiler, except for a few which are specific to this program:</p>
<p>The idea is that Makefiles will use ellcc as the compiler for making dynamic Emacs modules, and life should be as simple as:</p>
<p> <br/> make CC=ellcc LD='ellcc --mode=link'</p>
<p>The only additional requirement is an entry in the Makefile to produce the module initialization file, which will usually be something along the lines of:</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--mode=VALUE</b></dt> 
<dd>This sets the program mode. VALUE can be one of compile, link, init or verbose.</dd> 
<dt><b>--mod-name=NAME</b></dt> 
<dd>Sets the module name to the string NAME.</dd> 
<dt><b>--mod-title=TITLE</b></dt> 
<dd>Sets the module title to the string TITLE.</dd> 
<dt><b>--mod-version=VERSION</b></dt> 
<dd>Sets the module version to the string VER.</dd>
</dl> <h2>EXAMPLE</h2>
<p>modinit.c: $(SRCS)
<br/> ellcc --mode=init --mod-name=
<br/> --mod-title=
<br/> -o $@ $(SRCS)
<br/>
See the samples for more details.</p> <h2>AUTHOR</h2>
<p>This manual page was written by James LewisMoss &lt;dres@debian.org&gt;, for the Debian GNU/Linux system (but may be used by others).</p>
