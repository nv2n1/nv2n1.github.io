---
title: "ssh-sig(1)"
name: "ssh-sig"
section: "1"
letter: "s"
url: "/docs/linux/man/1-ssh-sig/"
description: "ssh-sig – make ssh-keygen -Y simpler"
---

<p>ssh-sig – make ssh-keygen -Y simpler</p> <h2>SYNOPSIS</h2>
<pre><code>ssh-sig COMMAND OPTION</code></pre><h2>DESCRIPTION</h2>
<p>make <b>ssh-keygen -Y</b> simpler</p> <h2>OPTIONS</h2>
<p><b>-h</b> <b>--help</b></p>
<p><b>  </b> <b>--version</b></p> <h2>COMMANDS</h2>
<dl> 
<dt>sign</dt> 
<dd>create signature</dd> 
<dt>check</dt> 
<dd>check signature</dd>
</dl> <h2>HELP</h2>
<dl> 
<dt>sign</dt> 
<dd><b>--help</b></dd> 
<dt>check</dt> 
<dd><b>--help</b></dd>
</dl> <h2>EXAMPLES</h2>
<p>ssh-sig sign file.txt <br/> ssh-sig check <b>-s</b> file.txt.sig &lt; file.txt</p>
<p>cat file.txt | ssh-sig sign &gt; file.txt.sig <br/> cat file.txt | ssh-sig check <b>-s</b> file.txt.sig</p>
<p># Sign multiple files <br/> ssh-sig sign file1.txt file2.txt [...]</p>
<p># Use another key for signing <br/> ssh-sig sign <b>-f</b> ~/.ssh/id_rsa file.txt</p>
<p># Use a public key. Private Key for signing then comes from ssh-agent <br/> ssh-sig sign <b>-f</b> ~/.ssh/id_rsa.pub file.txt</p>
