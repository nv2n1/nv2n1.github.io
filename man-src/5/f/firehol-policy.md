---
title: "firehol-policy(5)"
name: "firehol-policy"
section: "5"
letter: "f"
url: "/docs/linux/man/5-firehol-policy/"
description: "firehol-policy – set default action for an interface or router"
---

<p>firehol-policy – set default action for an interface or router</p> <h2>SYNOPSIS</h2>
<pre><code>policy action</code></pre><h2>DESCRIPTION</h2>
<p>The policy subcommand defines the default policy for an interface or router.</p>
<p>The <i>action</i> can be any of the actions listed in firehol-actions(5).</p> <p><b>Note</b></p>
<p>Change the default policy of a router only if you understand clearly what will be matched by the router statement whose policy is being changed.</p>
<p>It is common to define overlapping router definitions. Changing the policy to anything other than the default return may cause strange results for your configuration.</p> <p><b>Warning</b></p>
<p>Do not set a policy to accept unless you fully trust all hosts that can reach the interface. FireHOL CANNOT be used to create valid “accept by default” firewalls.</p> <h2>EXAMPLE</h2>
<dl> 
 
<dd> <pre>interface eth0 intranet src 192.0.2.0/24
  # I trust this interface absolutely
  policy accept
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd><a href="/docs/linux/man/1-firehol/">firehol</a>(1) - FireHOL program</dd> 
<dt>•</dt> 
<dd>firehol.conf(5) - FireHOL configuration</dd> 
<dt>•</dt> 
<dd>firehol-interface(5) - interface definition</dd> 
<dt>•</dt> 
<dd>firehol-router(5) - router definition</dd> 
<dt>•</dt> 
<dd><a href="http://firehol.org/">FireHOL Website</a></dd> 
<dt>•</dt> 
<dd><a href="http://firehol.org/firehol-manual.pdf">FireHOL Online PDF Manual</a></dd> 
<dt>•</dt> 
<dd><a href="http://firehol.org/documentation/">FireHOL Online Documentation</a></dd>
</dl> <h2>AUTHORS</h2>
<p>FireHOL Team.</p>
