---
title: "privatebin-create(1)"
name: "privatebin-create"
section: "1"
letter: "p"
url: "/docs/linux/man/1-privatebin-create/"
description: "privatebin-create – create a paste"
---

<p><b>privatebin-create</b> – create a paste</p> <h2>SYNOPSIS</h2>
<p>privatebin create [-h | -help] [--burn-after-reading] [--expire=&lt;time&gt;]</p><p>[--formatter=&lt;format&gt;] [--open-discussion]</p><p>[--password=&lt;password&gt;] [--gzip] [--attachment]</p><p>[--filename=&lt;filename&gt;] [message] STDIN</p><h2>DESCRIPTION</h2>
<p>Create paste. When used with <b>--attachment</b>, an optional positional argument can be provided to include a text message alongside the attachment.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show help message.</dd> 
<dt><b>--burn-after-reading</b></dt> 
<dd>Delete the paste after reading.</dd> 
<dt><b>--expire</b> &lt;time&gt;</dt> 
<dd>The time to live of the paste.</dd> 
<dt><b>--formatter</b> &lt;format&gt;</dt> 
<dd>The text formatter to use, can be plaintext, markdown or syntaxhighlighting.</dd> 
<dt><b>--open-discussion</b></dt> 
<dd>Enable discussion on the paste.</dd> 
<dt><b>--password</b></dt> 
<dd>Add password on the paste.</dd> 
<dt><b>--attachment</b></dt> 
<dd>Create the paste as an attachment.</dd> 
<dt><b>--filename</b></dt> 
<dd>Open and read filename instead of stdin.</dd> 
<dt><b>--gzip</b></dt> 
<dd>GZip the paste data.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Create a paste on the default privatebin instance:</p>
<dl> 
 
<dd> <pre>$ cat example.txt | privatebin create
    </pre> </dd>
</dl>
<p>Create an attachment with an accompanying message:</p>
<dl> 
 
<dd> <pre>$ privatebin create --attachment --filename example.txt &quot;Here is the document&quot;
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>privatebin.conf</b>(5)</p> <h2>AUTHORS</h2>
<p>Bryan Frimin.</p>
