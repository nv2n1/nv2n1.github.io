---
title: "term_bind(3)"
name: "term_bind"
section: "3"
letter: "t"
url: "/docs/linux/man/3-term_bind/"
description: "term::receive::bind – Keyboard dispatch from terminals"
---

<p>term::receive::bind – Keyboard dispatch from terminals</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require term::receive::bind ?0.2?</p><p>term::receive::bind object ?map?</p><p>object map str cmd</p><p>object default cmd</p><p>object listen ?chan?</p><p>object unlisten ?chan?</p><p>object reset</p><p>object next char</p><p>object process str</p><p>object eof</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides a class for the creation of simple dispatchers from character sequences to actions. Internally each dispatcher is in essence a deterministic finite automaton with tree structure.</p> <h2>CLASS API</h2>
<p>The package exports a single command, the class command, enabling the creation of dispatcher instances. Its API is:</p>
<dl> 
<dt><b>term::receive::bind</b> <i>object</i> ?<i>map</i>?</dt> 
<dd>This command creates a new dispatcher object with the name <i>object</i>, initializes it, and returns the fully qualified name of the object command as its result. <p>The argument is a dictionary mapping from strings, i.e. character sequences to the command prefices to invoke when the sequence is found in the input stream.</p> </dd>
</dl> <h2>OBJECT API</h2>
<p>The objects created by the class command provide the methods listed below:</p>
<dl> 
<dt><i>object</i> <b>map</b> <i>str</i> <i>cmd</i></dt> 
<dd>This method adds an additional mapping from the string <i>str</i> to the action <i>cmd</i>. The mapping will take effect immediately should the processor be in a prefix of <i>str</i>, or at the next reset operation. The action is a command prefix and will be invoked with one argument appended to it, the character sequence causing the invokation. It is executed in the global namespace.</dd> 
<dt><i>object</i> <b>default</b> <i>cmd</i></dt> 
<dd>This method defines a default action <i>cmd</i> which will be invoked whenever an unknown character sequence is encountered. The command prefix is handled in the same as the regular action defined via method <b>map</b>.</dd> 
<dt><i>object</i> <b>listen</b> ?<i>chan</i>?</dt> 
<dd>This methods sets up a filevent listener for the channel with handle <i>chan</i> and invokes the dispatcher object whenever characters have been received, or EOF was reached. <p>If not specified <i>chan</i> defaults to <b>stdin</b>.</p> </dd> 
<dt><i>object</i> <b>unlisten</b> ?<i>chan</i>?</dt> 
<dd>This methods removes the filevent listener for the channel with handle <i>chan</i>. <p>If not specified <i>chan</i> defaults to <b>stdin</b>.</p> </dd> 
<dt><i>object</i> <b>reset</b></dt> 
<dd>This method resets the character processor to the beginning of the tree.</dd> 
<dt><i>object</i> <b>next</b> <i>char</i></dt> 
<dd>This method causes the character processor to process the character <i>c</i>. This may simply advance the internal state, or invoke an associated action for a recognized sequence.</dd> 
<dt><i>object</i> <b>process</b> <i>str</i></dt> 
<dd>This method causes the character processor to process the character sequence <i>str</i>, advancing the internal state and invoking action as necessary. This is a callback for <b>listen</b>.</dd> 
<dt><i>object</i> <b>eof</b></dt> 
<dd>This method causes the character processor to handle EOF on the input. This is currently no-op. This is a callback for <b>listen</b>.</dd>
</dl> <h2>NOTES</h2>
<p>The simplicity of the DFA means that it is not possible to recognize a character sequence with has a another recognized character sequence as its prefix.</p>
<p>In other words, the set of recognized strings has to form a <i>prefix code</i>.</p> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>term</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>character input, control, dispatcher, listener, receiver, terminal</p> <h2>CATEGORY</h2>
<p>Terminal control</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2006 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
