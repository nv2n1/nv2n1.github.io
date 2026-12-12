---

title: "euare-servercertupload(1)"
name: "euare-servercertupload"
section: "1"
letter: "e"
url: "/docs/linux/man/1-euare-servercertupload/"
description: "euare-servercertupload – Upload a server certificate"
---

<p> euare-servercertupload &#8211; Upload a server certificate</p>
<h2>SYNOPSIS</h2>
<p> euare-servercertupload (<code>-c</code> CERT_CONTENT | <code>--certificate-file</code> FILE)</p>
<dl>
<dt>(<code>--private-key</code> KEY | <code>--private-key-file</code> FILE)</dt>
<dd> [&#8211;certificate-chain CHAIN | <code>--certificate-chain-file</code> FILE] [-p PATH] [&#8211;as-account ACCOUNT] [-U URL] [&#8211;region USER [at] REGION] [-I KEY_ID] [-S KEY] [&#8211;security-token TOKEN] [&#8211;debug] [&#8211;debugger] [&#8211;version] [-h] CERT</dd></dl>
<h2>DESCRIPTION</h2>
<p> Upload a server certificate</p>
<h3>positional arguments:</h3>
<dl>
<dt>CERT</dt>
<dd> name to give the new server certificate (required)</dd></dl>
<h3>optional arguments:</h3>
<dl>
<dt><code>-c</code> CERT_CONTENT, <code>--certificate-body</code> CERT_CONTENT</dt>
<dd> PEM-encoded certificate</dd>
<dt><code>--certificate-file</code> FILE</dt>
<dd> file containing the PEM-encoded certificate</dd>
<dt><code>--private-key</code> KEY</dt>
<dd> PEM-encoded private key</dd>
<dt><code>--private-key-file</code> FILE</dt>
<dd> file containing the PEM-encoded private key</dd>
<dt><code>--certificate-chain</code> CHAIN</dt>
<dd> PEM-encoded certificate chain. This is typically the PEM-encoded certificates of the chain, concatenated together.</dd>
<dt><code>--certificate-chain-file</code> FILE</dt>
<dd> file containing the PEM-encoded certificate chain. This is typically the PEM-encoded certificates of the chain, concatenated together.</dd>
<dt><code>-p</code> PATH, <code>--path</code> PATH</dt>
<dd> path for the new server certificate (default: &quot;/&quot;)</dd>
<dt><code>--as-account</code> ACCOUNT</dt>
<dd> [Eucalyptus cloud admin only] run this command as the administrator of another account</dd>
<dt><code>-U</code> URL, <code>--url</code> URL</dt>
<dd> identity service endpoint URL</dd>
<dt><code>--region</code> USER [at] REGION</dt>
<dd> region and/or user names to search when looking up config file data</dd>
<dt> <code>-I</code> KEY_ID, <code>--access-key-id</code> KEY_ID</dt>
<dt> <code>-S</code> KEY, <code>--secret-key</code> KEY</dt>
<dt> <code>--security-token</code> TOKEN</dt>
<dt><code>--debug</code></dt>
<dd>show debugging output</dd>
<dt><code>--debugger</code></dt>
<dd> launch interactive debugger on error</dd>
<dt><code>--version</code></dt>
<dd> show the program&#8217;s version and exit</dd>
<dt><code>-h</code>, <code>--help</code></dt>
<dd> show this help message and exit </dd>
</dl>
