---
title: "printWAIT(3)"
name: "printwait"
section: "3"
letter: "p"
url: "/docs/linux/man/3-printwait/"
description: "messages – libbash library that implements a set of functions to print standard status messages"
---

<p><code>messages</code> – libbash library that implements a set of functions to print standard status messages</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><code>printOK</code></dt> 
<dd>[indent]</dd> 
<dt><code>printFAIL</code></dt> 
<dd>[indent]</dd> 
<dt><code>printNA</code></dt> 
<dd>[indent]</dd> 
<dt><code>printATTN</code></dt> 
<dd>[indent]</dd> 
<dt><code>printWAIT</code></dt> 
<dd>[indent]</dd>
</dl><h2>DESCRIPTION</h2> <h3>General</h3>
<p><code>messages</code> is a collection of functions to print standard status messages - those [ OK ] and [FAIL] messages you see during Linux boot process.</p><p>The function list:</p> <dl> 
<dt><b>printOK</b></dt> 
<dd>Prints a standard [ OK ] message (green)</dd> 
<dt><b>printFAIL</b></dt> 
<dd>Prints a standard [FAIL] message (red)</dd> 
<dt><b>printNA</b></dt> 
<dd>Prints a standard [ N/A] message (yellow)</dd> 
<dt><b>printATTN</b></dt> 
<dd>Prints a standard [ATTN] message (yellow)</dd> 
<dt><b>printWAIT</b></dt> 
<dd>Prints a standard [WAIT] message (yellow)</dd>
</dl> <p>Detailed interface description follows.</p> <h3>indent</h3>
<p>Column to move to before printing.</p>
<p>Default indent is calculated as TTY_WIDTH-10. If current tty width can not be determined (for example, in case of serial console), it defaults to 80, so default indent is 80-10=10</p> <h2>FUNCTIONS DESCRIPTIONS</h2> <h3><code>printOK</code> [<var>indent</var>]</h3>
<p>Prints a standard [ OK ] message (green)</p> <h3><code>printFAIL</code> [<var>indent</var>]</h3>
<p>Prints a standard [FAIL] message (red)</p> <h3><code>printNA</code> [<var>indent</var>]</h3>
<p>Prints a standard [ N/A] message (yellow)</p> <h3><code>printATTN</code> [<var>indent</var>]</h3>
<p>Prints a standard [ATTN] message (yellow)</p> <h3><code>printWAIT</code> [<var>indent</var>]</h3>
<p>Prints a standard [WAIT] message (yellow)</p> <h2>EXAMPLES</h2>
<p>Run a program named MyProg, and report it's success or failure:</p> <pre>echo -n 'Running MyProg...'
printWAIT
if MyProg ; then
	printOK
else
	printFAIL
fi</pre> <h2>AUTHORS</h2>
<p>Hai Zaar ⟨haizaar@haizaar.com⟩ <br/> Gil Ran ⟨gil@ran4.net⟩</p> <h2>SEE ALSO</h2>
<p>ldbash(1), libbash(1)</p>
