---
title: "ldbash(1)"
name: "ldbash"
section: "1"
letter: "l"
url: "/docs/linux/man/1-ldbash/"
description: "ldbash – Dynamic loader for libbash(7) libraries."
---

<p><code>ldbash</code> – Dynamic loader for libbash(7) libraries.</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>ldbash</code></td> <td>[<code>-h</code> | <code>--help</code>]</td> </tr>
</table><table> <tr> <td><code>ldbash</code></td> <td>[<code>-l</code> | <code>--list</code>]</td> </tr>
</table><table> <tr> <td><code>ldbash</code></td> <td>[<code>-L</code> | <code>--load</code> <var>lib,[lib] ...</var>]</td> </tr>
</table><table> <tr> <td><code>ldbash</code></td> <td>[<code>-U</code> | <code>--unload</code> <var>lib,[lib] ...</var>]</td> </tr>
</table><table> <tr> <td><code>ldbash</code></td> <td>[<code>-e</code> | <code>--externlist</code> <var>lib,[lib] ...</var>]</td> </tr>
</table><table> <tr> <td><code>ldbash</code></td> <td>[<code>--externlist-all</code>]</td> </tr>
</table><table> <tr> <td><code>ldbash</code></td> <td>[<code>--i</code> | <code>--internlista</code> <var>lib,[lib] ...</var>]</td> </tr>
</table><table> <tr> <td><code>ldbash</code></td> <td>[<code>--internlist-all</code>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>ldbash</code> is used to manipulate libbash(7) libraries. Its main function is to load specific library. It can also print list of available libraries, list functions each library exports, unload functions, etc.</p><p>In case of <code>--load</code> and <code>--unload</code> ,the output is intended to be passed to bash <i>eval</i> command.</p> <h2>Options</h2> <dl> 
<dt><code>-h</code> | <code>--help</code></dt> 
<dd>Print options summary</dd> 
<dt><code>-l</code> | <code>--list</code></dt> 
<dd>Display list of available libraries. The libraries names listed, may be passed as parameters to other invocations of <code>ldbash</code>. I.e. first you run <code>ldbash</code> <code>--list</code> to see what is available and then you may load it.</dd> 
<dt><code>-L</code> | <code>--load</code> <var>lib,[lib] ...</var></dt> 
<dd>Load given libraries - i.e. print string that should be passed to <i>eval</i> command. Usually the string contains various <i>source</i> commands. <p>Libraries that given libraries depend on are also loaded.</p> <p>Libraries only loaded if their dependencies are satisfied. Dependencies are resolved using ldbash.cache file, which is created by ldbashconfig(8).</p> </dd> 
<dt><code>-U</code> | <code>--unload</code> <var>lib,[lib] ...</var></dt> 
<dd>Unload given libraries, but <i>not</i> their dependencies. <p>The output should be passed to <i>eval</i> command (in the same manner as with <code>--load</code> ).</p> </dd> 
<dt><code>-e</code> | <code>--externlist</code> <var>lib,[lib] ...</var></dt> 
<dd>List all symbols that are exported by given libraries. Symbols are usually functions that given libraries implement.</dd> 
<dt><code>--externlist-all</code></dt> 
<dd>List all exported symbols of all available libraries. Symbols are usually functions that library implement.</dd> 
<dt><code>-i</code> | <code>--internlist</code> <var>lib,[lib] ...</var></dt> 
<dd>List all internal symbols (i.e. global variables/functions) of given libraries. This is intended mostly for developers that want to develop library of their own, and want to be sure that they don't override any already defined symbol.</dd> 
<dt><code>--internlist-all</code></dt> 
<dd>List all internal symbols of all available libraries. This is intended mostly for developers that want to develop library of their own, and want to be sure that they don't override any already defined symbol.</dd>
</dl> <h2>FILES</h2> <dl> 
<dt>/etc/ldbash.cache</dt> 
<dd>Cache file that contains information about libraries dependencies and list of exported symbols. See ldbashconfig((8)) for further details.</dd>
</dl> <h2>BUGS</h2>
<p>The script can't load libraries if their file name starts with ‘<code>-</code>’. (If someone uses file names that start with a ‘<code>-</code>’ he/she deserves it!)</p> <h2>AUTHORS</h2>
<p>Hai Zaar ⟨haizaar@gmail.com⟩ <br/> Gil Ran ⟨gil@ran4.net⟩</p> <h2>SEE ALSO</h2>
<p>libbash(7), ldbashconfig(8)</p>
