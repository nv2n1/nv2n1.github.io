---
title: "privatebin-show(1)"
name: "privatebin-show"
section: "1"
letter: "p"
url: "/docs/linux/man/1-privatebin-show/"
description: "privatebin-show – show a paste"
---

<p><b>privatebin-show</b> – show a paste</p> <h2>SYNOPSIS</h2>
<p>privatebin show [-h | --help] [--confirm-burn] [--insecure]</p><p>[--password] &lt;url&gt;</p><h2>DESCRIPTION</h2>
<p>Show paste.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show help message.</dd> 
<dt><b>--confirm-burn</b></dt> 
<dd>Confirm paste opening. It will be deleted immediately afterwards.</dd> 
<dt><b>--insecure</b></dt> 
<dd>Allow reading paste from untrusted instance.</dd> 
<dt><b>--password</b></dt> 
<dd>The paste password when paste has a password.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Show a paste on the default privatebin instance:</p>
<dl> 
 
<dd> <pre>$ privatebin show https://example.com/foobar#mk
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>privatebin.conf</b>(5)</p> <h2>AUTHORS</h2>
<p>Bryan Frimin.</p>
