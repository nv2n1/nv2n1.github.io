---

title: "kgetcred(1)"
name: "kgetcred"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kgetcred/"
description: "kgetcred – get a ticket for a particular service"
---

<p><code>kgetcred</code> – get a ticket for a particular service</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>kgetcred</code></td> <td>[<code>--canonicalize</code>] [<code>--canonical</code>] [<code>-c</code> <code>-cache</code> | <code>--cache=</code><var>cache</var>] [<code>-e</code> <var>enctype</var> | <code>--enctype=</code><var>enctype</var>] [<code>--debug</code>] [<code>-H</code> | <code>--hostbased</code>] [<code>--name-type=</code><var>name-type</var>] [<code>--no-transit-check</code>] [<code>--no-store</code>] [<code>--cached-only</code>] [<code>-n</code> | <code>--anonymous</code>] [<code>--version</code>] [<code>--help</code>] <var>principal</var></td> </tr>
</table><table> <tr> <td><code>kgetcred</code></td> <td>[options] <code>--hostbased</code> <var>principal</var></td> </tr>
</table><table> <tr> <td><code>kgetcred</code></td> <td>[options] <code>--hostbased</code> <var>service</var> <var>hostname</var> <var>[extra-components]</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>kgetcred</code> obtains a ticket for the given service principal. Usually tickets for services are obtained automatically when needed but sometimes for some odd reason you want to obtain a particular ticket or of a special type.</p>
<p>If <code>--hostbased</code> is given then the given service principal name will be canonicalized (see below).</p>
<p>The third form constructs a host-based principal from the given service name and hostname. The service name &quot;host&quot; is used if the given <var>service</var> name in the third usage is the empty string.</p>
<p>For host-based names, the local host's hostname is used if the given <var>hostname</var> is the empty string or if the <var>principal</var> has a single component.</p>
<p>Any additional components will be included, even for host-based service principal names, but there are no defaults nor local canonicalization rules for additional components.</p>
<p>Local name canonicalization rules are applied unless the <code>--canonical</code> option is given. Currently local name canonicalization rules are supported only for host-based principal names' hostname component.</p>
<p>The principal's realm name may be canonicalized by following Kerberos referrals from the client principal's home realm if the <code>--canonicalize</code> option is given or if the local name canonicalization rules are configured to use referrals.</p>
<p>Supported options:</p>
<dl> 
<dt><code>--canonicalize</code></dt> 
<dd>requests that the KDC canonicalize the principal. Currently this only canonicalizes the realm by chasing referrals from the user's start realm, but in the future this may also enable the KDC to canonicalize the complete principal name.</dd> 
<dt><code>--canonical</code></dt> 
<dd>turns off local canonicalization of the principal name.</dd> 
<dt><code>--name-type=</code><var>name-type</var></dt> 
<dd>the name-type to use when parsing the principal name.</dd> 
<dt><code>--hostbased</code></dt> 
<dd>is short for <code>--name-type=srv_hst</code>.</dd> 
<dt><code>-c</code> <var>cache</var>, <code>--cache=</code><var>cache</var></dt> 
<dd>the credential cache to use.</dd> 
<dt><code>--delegation-credential-cache=</code><var>cache</var></dt> 
<dd>the credential cache to use for delegation.</dd> 
<dt><code>-e</code> <var>enctype</var>, <code>--enctype=</code><var>enctype</var></dt> 
<dd>encryption type to use.</dd> 
<dt><code>--no-transit-check</code></dt> 
<dd>requests that the KDC doesn't do transit checking.</dd> 
<dt><code>--no-store</code></dt> 
<dd>do not store tickets in the ccache.</dd> 
<dt><code>--cached-only</code></dt> 
<dd>do not talk the TGS, search only the ccache.</dd> 
<dt><code>--anonymous</code></dt> 
<dd>obtain an anonymous service ticket.</dd> 
<dt><code>--forwardable</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>--debug</code></dt> 
<dd>enables debug output to stderr.</dd> 
<dt><code>--version</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>--help</code></dt> <dd style="width: auto;"> </dd>
</dl>
<p>If the <code>--canonical</code> option is used, then no further canonicalization should be done locally by the client (for example, DNS), but if <code>--canonicalize</code> is used, then the client will ask that the KDC canonicalize the name.</p>
<p>If the <code>--canonicalize</code> option is used with <code>--hostbased</code> a host-based name-type, and <code>--canonical</code> is not used, then the hostname will be canonicalized according to the name canonicalization rules in <var>krb5.conf</var>.</p>
<p>GSS-API initiator applications with host-based services will get the same behavior as using the <code>--canonicalize</code> <code>--hostbased</code> options here.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-kinit/">kinit</a>(1), <a href="/docs/linux/man/1-klist/">klist</a>(1), <a href="/docs/linux/man/5-krb5-conf/">krb5.conf</a>(5), <a href="/docs/linux/man/3-krb5_openlog/">krb5_openlog</a>(3)</p>
