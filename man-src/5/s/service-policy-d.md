---
title: "service-policy.d(5)"
name: "service-policy-d"
section: "5"
letter: "s"
url: "/docs/linux/man/5-service-policy-d/"
description: "/etc/service-policy.d/*.pol – configuration for policy-rc.d-declarative"
---

<p>/etc/service-policy.d/*.pol – configuration for policy-rc.d-declarative</p> <h2>SYNOPSIS</h2>
<pre><code>/etc/service-policy.d/*.pol</code></pre><h2>DESCRIPTION</h2>
<p>Files in the directory <i>/etc/service-policy.d</i> are opened and parsed by the <i>policy-rc.d-declarative</i> script. Lines should have exactly three fields of data which are separated by whitespace; any trailing whitespace is ignored.</p>
<p>All files are opened in order by file name; following that, all rules in a file are evaluated in order.</p>
<p>The first rule that matches a given service with a given action is applied. All further rules are ignored.</p>
<p>If no rule matches a given service with a given action, the default is to exit with exit state 100, which signals &quot;unknown initscript id&quot; to the calling update-rc.d program.</p> <h2>FIELDS</h2>
<p>The file contains the following fields:</p>
<dl> 
<dt>1.</dt> 
<dd>The service(s) to which this should apply. This should be a perl regular expression that matches the init scripts for which this policy should be used.</dd> 
<dt>2.</dt> 
<dd>The action(s) which <i>invoke-rc.d</i> wants to take. For more information on the available actions, see <i>/usr/share/doc/init-system-helpers/README.policy-rc.d.gz</i>.</dd> 
<dt>3.</dt> 
<dd>The policy to apply to this action. Available policies are:</dd>
</dl> <dl> 
<dt>allow</dt> 
<dd>Allow the action that invoke-rc.d wants to perform without modification</dd> 
<dt>deny</dt> 
<dd>Do not allow the action.</dd> 
<dt>restart-ignore</dt> 
<dd>Replace the action that invoke-rc.d wants to perform by &quot;restart stop&quot;. That is, try a restart action first; if that fails for some reason, try a stop action. <p>Note that at the time of this writing, not all PID1 implementations support this. Notably, the systemd version of invoke-rc.d does not support overriding actions.</p> </dd>
</dl>  <h2>SEE ALSO</h2>
<p><i>/usr/share/doc/init-system-helpers/README.policy-rc.d.gz</i>, <b>policy-rc.d-declarative</b>(1)</p>
