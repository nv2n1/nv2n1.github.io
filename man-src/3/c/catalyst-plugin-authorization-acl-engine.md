---
title: "Catalyst::Plugin::Authorization::ACL::Engine(3)"
name: "catalyst-plugin-authorization-acl-engine"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-plugin-authorization-acl-engine/"
description: "Catalyst::Plugin::Authorization::ACL::Engine – The backend that computes ACL checks for Catalyst::Plugin::Authorization::ACL."
---

<p>Catalyst::Plugin::Authorization::ACL::Engine – The backend that computes ACL checks for Catalyst::Plugin::Authorization::ACL.</p> <h2>SYNOPSIS</h2>
<pre><code>        # internal</code></pre><h2>METHODS</h2>
<dl> 
<dt>new $app</dt> 
<dd>Create a new rule engine for $app</dd> 
<dt>add_allow $cond</dt> 
 
<dt>add_deny $cond</dt> 
<dd>fudge $cond, make cond into a rule, and &quot;add_rule&quot;</dd> 
<dt>add_rule $path, $rule</dt> 
<dd>Add rule to all actions under $path</dd> 
<dt>append_rule_to_action $action, $index, $rule, $cxt</dt> 
<dd>Append $rule to $action in slot $index, and store context info $cxt for error reporting.</dd> 
<dt>check_action_rules $action</dt> 
<dd>Evaluate the rules for an action</dd> 
<dt>fudge_condition $thingy</dt> 
<dd>Converts a $thingy into a subref, for DWIM goodness. See the main ACL docs.</dd> 
<dt>get_action_data $action</dt> 
 
<dt>get_cxt_for_rule $rule</dt> 
 
<dt>get_rules</dt> 

</dl> <h2>DESCRIPTION</h2>
<p>This is the engine which executes the access control checks for Catalyst::Plugin::Authorization::ACL. Please use that module directly.</p> <h2>TODO</h2>
<pre>    * external uris -&gt; private paths
</pre>
