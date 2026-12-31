---
title: "semanage-export(8)"
name: "semanage-export"
section: "8"
letter: "s"
url: "/docs/linux/man/8-semanage-export/"
description: "semanage-export – SELinux Policy Management import tool"
---

<p><b>semanage-export - SELinux Policy Management import tool</b></p> <h2>SYNOPSIS</h2>
<pre><code>semanage export [-h] [-S STORE] [-f OUTPUT_FILE]</code></pre><h2>DESCRIPTION</h2>
<p>semanage is used to configure certain elements of SELinux policy without requiring modification to or recompilation from policy sources. <b>semanage import</b> and <b>export</b> can be used to extract the SELinux modifications from one machine and apply them to another. Please note that this will remove all current semanage customizations on the second machine as the command list generated using <b>semanage export</b> start with <i>&lt;command&gt; -D</i> for all semanage sub-commands. You can put a whole group of semanage commands within a file and apply them to a machine in a single transaction.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><i>-h, --help</i></dt> 
<dd>show this help message and exit</dd> 
<dt><i>-S STORE, --store STORE</i></dt> 
<dd>Select an alternate SELinux Policy Store to manage</dd> 
<dt><i>-f OUTPUT_FILE, --output_file OUTPUT_FILE</i></dt> 
<dd>Output file  </dd>
</dl> <h2>EXAMPLE</h2>
<pre>Import semanage modifications from another machine
# semanage export -f semanage.mods
# scp semanage.mod remotemachine:
# ssh remotemachine
# semanage import -f semanage.mods
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-selinux/">selinux</a></b>(8), <b><a href="/docs/linux/man/8-semanage/">semanage</a></b>(8), <b><a href="/docs/linux/man/8-semanage-import/">semanage-import</a></b>(8)</p>
 <h2>AUTHOR</h2>
<p>This man page was written by Daniel Walsh &lt;dwalsh@redhat.com&gt;</p>
