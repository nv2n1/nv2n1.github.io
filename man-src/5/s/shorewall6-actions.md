---
title: "shorewall6-actions(5)"
name: "shorewall6-actions"
section: "5"
letter: "s"
url: "/docs/linux/man/5-shorewall6-actions/"
description: "actions – Shorewall action declaration file"
---

<p>actions – Shorewall action declaration file</p> <h2>SYNOPSIS</h2>
<pre><code>/etc/shorewall[6]/actions</code></pre><h2>DESCRIPTION</h2>
<p>This file allows you to define new ACTIONS for use in rules (see <b><a href="/docs/linux/man/5-shorewall-rules/">shorewall-rules</a>(5)</b>[1]). You define the iptables rules to be performed in an ACTION in /etc/shorewall/action.<i>action-name</i>.</p>
<p>Columns are:</p>
<p>NAME</p>
<p>The name of the action. ACTION names should begin with an upper-case letter to distinguish them from Shorewall-generated chain names and be composed of letters, digits or numbers. If you intend to log from the action then the name must be no longer than 11 characters in length if you use the standard LOGFORMAT.</p>
<p>OPTIONS</p>
<p>Added in Shorewall 4.5.10. Available options are:</p><p><b>audit</b></p>
<p>Added in Shorewall 5.0.7. When this option is specified, the action is expected to have at least two parameters; the first is a target and the second is either 'audit' or omitted. If the second is 'audit', then the first must be an auditable target (ACCEPT, DROP or REJECT).</p>
<p><b>builtin</b></p>
<p>Added in Shorewall 4.5.16. Defines the action as a rule target that is supported by your iptables but is not directly supported by Shorewall. The action may be used as the rule target in an INLINE rule in <b>shorewall-rules</b>[1](5).</p><p>Beginning with Shorewall 4.6.0, the Netfilter table(s) in which the <b>builtin</b> can be used may be specified: <b>filter</b>, <b>nat</b>, <b>mangle</b> and <b>raw</b>. If no table name(s) are given, then <b>filter</b> is assumed. The table names follow <b>builtin</b> and are separated by commas; for example, &quot;FOOBAR builtin,filter,mangle&quot; would specify FOOBAR as a builtin target that can be used in the filter and mangle tables.</p>
<p>Beginning with Shorewall 4.6.4, you may specify the <b>terminating</b> option with <b>builtin</b> to indicate to the Shorewall optimizer that the action is terminating (the current packet will not be passed to the next rule in the chain).</p> <p><b>inline</b></p>
<p>Causes the action body (defined in action.<i>action-name</i>) to be expanded in-line like a macro rather than in its own chain. You can list Shorewall Standard Actions in this file to specify the <b>inline</b> option.</p>
<p><br/>
<b>Caution</b>
<br/>
Some of the Shorewall standard actions cannot be used in-line and will generate a warning and the compiler will ignore <b>inline</b> if you try to use them that way:</p><p>DropSmurfs</p>
<p>IfEvent</p>
<p>Invalid (Prior to Shorewall 4.5.13)</p>
<p>NotSyn (Prior to Shorewall 4.5.13)</p>
<p>RST (Prior to Shorewall 4.5.13)</p>
<p>TCPFlags</p>
 <p><b>logjump</b></p>
