---

title: "ilasm(1)"
name: "ilasm"
section: "1"
letter: "i"
url: "/docs/linux/man/1-ilasm/"
description: "ilasm, ilasm2 – Mono IL assembler"
---

<p>ilasm, ilasm2 – Mono IL assembler</p> <h2>SYNOPSIS</h2>
<p>ilasm [option] [source-files]</p><p>ilasm2 [option] [source-files]</p><h2>DESCRIPTION</h2>
<p>ilasm is the Mono ILAsm assembler. You can pass one or more options to drive the compiler, and a set of source files.</p>
<p>Use <i>ilasm</i> to generate 1.0 assemblies and use <i>ilasm2</i> to assemble programs that use the 2.0 features (generics).</p>
<p>The Mono ILAsm assembler accepts options starting with / or - for mosted options.</p>
<p>The Mono ILAsm assembler generates images (.exe and .dll files) that contain CIL byte code that can be executed by any system that implemented a Common Language Infrastructure virtual machine.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>/output:&lt;file_name&gt;</b></dt> 
<dd>Specify the output file name.</dd> 
<dt><b>/exe</b></dt> 
<dd>Generate an exe</dd> 
<dt><b>/dll</b></dt> 
<dd>Generate a library</dd> 
<dt><b>/scan_only</b></dt> 
<dd>Just scan the IL code and display tokens.</dd> 
<dt><b>/show_tokens</b></dt> 
<dd>Show tokens as they are parsed.</dd> 
<dt><b>/show_method_def</b></dt> 
<dd>Display method information when a method is defined.</dd> 
<dt><b>/show_method_ref</b></dt> 
<dd>Display method information when a method is referenced</dd> 
<dt><b>/key:KEYFILE</b></dt> 
<dd>Strongname (sign) the output assembly using the key pair present in the specified strong name key file (snk). A full key pair is required (i.e. delay signing is done using a .publickey directive in the sources).</dd> 
<dt><b>/key:@CONTAINER</b></dt> 
<dd>Strongname (sign) the output assembly using the key pair present in the specified container.</dd> 
<dt><b>--about</b></dt> 
<dd>Display information about ilasm</dd> 
<dt><b>--version</b></dt> 
<dd>Display ilasm version</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-mono/">mono</a></b>(1), <b><a href="/docs/linux/man/1-mcs/">mcs</a></b>(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2004, 2007 Novell, Inc (http://www.novell.com)</p> <h2>MAILING LISTS</h2>
<p>Visit http://lists.ximian.com/mailman/listinfo/mono-devel-list for details.</p> <h2>WEB SITE</h2>
<p>Visit: http://www.mono-project.com for details</p>
