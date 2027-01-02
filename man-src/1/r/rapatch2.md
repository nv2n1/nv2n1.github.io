---
title: "rapatch2(1)"
name: "rapatch2"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rapatch2/"
description: "rapatch2 – binary patching utility"
---

<p><code>rapatch2</code> – binary patching utility</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>rapatch2</code></td> <td>[<code>-psRqv</code>] [<var>patchfile</var>] [<var>targetfile</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>A utility for applying binary patches to files using a human-friendly text format.</p>
<p>The patches must be written in a file using the following syntax:</p> <pre>^# -&gt; comments
! -&gt; execute command
OFFSET { code block }
OFFSET &quot;string&quot;
OFFSET 01020304
OFFSET : assembly
+ {code}|&quot;str&quot;|0210|: asm</pre> <h2>OPTIONS</h2>
<dl> 
<dt><code>-p</code> <var>N</var></dt> 
<dd>Patch level, skip N directories</dd> 
<dt><code>-R</code></dt> 
<dd>Reverse patch</dd> 
<dt><code>-s</code></dt> 
<dd>Sandbox mode, disable scripts and r2 command execution</dd> 
<dt><code>-q</code></dt> 
<dd>Be quiet</dd> 
<dt><code>-v</code></dt> 
<dd>Show version</dd>
</dl> <h2>ENVIRONMENT</h2>
<p>rapatch2 does not use any environment variables.</p> <h2>EXAMPLES</h2>
<p>Generate a patch using radiff2 and apply it with rapatch2:</p>
<p> <br/> $ radiff2 -u bin1 bin2 &gt; patch <br/> $ rapatch2 -p 1 &lt; patch</p>
<p>Patch a specific file:</p>
<p> <br/> $ rapatch2 bin1 patch</p>
<p>Create a simple patch file manually:</p>
<p> <br/> $ cat &gt; mypatch.r2 <br/> 0x100 &quot;Hello World&quot; <br/> 0x200 9090 <br/> 0x300 : nop <br/> ^D <br/> $ rapatch2 target_binary mypatch.r2</p> <h2>SEE ALSO</h2>
<p>radare2(1) radiff2(1)</p> <h2>AUTHORS</h2>
<p>Written by pancake &lt;pancake@nopcode.org&gt;.</p>
