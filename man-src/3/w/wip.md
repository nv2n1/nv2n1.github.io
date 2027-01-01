---
title: "wip(3)"
name: "wip"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wip/"
description: "wip – Word Interpreter"
---

<p>wip – Word Interpreter</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require wip ?2.3?</p><p>package require snit ?1.4?</p><p>package require struct::set</p><p>::wip wipName engine arg...</p><p>def name</p><p>def name method_prefix</p><p>wipName option ?arg arg ...?</p><p>wip::dsl ?suffix?</p><p>wipName def name ?method_prefix?</p><p>wipName defl names</p><p>wipName defd dict</p><p>wipName deflva name...</p><p>wipName defdva (name method_prefix)...</p><p>wipName undefl names</p><p>wipName undefva name...</p><p>wipName unknown cmdprefix</p><p>wipName runl wordlist</p><p>wipName run word...</p><p>wipName run_next</p><p>wipName run_next_while acceptable</p><p>wipName run_next_until rejected</p><p>wipName run_next_if acceptable</p><p>wipName run_next_ifnot rejected</p><p>wipName next</p><p>wipName peek</p><p>wipName peekall</p><p>wipName insertl at wordlist</p><p>wipName replacel wordlist</p><p>wipName pushl wordlist</p><p>wipName addl wordlist</p><p>wipName insert at word...</p><p>wipName replace word...</p><p>wipName push word...</p><p>wipName add word...</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides a micro interpreter for lists of words. Domain specific languages based on this will have a bit of a Forth feel, with the input stream segmented into words and any other structuring left to whatever the language desired. Note that we have here in essence only the core dispatch loop, and no actual commands whatsoever, making this definitely only a Forth feel and not an actual Forth.</p>
<p>The idea is derived from Colin McCormack's <b>treeql</b> processor, modified to require less boiler plate within the command implementations, at the expense of, likely, execution speed. In addition the interface between processor core and commands is more complex too.</p> <h2>GENERAL BEHAVIOUR</h2>
<p>Word interpreters have a mappping from the names of the language commands they shall recognize to the methods in the engine to invoke for them, and possibly fixed arguments for these methods. This mapping is largely static, however it is possible to change it during the execution of a word list (= program).</p>
<p>At the time a language command is defined the word interpreter will use <b>snit</b>'s introspection capabilities to determine the number of arguments expected by the method of the egnine, and together with the number of fixed arguments supplied in the method prefix of the mapping it then knows how many arguments the language command is expecting. This is the command's <i>arity</i>. Variable-argument methods (i.e. with the last argument named <i>args</i>) are <i>not</i> allowed and will cause the word interpreter to throw an error at definition time.</p>
<p>Note that while I said <b>snit</b>'s abilities the engine object can be written in any way, as long as it understands the method <b>info args</b>, which takes a method name and returns the list of arguments for that method.</p>
<p>When executing a list of words (aka program) the first word is always taken as the name of a language command, and the next words as its arguments, per the <i>arity</i> of the command. Command and argument words are removed from the list and then associated method of the engine is executed with the argument words. The process then repeats using the then-first word of the list.</p>
<p>Note that the methods implementing the language commands may have full access to the list of words and are allowed to manipulate as they see fit.</p>
<dl> 
<dt>[1]</dt> 
<dd>This means, for example, that while we cannot specify variable-argument methods directly they can consume words after their fixed arguments before returning to the execution loop. This may be under the control of their fixed arguments.</dd> 
<dt>[2]</dt> 
<dd>Another possibility is the use of method <b>run_next</b> and its variants to execute commands coming after the current command, changing the order of execution.</dd> 
<dt>[3]</dt> 
<dd>Execution can be further changed by use of the program accessor methods which allow a command implementation to modify the remaining list of words (insert, replace, prepend, append words) without executing them immediately.</dd> 
<dt>[4]</dt> 
<dd>At last the basic <b>run</b> methods save and restore an existing list of words when used, enabling recursive use from within command implementations.</dd>
</dl> <h2>CLASS API</h2>
<p>The main command of the package is:</p>
<dl> 
<dt><b>::wip</b> <i>wipName</i> <i>engine</i> <i>arg</i>...</dt> 
<dd>The command creates a new word interpreter object with an associated global Tcl command whose name is <i>wipName</i>. If however the string <b>%AUTO%</b> was used as object name the package will generate its own unique name for the object. <p>The <i>engine</i> is the object the word interpreter will dispatch all recognized commands to, and the <i>arg</i>uments are a word list which defines an initial mapping from language words to engine methods.</p> <p>The recognized language of this word list is</p> </dd>
</dl> <dl> 
<dt><b>def</b> <i>name</i></dt> 
<dd>Defines <i>name</i> as command of the language, to be mapped to a method of the <i>engine</i> having the same name.</dd> 
<dt><b>def</b> <i>name</i> <i>method_prefix</i></dt> 
<dd>Defines <i>name</i> as command of the language, to be mapped to the method of the <i>engine</i> named in the <i>method_prefix</i>.</dd>
</dl> <p>The returned command may be used to invoke various operations on the object. It has the following general form:</p> <dl> 
<dt><b>wipName</b> <i>option</i> ?<i>arg arg ...</i>?</dt> 
<dd><i>Option</i> and the <i>arg</i>s determine the exact behavior of the command.</dd>
</dl> <p>The package additionally exports the command:</p>
<dl> 
<dt><b>wip::dsl</b> ?<i>suffix</i>?</dt> 
<dd>This command is for use within snit types which wish to use one or more wip interpreters as a component. Use within the type definition installs most of the boilerplate needed to setup and use a word interpreter. <p>It installs a component named <i>wip</i>, and a method <b>wip_setup</b> for initializing it. This method has to be called from within the constructor of the type using the word interpreter. If further installs a series of procedures which make the object API of the word interpreter directly available to the type's methods, without having to specify the component.</p> <p><i>Note</i> that this does and cannot install the language to interpret, i.e. the mapping from words to engine methods.</p> <p>It is possible to instantiate multiple word interpreter components within a type by using different suffices as arguments to the command. In that case the name of the component changes to ´wip_<b>$suffix</b>', the setup command becomes ´wip_<b>$suffix</b>_setup' and all the procedures also get the suffix ´_<b>$suffix</b>'.</p> </dd>
</dl> <h2>OBJECT API</h2>
<p>The following commands are possible for word interpreter objects:</p>
<dl> 
<dt><i>wipName</i> <b>def</b> <i>name</i> ?<i>method_prefix</i>?</dt> 
<dd>Defines a language command <i>name</i> and maps it to the method named in the engine's <i>method_prefix</i>. If the <i>method_prefix</i> name is not specified it is simply the name of the language command.</dd> 
<dt><i>wipName</i> <b>defl</b> <i>names</i></dt> 
<dd>Defines a series of language commands, specified through the list of <i>names</i>, all of which are mapped to engine methods of the same name.</dd> 
<dt><i>wipName</i> <b>defd</b> <i>dict</i></dt> 
<dd>Defines a series of language commands, specified through the dictionary <i>dict</i> of names and method prefixes.</dd> 
<dt><i>wipName</i> <b>deflva</b> <i>name</i>...</dt> 
<dd>As method <b>defl</b>, however the list of names is specified through multiple arguments.</dd> 
<dt><i>wipName</i> <b>defdva</b> (<i>name</i> <i>method_prefix</i>)...</dt> 
<dd>As method <b>defd</b>, however the dictionary of names and method prefixes is specified through multiple arguments.</dd> 
<dt><i>wipName</i> <b>undefl</b> <i>names</i></dt> 
<dd>Removes the named series of language commands from the mapping.</dd> 
<dt><i>wipName</i> <b>undefva</b> <i>name</i>...</dt> 
<dd>As method <b>undefl</b>, however the list of names is specified through multiple arguments.</dd> 
<dt><i>wipName</i> <b>unknown</b> <i>cmdprefix</i></dt> 
<dd>Sets the handler for unknown words to <i>cmdprefix</i>. This command prefix takes one argument, the current word, and either throws some error, or returns the result of executing the word, as defined by the handler. The default handler simply throws an error.</dd> 
<dt><i>wipName</i> <b>runl</b> <i>wordlist</i></dt> 
<dd>Treats the list of words in <i>wordlist</i> as a program and executes the contained command one by one. The result of the command executed last is returned as the result of this command. <p>The <i>wordlist</i> is stored in the object for access by the other <i>run</i>-methods, and the general program accessor methods (see below). A previously stored wordlist is saved during the execution of this method and restored before it returns. This enables the recursive execution of word lists within word lists.</p> </dd> 
<dt><i>wipName</i> <b>run</b> <i>word</i>...</dt> 
<dd>As method <b>runl</b>, however the list of words to execute is specified through multiple arguments.</dd> 
<dt><i>wipName</i> <b>run_next</b></dt> 
<dd>Low-level method. Determines the next word in the list of words, and its arguments, and then executes it. The result of the executed word is the result of this method. <p>Exposed for use within command implementations. The methods <b>run</b> and <b>runl</b> use it to execute words until their word list is exhausted.</p> </dd> 
<dt><i>wipName</i> <b>run_next_while</b> <i>acceptable</i></dt> 
<dd>Low-level method. Invokes the method <b>run_next</b> as long as the next word is in the set of <i>acceptable</i> words, and the program is not empty. The result of the command executed last is returned as the result of this command. <p>Exposed for use within command implementations to change the order of execution.</p> </dd> 
<dt><i>wipName</i> <b>run_next_until</b> <i>rejected</i></dt> 
<dd>Low-level method. Invokes the method <b>run_next</b> until the next word is in the set of <i>rejected</i> words, and the program is not empty. The result of the command executed last is returned as the result of this command. <p>Exposed for use within command implementations to change the order of execution.</p> </dd> 
<dt><i>wipName</i> <b>run_next_if</b> <i>acceptable</i></dt> 
<dd>Low-level method. Invokes the method <b>run_next</b> if the next word is in the set of <i>acceptable</i> words, and the program is not empty. The result of the command executed last is returned as the result of this command. <p>Exposed for use within command implementations to change the order of execution.</p> </dd> 
<dt><i>wipName</i> <b>run_next_ifnot</b> <i>rejected</i></dt> 
<dd>Low-level method. Invokes the method <b>run_next</b> if the next word is not in the set of <i>rejected</i> words, and the program is not empty. The result of the command executed last is returned as the result of this command. <p>Exposed for use within command implementations to change the order of execution.</p> </dd> 
<dt><i>wipName</i> <b>next</b></dt> 
<dd>Returns the next word in the programm. The word is also removed.</dd> 
<dt><i>wipName</i> <b>peek</b></dt> 
<dd>Returns the next word in the programm without removing it</dd> 
<dt><i>wipName</i> <b>peekall</b></dt> 
<dd>Returns the remaining programm in toto.</dd> 
<dt><i>wipName</i> <b>insertl</b> <i>at</i> <i>wordlist</i></dt> 
<dd>Basic programm accessor method. Inserts the specified <i>wordlist</i> into the program, just before the word at position <i>at</i>. Positions are counted from <b>zero</b>.</dd> 
<dt><i>wipName</i> <b>replacel</b> <i>wordlist</i></dt> 
<dd>Basic programm accessor method. Replaces the whole stored program with the specified <i>wordlist</i>.</dd> 
<dt><i>wipName</i> <b>pushl</b> <i>wordlist</i></dt> 
<dd>Program accessor method. The specified <i>wordlist</i> is added to the front of the remaining program. Equivalent to  </dd>
</dl> <pre>$wip insertl 0 $wordlist</pre> <dl> 
<dt><i>wipName</i> <b>addl</b> <i>wordlist</i></dt> 
<dd>Program accessor method. The specified <i>wordlist</i> is appended at the end of the remaining program. Equivalent to  </dd>
</dl> <pre>$wip insertl end $wordlist</pre> <dl> 
<dt><i>wipName</i> <b>insert</b> <i>at</i> <i>word</i>...</dt> 
<dd>Like method <b>insertl</b>, except the words are specified through multiple arguments.</dd> 
<dt><i>wipName</i> <b>replace</b> <i>word</i>...</dt> 
<dd>Like method <b>setl</b>, except the words are specified through multiple arguments.</dd> 
<dt><i>wipName</i> <b>push</b> <i>word</i>...</dt> 
<dd>Like method <b>pushl</b>, except the words are specified through multiple arguments.</dd> 
<dt><i>wipName</i> <b>add</b> <i>word</i>...</dt> 
<dd>Like method <b>addl</b>, except the words are specified through multiple arguments.</dd>
</dl> <h2>EXAMPLES</h2>
<p>No examples yet.</p> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>wip</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>interpreter, list, word</p> <h2>CATEGORY</h2>
<p>Programming tools</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2007-2010 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
