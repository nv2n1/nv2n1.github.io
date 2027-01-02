---
title: "cvm-vmailmgr(8)"
name: "cvm-vmailmgr"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cvm-vmailmgr/"
description: "cvm-vmailmgr – vmailmgr virtual user validation module"
---

<p>cvm-vmailmgr – vmailmgr virtual user validation module</p> <h2>SYNOPSIS</h2>
<pre><code>cvm-vmailmgr</code></pre><h2>CREDENTIALS</h2>
<p>Pass phrase</p> <h2>DESCRIPTION</h2>
<p>This module validates credentials using accounts in a vmailmgr system. It does domain lookups the same way qmail would to determine what system account and virtual account to use.</p> <h2>CONFIGURATION VARIABLES</h2>
<dl> 
<dt><b>QMAIL_ROOT (optional)</b></dt> 
<dd>The root directory under which all the qmail configuration files are expected to be found. Defaults to &quot;/var/qmail&quot;, which is the normal qmail install path.</dd> 
<dt><b>VMAILMGR_PWFILE (optional)</b></dt> 
<dd>The relative path to the password file located in the virtual domain's home directory. Defaults to &quot;passwd.cdb&quot;.</dd> 
<dt><b>VMAILMGR_DEFAULT (optional)</b></dt> 
<dd>The name of the default or &quot;catch-all&quot; account to look up if no match is found for the virtual account name. Defaults to &quot;+&quot;, and is only used in lookup mode.</dd>
</dl> <h2>SEE ALSO</h2>
<p>cvm-pwfile(8), cvm-qmail(8), cvm-unix(8), cvm-sql(8), cvm-benchclient(8), cvm-checkpassword(8), cvm-testclient(8)</p>
<p> <br/> http://untroubled.org/cvm/cvm.html</p>
