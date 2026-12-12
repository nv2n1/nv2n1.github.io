---

title: "euca-download-and-unbundle(1)"
name: "euca-download-and-unbundle"
section: "1"
letter: "e"
url: "/docs/linux/man/1-euca-download-and-unbundle/"
description: "euca-download-and-unbundle – Download and unbundle a bundled image from the cloud"
---

<p> euca-download-and-unbundle &#8211; Download and unbundle a bundled image from the cloud</p>
<h2>SYNOPSIS</h2>
<p> euca-download-and-unbundle [-d (FILE | DIR)] [-k PRIVATEKEY]</p>
<dl>
<dt>[&#8211;progress | <code>--no-progress]</code> <code>-b</code></dt>
<dd> BUCKET[/PREFIX] (<code>-m</code> MANIFEST | <code>-p</code> MANIFEST | <code>--local-manifest</code> FILE) [-U URL] [&#8211;region USER [at] REGION] [-I KEY_ID] [-S KEY] [&#8211;security-token TOKEN] [&#8211;debug] [&#8211;debugger] [&#8211;version] [-h]</dd></dl>
<h2>DESCRIPTION</h2>
<p> Download and unbundle a bundled image from the cloud</p>
<h2>DESCRIPTION</h2>
<p> The key used to unbundle the image must match a certificate that was used to bundle it.</p>
<h3>optional arguments:</h3>
<dl>
<dt><code>-d</code> (FILE | DIR), <code>--destination</code> (FILE | DIR)</dt>
<dd> where to place the unbundled image (default: current directory)</dd>
<dt><code>-k</code> PRIVATEKEY, <code>--privatekey</code> PRIVATEKEY</dt>
<dd> file containing the private key to decrypt the bundle with. This must match a certificate used when bundling the image.</dd>
<dt><code>--progress</code></dt>
<dd> show progress (the default when run interactively)</dd>
<dt><code>--no-progress</code></dt>
<dd> do not show progress (the default when run noninteractively)</dd>
<dt><code>-b</code> BUCKET[/PREFIX], <code>--bucket</code> BUCKET[/PREFIX]</dt>
<dd> the bucket that contains the bundle, with an optional path prefix (required)</dd>
<dt><code>-m</code> MANIFEST, <code>--manifest</code> MANIFEST</dt>
<dd> the manifest&#8217;s complete file name, not including any path that may be specified using <code>-b</code></dd>
<dt><code>-p</code> MANIFEST, <code>--prefix</code> MANIFEST</dt>
<dd> the portion of the manifest&#8217;s file name that precedes &quot;.manifest.xml&quot;</dd>
<dt><code>--local-manifest</code> FILE</dt>
<dd> use a manifest on disk and ignore any that appear on the server</dd>
<dt><code>-U</code> URL, <code>--url</code> URL</dt>
<dd> object storage service endpoint URL</dd>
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