<p>Added in Shorewall 5.0.8. Performs the same function as <b>nolog</b> (below), with the addition that the jump to the actions chain is logged if a log level is specified on the action invocation. For inline actions, this option is identical to <b>nolog</b>.</p>
<p><b>mangle</b></p>
<p>Added in Shorewall 5.0.7. Specifies that this action is to be used in <b><a href="/docs/linux/man/5-shorewall-mangle/">shorewall-mangle</a>(5)</b>[2] rather than <b><a href="/docs/linux/man/5-shorewall-rules/">shorewall-rules</a>(5)</b>[1].</p>
<p><b>nat</b></p>
<p>Added in Shorewall 5.0.13. Specifies that this action is to be used in <b><a href="/docs/linux/man/5-shorewall-snat/">shorewall-snat</a>(5)</b>[3] rather than <b><a href="/docs/linux/man/5-shorewall-rules/">shorewall-rules</a>(5)</b>[1]. The <b>mangle</b> and <b>nat</b> options are mutually exclusive.</p>
<p><b>noinline</b></p>
<p>Causes any later <b>inline</b> option for the same action to be ignored with a warning.</p>
<p><b>nolog</b></p>
<p>Added in Shorewall 4.5.11. When this option is specified, the compiler does not automatically apply the log level and/or tag from the invocation of the action to all rules inside of the action. Rather, it simply sets the $_loglevel and $_logtag shell variables which can be used within the action body to apply those logging options only to a subset of the rules.</p>
<p><b>proto</b>=<i>protocol</i></p>
<p>Added in Shorewall 5.1.10. Specifies that the action is only usable with the specified <i>protocol</i> (name or number). When the action is invoked with no protocol specified in the PROTO column, or if the action is used as a Policy Action, the named <i>protocol</i> will be assumed. If a protocol is specified in the PROTO column of an invocation, then it must match the named <i>protocol</i>.</p><p>The <b>proto</b> option has no effect if the <b>inline</b> or <b>builtin</b> option is specified. A warning is issued if <b>proto</b> is specified along with <b>builtin</b>.</p> <p><b>dport</b>=<i>portorservice</i></p>
<p>Added in Shorewall 5.2.6. Requires that the <b>proto</b> option be previously given and indicates that this action may only be applied to flows with the specified <i>protocol</i> and <i>portorservice</i>. <i>portorservice</i> may be a valid port number or the name of a service defined in /etc/services to be usable with the specified <i>protocol</i>. If a port or service is specified in the DPORT column of an invocation, then it must match the named <i>portorservice</i>.</p>
<p><b>section</b></p>
<p>Added in Shorewall 5.1.1. When specified, this option causes the rules file section name and a comma to be prepended to the parameters passed to the action (if any). Note that this means that the first parameter passed to the action by the user is actually the second parameter to the action. If the action is invoked out of the blrules file, 'BLACKLIST' is used as the section name.</p><p>Given that neither the snat nor the mangle file is sectioned, this parameter has no effect when <b>mangle</b> or <b>nat</b> is specified.</p> <p><b>state</b>={<b>UNTRACKED</b>|<b>NEW</b>|<b>ESTABLISHED</b>|<b>RELATED</b>|<b>INVALID</b>}</p>
<p>Added in Shorewall 5.0.7. Reserved for use by Shorewall in actions.std.</p>
<p><b>terminating</b></p>
<p>Added in Shorewall 4.6.4. When used with <b>builtin</b>, indicates that the built-in action is termiating (i.e., if the action is jumped to, the next rule in the chain is not evaluated).</p> <h2>FILES</h2>
<p>/etc/shorewall/actions</p>
<p>/etc/shorewall6/actions</p> <h2>SEE ALSO</h2>
<p><b>https://shorewall.org/Actions.html</b>[4]</p>
<p><a href="/docs/linux/man/8-shorewall/">shorewall</a>(8)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd><a href="/docs/linux/man/5-shorewall-rules/">shorewall-rules</a>(5)</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-rules.html</p>
<dl> 
<dt> 2.</dt> 
<dd><a href="/docs/linux/man/5-shorewall-mangle/">shorewall-mangle</a>(5)</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-mangle.html</p>
<dl> 
<dt> 3.</dt> 
<dd><a href="/docs/linux/man/5-shorewall-snat/">shorewall-snat</a>(5)</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-snat.html</p>
<dl> 
<dt> 4.</dt> 
<dd>https://shorewall.org/Actions.html</dd>
</dl>
<p>https://shorewall.org/Actions.html</p>
