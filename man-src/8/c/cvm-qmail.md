---
title: "cvm-qmail(8)"
name: "cvm-qmail"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cvm-qmail/"
description: "cvm-qmail – qmail configuration lookup module"
---

<p>cvm-qmail – qmail configuration lookup module</p> <h2>SYNOPSIS</h2>
<pre><code>cvm-qmail</code></pre><h2>CREDENTIALS</h2>
<p>None, only operates as a lookup module.</p> <h2>DESCRIPTION</h2>
<p>This module uses the standard qmail configuration files to determine if an address is valid, using the same lookups that qmail would. It first checks <i>control/locals</i> and then <i>control/virtualdomains</i> to determine if the domain is valid, and to determine the prefix to add to virtual domain usernames. It then looks up the resulting username in <i>users/cdb</i> (or the system password table if the CDB does not exist) to determine the correct home directory. If the address would require a <i>.qmail-something</i> file, it ensures that that file exists as well, doing <i>-default</i> checks as necessary.</p> <h2>CONFIGURATION VARIABLES</h2>
<dl> 
<dt><b>CVM_QMAIL_MISSINGDOMAIN (optional)</b></dt> 
<dd>If this is set and the domain name is not a local or virtual qmail domain, this domain name is substituted and the lookup succeeds. This allows for setups where domains listed in <i>control/rcpthosts</i> and <i>control/morercpthosts.cdb</i> (which are accepted by the SMTP receiver) are not listed as local or virtual domains. If this is set to an empty value, &quot;localhost&quot; is substituted.</dd> 
<dt><b>CVM_QMAIL_MISSINGUSER (optional)</b></dt> 
<dd>When missing domain substitution is being done, the value of this variable is used to replace the username. The value must exist as a valid system user. Defaults to &quot;alias&quot; which will normally exist on all qmail systems.</dd> 
<dt><b>QMAIL_ROOT (optional)</b></dt> 
<dd>The root directory under which all the qmail configuration files are expected to be found. Defaults to &quot;/var/qmail&quot;, which is the normal qmail install path.</dd>
</dl> <h2>SEE ALSO</h2>
<p>cvm-pwfile(8), cvm-unix(8), cvm-sql(8), cvm-vmailmgr(8), cvm-benchclient(8), cvm-checkpassword(8), cvm-testclient(8)</p>
<p> <br/> http://untroubled.org/cvm/cvm.html</p>
