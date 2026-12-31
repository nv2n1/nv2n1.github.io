---

title: "pto_lensstack(1)"
name: "pto_lensstack"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pto_lensstack/"
description: "pto_lensstack – modify assigned lenses and stack in pto files"
---

<p>pto_lensstack – modify assigned lenses and stack in pto files</p> <h2>SYNOPSIS</h2>
<pre><code>pto_lensstack [options] input.pto</code></pre><h2>DESCRIPTION</h2>
<p><b>pto_lensstack</b> can manipulate lenses and stacks in Hugin .pto project files. This is intended for use in scripting.</p> <h2>USAGE</h2>
<pre>   pto_lensstack --output=output.pto --new-lens|--new-stack|--change-lens|--change-stack images input.pto
</pre> <h2>OPTIONS</h2>
<dl> 
<dt><b>--new-lens</b></dt> 
 
<dt><b>--new-stack</b></dt> 
<dd>For assigned a new lens or stack to an image provide a list of image numbers. The counting starts with zero. Several images can be given at same time. Separate them with a comma. <p>Examples: <br/> pto_lensstack --new-lens i1,i3 input.pto <br/> pto_lensstack --new-stack i2,i4 input.pto</p> <p>will assign a new lens to image 1 and 3 and a new stack to images 2 and 4.</p> </dd> 
<dt><b>--change-lens</b></dt> 
 
<dt><b>--change-stack</b></dt> 
<dd>For changing the lens or the stack provide a list of image numbers and the new lens/stack number. For both the counting starts with zero and you can supply several images separated by a comma at the same time. <p>Examples: <br/> pto_lensstack --change-lens i1=4,i5=1 input.pto <br/> pto_lensstack --change-stack i2=0,i4=0 input.pto</p> </dd> 
<dt><b>-o|--output</b></dt> 
<dd>Output a pto file with the given filename. If not given it will append &quot;_lens&quot; to the input filename.</dd> 
<dt><b>-h|--help</b></dt> 
<dd>Display help</dd>
</dl> <h2>AUTHORS</h2>
<p>Thomas Modes</p>
