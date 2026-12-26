---
title: "ddns-confgen(8)"
name: "ddns-confgen"
section: "8"
letter: "d"
url: "/docs/linux/man/8-ddns-confgen/"
description: "ddns-confgen – ddns key generation tool"
---

<p>ddns-confgen – ddns key generation tool</p> <h2>SYNOPSIS</h2>
<pre><code>ddns-confgen [-a algorithm] [-h] [-k
    keyname] [-q] [-s name] [-z zone]</code></pre><h2>DESCRIPTION</h2>
<p><b>ddns-confgen</b> is an utility that generates keys for use in TSIG signing. The resulting keys can be used, for example, to secure dynamic DNS updates to a zone, or for the <b>rndc</b> &lt;#std-iscman-rndc&gt; command channel.</p>
<p>The key name can specified using <b>-k</b> parameter and defaults to <b>ddns-key</b>. The generated key is accompanied by configuration text and instructions that can be used with <b>nsupdate</b> &lt;#std-iscman-nsupdate&gt; and <b>named</b> &lt;#std-iscman-named&gt; when setting up dynamic DNS, including an example <b>update-policy</b> statement. (This usage is similar to the <b>rndc-confgen</b> &lt;#std-iscman-rndc-confgen&gt; command for setting up command-channel security.)</p>
<p>Note that <b>named</b> &lt;#std-iscman-named&gt; itself can configure a local DDNS key for use with <b>nsupdate -l</b> &lt;#cmdoption-nsupdate-l&gt;; it does this when a zone is configured with <b>update-policy local;</b>. <b>ddns-confgen</b> is only needed when a more elaborate configuration is required: for instance, if <b>nsupdate</b> &lt;#std-iscman-nsupdate&gt; is to be used from a remote system.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-a algorithm</b></dt> 
<dd>This option specifies the algorithm to use for the TSIG key. Available choices are: hmac-md5, hmac-sha1, hmac-sha224, hmac-sha256, hmac-sha384, and hmac-sha512. The default is hmac-sha256. Options are case-insensitive, and the &quot;hmac-&quot; prefix may be omitted.</dd>
</dl><dl> 
<dt><b>-h</b></dt> 
<dd>This option prints a short summary of options and arguments.</dd>
</dl><dl> 
<dt><b>-k keyname</b></dt> 
<dd>This option specifies the key name of the DDNS authentication key. The default is <b>ddns-key</b> when neither the <b>-s</b> nor <b>-z</b> option is specified; otherwise, the default is <b>ddns-key</b> as a separate label followed by the argument of the option, e.g., <b>ddns-key.example.com.</b> The key name must have the format of a valid domain name, consisting of letters, digits, hyphens, and periods.</dd>
</dl><dl> 
<dt><b>-q</b></dt> 
<dd>This option enables quiet mode, which prints only the key, with no explanatory text or usage examples. This is essentially identical to <b>tsig-keygen</b> &lt;#std-iscman-tsig-keygen&gt;.</dd>
</dl><dl> 
<dt><b>-s name</b></dt> 
<dd>This option generates a configuration example to allow dynamic updates of a single hostname. The example <b>named.conf</b> &lt;#std-iscman-named.conf&gt; text shows how to set an update policy for the specified name using the &quot;name&quot; nametype. The default key name is <b>ddns-key.name</b>. Note that the &quot;self&quot; nametype cannot be used, since the name to be updated may differ from the key name. This option cannot be used with the <b>-z</b> option.</dd>
</dl><dl> 
<dt><b>-z zone</b></dt> 
<dd>This option generates a configuration example to allow dynamic updates of a zone. The example <b>named.conf</b> &lt;#std-iscman-named.conf&gt; text shows how to set an update policy for the specified zone using the &quot;zonesub&quot; nametype, allowing updates to all subdomain names within that zone. This option cannot be used with the <b>-s</b> option.</dd>
</dl><h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-nsupdate/">nsupdate</a>(1)</b> &lt;#std-iscman-nsupdate&gt;, <b><a href="/docs/linux/man/5-named-conf/">named.conf</a>(5)</b> &lt;#std-iscman-named.conf&gt;, <b><a href="/docs/linux/man/8-named/">named</a>(8)</b> &lt;#std-iscman-named&gt;, BIND 9 Administrator Reference Manual.</p> <h2>Author</h2>
<p>Internet Systems Consortium</p> <h2>Copyright</h2>
<p>2026, Internet Systems Consortium</p>
