---
title: "colorPrintN(3)"
name: "colorprintn"
section: "3"
letter: "c"
url: "/docs/linux/man/3-colorprintn/"
description: "colors – libbash library for setting tty colors."
---

<p><code>colors</code> – libbash library for setting tty colors.</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><code>colorSet</code></dt> 
<dd>⟨<var>color</var>⟩</dd> 
<dt><code>colorReset</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>colorPrint</code></dt> 
<dd>[⟨indent⟩] ⟨<var>color</var>⟩ ⟨<var>text</var>⟩</dd> 
<dt><code>colorPrintN</code></dt> 
<dd>[⟨indent⟩] ⟨<var>color</var>⟩ ⟨<var>text</var>⟩</dd>
</dl><h2>DESCRIPTION</h2> <h3>General</h3>
<p><code>colors</code> is a collection of functions that make it very easy to put colored text on tty.</p><p>The function list:</p> <dl> 
<dt><b>colorSet</b></dt> 
<dd>Sets the color of the prints to the tty to COLOR</dd> 
<dt><b>colorReset</b></dt> 
<dd>Resets current tty color back to normal</dd> 
<dt><b>colorPrint</b></dt> 
<dd>Prints TEXT in the color COLOR indented by INDENT (without adding a newline)</dd> 
<dt><b>colorPrintN</b></dt> 
<dd>The same as colorPrint, but trailing newline is added</dd>
</dl> <p>Detailed interface description follows.</p> <h3>Available colors:</h3> <dl> 
<dt><b>Green</b></dt> <dd style="width: auto;"> </dd> 
<dt><b>Red</b></dt> <dd style="width: auto;"> </dd> 
<dt><b>Yellow</b></dt> <dd style="width: auto;"> </dd> 
<dt><b>White</b></dt> <dd style="width: auto;"> </dd>
</dl> <p>The color parameter is non-case-sensitive (i.e. RED, red, ReD, and all the other forms are valid and are the same as Red).</p> <h2>FUNCTIONS DESCRIPTIONS</h2> <h3><code>colorSet</code> ⟨<var>color</var>⟩</h3>
<p>Sets the current printing color to <i>color</i>.</p> <h3><code>colorReset</code></h3>
<p>Resets current tty color back to normal.</p> <h3><code>colorPrint</code> [⟨<var>indent</var>⟩] ⟨<var>color</var>⟩</h3>
<p>Prints <i>text</i> using the color <i>color</i> indented by <i>indent</i> (without adding a newline).</p>
<p>Parameters:</p> <dl> 
<dt>⟨<var>indent</var>⟩</dt> 
<dd>The column to move to before start printing. This parameter is optional. If ommitted - start output from current cursor position.</dd> 
<dt>⟨<var>color</var>⟩</dt> 
<dd>The color to use.</dd> 
<dt>⟨<var>color</var>⟩</dt> 
<dd>The text to print.</dd>
</dl> <h3><code>colorPrintN</code> [⟨<var>indent</var>⟩] ⟨<var>color</var>⟩</h3>
<p>The same as colorPrint, except a trailing newline is added.</p> <h2>EXAMPLES</h2>
<p>Printing a green 'Hello World' with a newline:</p> <dl> 
<dt>Using colorSet:</dt> 
<dd> <p>$ colorSet green</p> <p>$ echo 'Hello World'</p> <p>$ colorReset</p> </dd> 
<dt>Using colorPrint:</dt> 
<dd> <p>$ colorPrint 'Hello World'; echo</p> </dd> 
<dt>Using colorPrintN:</dt> 
<dd> <p>$ colorPrintN 'Hello World'</p> </dd>
</dl> <h2>AUTHORS</h2>
<p>Hai Zaar ⟨haizaar@haizaar.com⟩ <br/> Gil Ran ⟨gil@ran4.net⟩</p> <h2>SEE ALSO</h2>
<p>ldbash(1), libbash(1)</p>
