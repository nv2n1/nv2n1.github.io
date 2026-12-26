---
title: "slapo-chain(5)"
name: "slapo-chain"
section: "5"
letter: "s"
url: "/docs/linux/man/5-slapo-chain/"
description: "slapo-chain – chain overlay to slapd"
---

<p>slapo-chain – chain overlay to slapd</p> <h2>SYNOPSIS</h2>
<pre><code>/etc/ldap/slapd.conf</code></pre><h2>DESCRIPTION</h2>
<p>The <b>chain</b> overlay to <b><a href="/docs/linux/man/8-slapd/">slapd</a></b>(8) allows automatic referral chasing. Any time a referral is returned (except for bind operations), it is chased by using an instance of the ldap backend. If operations are performed with an identity (i.e. after a bind), that identity can be asserted while chasing the referrals by means of the <i>identity assertion</i> feature of back-ldap (see <b><a href="/docs/linux/man/5-slapd-ldap/">slapd-ldap</a></b>(5) for details), which is essentially based on the <b>proxied authorization</b> control [RFC 4370]. Referral chasing can be controlled by the client by issuing the <b>chaining</b> control (see <i>draft-sermersheim-ldap-chaining</i> for details.)</p>

<p>The config directives that are specific to the <b>chain</b> overlay are prefixed by <b>chain-</b>, to avoid potential conflicts with directives specific to the underlying database or to other stacked overlays.</p>

<p>There are very few chain overlay specific directives; however, directives related to the instances of the <i>ldap</i> backend that may be implicitly instantiated by the overlay may assume a special meaning when used in conjunction with this overlay. They are described in <b><a href="/docs/linux/man/5-slapd-ldap/">slapd-ldap</a></b>(5), and they also need to be prefixed by <b>chain-</b>.</p>
<p>Note: this overlay is built into the <i>ldap</i> backend; it is not a separate module.</p>

<dl> 
<dt><b>overlay chain</b></dt> 
<dd>This directive adds the chain overlay to the current backend. The chain overlay may be used with any backend, but it is mainly intended for use with local storage backends that may return referrals. It is useless in conjunction with the <i>slapd-ldap</i> and <i>slapd-meta</i> backends because they already exploit the libldap specific referral chase feature. [Note: this may change in the future, as the <b><a href="/docs/linux/man/5-ldap/">ldap</a></b>(5) and <b><a href="/docs/linux/man/5-meta/">meta</a></b>(5) backends might no longer chase referrals on their own.]</dd> 
<dt><b>chain-cache-uri {FALSE|true}</b></dt> 
<dd>This directive instructs the <i>chain</i> overlay to cache connections to URIs parsed out of referrals that are not predefined, to be reused for later chaining. These URIs inherit the properties configured for the underlying <b><a href="/docs/linux/man/5-slapd-ldap/">slapd-ldap</a></b>(5) before any occurrence of the <b>chain-uri</b> directive; basically, they are chained anonymously.</dd> 
<dt><b>chain-chaining [resolve=&lt;r&gt;] [continuation=&lt;c&gt;] [critical]</b></dt> 
<dd>This directive enables the <i>chaining</i> control (see <i>draft-sermersheim-ldap-chaining</i> for details) with the desired resolve and continuation behaviors and criticality. The <b>resolve</b> parameter refers to the behavior while discovering a resource, namely when accessing the object indicated by the request DN; the <b>continuation</b> parameter refers to the behavior while handling intermediate responses, which is mostly significant for the search operation, but may affect extended operations that return intermediate responses. The values <b>r</b> and <b>c</b> can be any of <b>chainingPreferred</b>, <b>chainingRequired</b>, <b>referralsPreferred</b>, <b>referralsRequired</b>. If the <b>critical</b> flag affects the control criticality if provided. [This control is experimental and its support may change in the future.]</dd> 
<dt><b>chain-max-depth &lt;n&gt;</b></dt> 
<dd>In case a referral is returned during referral chasing, further chasing occurs at most <b>&lt;n&gt;</b> levels deep. Set to <b>1</b> (the default) to disable further referral chasing.</dd> 
<dt><b>chain-return-error {FALSE|true}</b></dt> 
<dd>In case referral chasing fails, the real error is returned instead of the original referral. In case multiple referral URIs are present, only the first error is returned. This behavior may not be always appropriate nor desirable, since failures in referral chasing might be better resolved by the client (e.g. when caused by distributed authentication issues).</dd> 
<dt><b>chain-uri &lt;ldapuri&gt;</b></dt> 
<dd>This directive instantiates a new underlying <i>ldap</i> database and instructs it about which URI to contact to chase referrals. As opposed to what stated in <b><a href="/docs/linux/man/5-slapd-ldap/">slapd-ldap</a></b>(5), only one URI can appear after this directive; all subsequent <b><a href="/docs/linux/man/5-slapd-ldap/">slapd-ldap</a></b>(5) directives prefixed by <b>chain-</b> refer to this specific instance of a remote server.</dd>
</dl>
<p>Directives for configuring the underlying ldap database may also be required, as shown in this example:</p>
 <pre>overlay                 chain
chain-rebind-as-user    FALSE
chain-uri               &quot;ldap://ldap1.example.com&quot;
chain-rebind-as-user    TRUE
chain-idassert-bind     bindmethod=&quot;simple&quot;
                        binddn=&quot;cn=Auth,dc=example,dc=com&quot;
                        credentials=&quot;secret&quot;
                        mode=&quot;self&quot;
chain-uri               &quot;ldap://ldap2.example.com&quot;
chain-idassert-bind     bindmethod=&quot;simple&quot;
                        binddn=&quot;cn=Auth,dc=example,dc=com&quot;
                        credentials=&quot;secret&quot;
                        mode=&quot;none&quot;
</pre> <p>Any valid directives for the ldap database may be used; see <b><a href="/docs/linux/man/5-slapd-ldap/">slapd-ldap</a></b>(5) for details. Multiple occurrences of the <b>chain-uri</b> directive may appear, to define multiple &quot;trusted&quot; URIs where operations with <i>identity assertion</i> are chained. All URIs not listed in the configuration are chained anonymously. All <b><a href="/docs/linux/man/5-slapd-ldap/">slapd-ldap</a></b>(5) directives appearing before the first occurrence of <b>chain-uri</b> are inherited by all URIs, unless specifically overridden inside each URI configuration.</p> <h2>FILES</h2>
<dl> 
<dt>/etc/ldap/slapd.conf</dt> 
<dd>default slapd configuration file</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-slapd-conf/">slapd.conf</a></b>(5), <b><a href="/docs/linux/man/5-slapd-config/">slapd-config</a></b>(5), <b><a href="/docs/linux/man/5-slapd-ldap/">slapd-ldap</a></b>(5), <b><a href="/docs/linux/man/8-slapd/">slapd</a></b>(8).</p> <h2>AUTHOR</h2>
<p>Originally implemented by Howard Chu; extended by Pierangelo Masarati.</p>
