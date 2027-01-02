---
title: "scheme48(1)"
name: "scheme48"
section: "1"
letter: "s"
url: "/docs/linux/man/1-scheme48/"
description: "scheme48 – a Scheme interpreter"
---

<p>scheme48 – a Scheme interpreter</p> <h2>SYNOPSIS</h2>
<pre><code>scheme48 [-i image] [-h heapsize] [-a argument]</code></pre><h2>DESCRIPTION</h2>
<p><b>scheme48</b> is an implementation of the Scheme programming language as described in the <i>Revised^5 Report on the Algorithmic Language Scheme.</i> A runnable system requires two parts, an executable program that implements the Scheme 48 virtual machine, and an image that is used to initialize the store of the virtual machine. <b>scheme48</b> is a shell script that starts the virtual machine with an image that runs in a Scheme command loop.</p>
<p>The <b>scheme48</b> command loop reads Scheme expressions, evaluates them, and prints their results. It also executes commands, which are identified by an initial comma character. Type the command <i>,help</i> to receive a list of available commands.</p>
<p>The meaning of the <b>-h</b> option depends on the type of garbage collector that was chosen at configuration time. If <i>heapsize</i> is a positive number, it specifies the number of words that can be live at any given time. One word is four bytes. Cons cells are currently 3 words, so if you want to make sure you can allocate, say, a million cons cells, you should specify <b>-h</b> 3000000 (actually a little more, to account for the initial heap image and breathing room).</p>
<p>If you specify a maximum smaller than the memory needed to load the image file, the maximum is increased accordingly and a message is written to the console.</p>
<p>For the BIBOP garbage collector, <i>heapsize</i> may be 0. This means the heap will possibly keep growing until your system runs out of memory. Because of this risk, a warning message is written to the console if you specify <b>-h</b> 0.</p>
<p>The <i>,dump</i> and <i>,build</i> commands put heap images in files. The <b>-i</b> option causes the initial heap image to be taken from file <i>image</i>. The <b>-a</b> option causes a list of strings to be passed as the argument to an image generated using the <i>,build</i> command. The first argument to <i>,build</i> is a procedure that is passed the arguments following <b>-a</b> and which should return an integer (which is the return value of the Scheme 48 process).</p>

<pre>     &gt; ,build (lambda (a) (display a) (newline) 0) foo.image
     &gt; ,exit
     $ scheme48 -i foo.image -a mumble
     mumble
     $ </pre>
 <h2>FILES</h2>
<dl> 
<dt><b>/usr/lib/scheme48-1.9.2/scheme48vm</b></dt> 
<dd>the virtual machine.</dd> 
<dt><b>/usr/lib/scheme48-1.9.2/scheme48.image</b></dt> 
<dd>the default image.</dd>
</dl>
