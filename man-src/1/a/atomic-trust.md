---

title: "atomic-trust(1)"
name: "atomic-trust"
section: "1"
letter: "a"
url: "/docs/linux/man/1-atomic-trust/"
description: "atomic-trust – Manage system container trust policy"
---

<p> atomic-trust &#8211; Manage system container trust policy </p>
<h2>SYNOPSIS</h2>
<p> <code>atomic trust add|delete|default|reset|show</code> [<code>-h</code>|<code>--help</code>] [<code>-j</code>|<code>--json</code>] [<code>--raw</code>] [<code>-k</code>|<code>--pubkeys</code> KEY1 [<code>-k</code>|<code>--pubkeys</code> KEY2,&#8230;]] [<code>-f</code>|<code>--pubkeysfile</code> KEY1 [<code>f</code>|<code>--pubkeysfile</code> KEY2,&#8230;]] [<code>--keytype</code> GPGKeys] [<code>-t</code>|<code>--type</code> signedBy|insecureAcceptAnything|reject] [<code>-s</code>|<code>--sigstore</code> &lt;<a rel="nofollow" href="https://URL[:PORT][/PATH]|file:///PATH">https://URL[:PORT][/PATH]|file:///PATH</a>&gt;] [<code>--sigstoretype</code> web|atomic|local] REGISTRY[/REPOSITORY] </p>
<h2>DESCRIPTION</h2>
<p> <code>atomic trust</code> manages the trust policy of the host system. Trust policy describes a registry scope (registry and/or repository) that must be signed by public keys. Trust is defined in <code>/etc/containers/policy.json</code>. Trust is enforced when a user attempts to pull an image from a registry. </p>
<p> Trust scope is evaluated by most specific to least specific. In other words, policy may be defined for an entire registry, but refined for a particular repository in that registry. See below for examples. </p>
<p> Trust <code>type</code> provides a way to whitelist (&quot;insecureAcceptAnything&quot;) or blacklist (&quot;reject&quot;) registries. </p>
<p> Signature servers, or <code>sigstores</code>, configure where image signatures are served for a particular registry scope. This cofiguration is a flat list of arbitrarily named YAML files in <code>/etc/containers/registries.d/</code>. Filenames must end in <code>.yaml</code>. A sigstore may be either an absolute path to a local directory (file:///PATH) or a remote web server ( &lt;<a rel="nofollow" href="https://URL">https://URL</a>&gt;). </p>
<p> Trust may be updated using the command <code>atomic trust add</code> for an existing trust scope. </p>
<p> The default trust policy is managed by the default command. Options are <code>accept</code> or <code>reject</code>. </p>
<p> The default <code>/etc/containers/policy.json</code> file may be overriden using environment variable <code>TRUST_POLICY</code>. This is typically only useful for testing. </p>
<h2>OPTIONS</h2>
<p> <code>-h</code> <code>--help</code><br/>
&nbsp;&nbsp;Print usage statement. </p>
<p> <code>-k</code> <code>--pubkeys</code><br/>
&nbsp;&nbsp;A reference to a local file, download URL to an exported public key or a<br/>
&nbsp;&nbsp;local user GPG keyring ID&nbsp;(see output of&nbsp;&#8216;gpg2 &#8211;list-keys&#8217;). Keys are<br/>
&nbsp;&nbsp;parsed and encoded inline with policy.json. Option may be used multiple<br/>
&nbsp;&nbsp;times to require an image be sigend by multiple keys. One of<br/>
&nbsp;&nbsp;<code>--pubkeys</code>&nbsp;or&nbsp;<code>--pubkeysfile</code>&nbsp;is required for&nbsp;<code>signedBy</code>&nbsp;type. This<br/>
&nbsp;&nbsp;option is recommended over&nbsp;<code>--pubkeysfile</code>. </p>
<p> <code>-f</code> <code>--pubkeysfile</code><br/>
&nbsp;&nbsp;A path to an exported public key on the local system. Key paths<br/>
&nbsp;&nbsp;will be referenced in policy.json. Any path may be used but path<br/>
&nbsp;&nbsp;<code>/etc/pki/containers</code>&nbsp;is recommended. Option may be used multiple times to<br/>
&nbsp;&nbsp;require an image be sigend by multiple keys. One of&nbsp;<code>--pubkeys</code>&nbsp;or<br/>
&nbsp;&nbsp;<code>--pubkeysfile</code>&nbsp;is required for&nbsp;<code>signedBy</code>&nbsp;type. </p>
<p> <code>--keytype</code><br/>
&nbsp;&nbsp;The public key type. Default: GPGKeys&nbsp;(only supported value) </p>
<p> <code>-t</code> <code>--type</code><br/>
&nbsp;&nbsp;The trust type for this policy entry. Accepted values:<br/>
&nbsp;<code>signedBy</code>&nbsp;(default): Require signatures with corresponding list of<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;public keys<br/>
&nbsp;<code>insecureAcceptAnything</code>: do not require any signatures for this<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;registry scope<br/>
&nbsp;<code>reject</code>: do not accept images for this registry scope </p>
<p> <code>-u</code> <code>--sigstore</code><br/>
&nbsp;&nbsp;A path or remote URL where signatures are found. Prefix filesystem path with<br/>
&nbsp;&nbsp;<code>file:///PATH</code>&nbsp;and remote web server with&nbsp;<code> &lt;<a rel="nofollow" href="https://URL[:PORT][/PATH/TO/SIGNATURES">https://URL[:PORT][/PATH/TO/SIGNATURES</a>&gt;]</code>. </p>
<p> <code>-s</code> <code>--sigstoretype</code><br/>
&nbsp;&nbsp;Type of signature transport. Accepted values:<br/>
&nbsp;<code>web</code>&nbsp;(default): remote web server<br/>
&nbsp;<code>atomic</code>: OpenShift-based Atomic Registry API<br/>
&nbsp;<code>local</code>: Local filesystem path </p>
<h2>delete OPTIONS</h2>
<p> <code>--save-sigstore</code><br/>
&nbsp;&nbsp;Do not remove local sigstore configuration. </p>
<h2>default OPTIONS</h2>
<p> The default trust policy is managed by the default command. Options are <code>accept</code> or <code>reject</code>. </p>
<h2>show OPTIONS</h2>
<p> <code>--raw</code><br/>
&nbsp;&nbsp;Output trust policy file as raw JSON </p>
<p> <code>-j</code> <code>--json</code><br/>
&nbsp;&nbsp;Output trust as JSON for machine parsing </p>
<h2>reset</h2>
<p> Resets <code>policy.json</code> to the default. Removes all YAML files in<br/>
&nbsp;&nbsp;<code>/etc/containers/registries.d/</code>&nbsp;except&nbsp;<code>default.yaml</code>. </p>
<h2>EXAMPLES</h2>
<p> Add public key trust to specific registry repository </p>
<dl>
<dd>
<pre><code>
atomic trust add-- pubkeys / etc / pki / containers / foo[at] example.com-- sigstore https: //s3.bucket/foobar/sigstore/ \
       docker.io/foobar
</code></pre>
</dd></dl>
<p> Modify a trust scope, adding a second public key and changing the sigstore web server </p>
<dl>
<dd>
<pre><code>
atomic trust add-- pubkeys https: //example.com/keys/example.pub \
       --pubkeys /etc/pki/containers/foo [at] example.com \
       --sigstore https://server.example.com/foobar/sigstore/ \
       docker.io/foobar
</code></pre>
</dd></dl>
<p> Accept all unsigned images from a registry </p>
<dl>
<dd>
<pre>
atomic trust add --type insecureAcceptAnything docker.io
</pre>
</dd></dl>
<p> Remove a trust scope </p>
<dl>
<dd>
<pre>
atomic trust delete docker.io
</pre>
</dd></dl>
<p> Remove a trust scope but retain the sigstore configuration </p>
<dl>
<dd>
<pre>
atomic trust delete docker.io --sigstore
</pre>
</dd></dl>
<p> Modify default trust policy </p>
<dl>
<dd>
<pre>
atomic trust default reject
</pre>
</dd></dl>
<p> Display system trust policy </p>
<dl>
<dd>
<pre>
atomic trust show
</pre>
</dd></dl>
<p> Display trust policy file </p>
<dl>
<dd>
<pre>
atomic trust show --raw
</pre>
</dd></dl>
<p> Display trust as JSON </p>
<dl>
<dd>
<pre>
atomic trust show --json
</pre>
</dd></dl>
<h2>HISTORY</h2>
<p> September 2016, originally compiled by Aaron Weitekamp (aweiteka at redhat dot com) </p>
