---

title: "euca-download-bundle(1)"
name: "euca-download-bundle"
section: "1"
letter: "e"
url: "/docs/linux/man/1-euca-download-bundle/"
description: "euca-download-bundle – Download a bundled image from the cloud"
---

<p> euca-download-bundle &#8211; Download a bundled image from the cloud</p>
<h2>SYNOPSIS</h2>
<p> euca-download-bundle [-d DIR] [&#8211;progress | <code>--no-progress]</code> <code>-b</code></p>
<dl>
<dt>BUCKET[/PREFIX]</dt>
<dd> (<code>-m</code> MANIFEST | <code>-p</code> MANIFEST | <code>--local-manifest</code> FILE) [-U URL] [&#8211;region USER [at] REGION] [-I KEY_ID] [-S KEY] [&#8211;security-token TOKEN] [&#8211;debug] [&#8211;debugger] [&#8211;version] [-h]</dd></dl>
<h2>DESCRIPTION</h2>
<p> Download a bundled image from the cloud</p>
<h2>DESCRIPTION</h2>
<p> You must run euca-unbundle-image on the bundle you download to obtain the original image.</p>
<h3>optional arguments:</h3>
<dl>
<dt><code>-d</code> DIR, <code>--directory</code> DIR</dt>
<dd> the directory to download the bundle parts to, or &quot;-&quot; to write the bundled image to stdout</dd>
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
