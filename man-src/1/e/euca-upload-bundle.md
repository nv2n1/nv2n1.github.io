---

title: "euca-upload-bundle(1)"
name: "euca-upload-bundle"
section: "1"
letter: "e"
url: "/docs/linux/man/1-euca-upload-bundle/"
description: "euca-upload-bundle – Upload a bundle prepared by euca-bundle-image to the cloud"
---

<p> euca-upload-bundle &#8211; Upload a bundle prepared by euca-bundle-image to the cloud</p>
<h2>SYNOPSIS</h2>
<p> euca-upload-bundle <code>-m</code> FILE [-d DIR] [&#8211;skipmanifest] <code>-b</code> BUCKET[/PREFIX]</p>
<dl>
<dt>[&#8211;acl {public-read,aws-exec-read,ec2-bundle-read}]</dt>
<dd> [&#8211;upload-policy POLICY | <code>--upload-policy-file</code> FILE] [&#8211;upload-policy-signature SIGNATURE] [&#8211;location LOCATION] [&#8211;retry] [&#8211;progress | <code>--no-progress]</code> [-U URL] [&#8211;region USER [at] REGION] [-I KEY_ID] [-S KEY] [&#8211;security-token TOKEN] [&#8211;debug] [&#8211;debugger] [&#8211;version] [-h]</dd></dl>
<h2>DESCRIPTION</h2>
<p> Upload a bundle prepared by euca-bundle-image to the cloud</p>
<h3>optional arguments:</h3>
<dl>
<dt><code>-m</code> FILE, <code>--manifest</code> FILE</dt>
<dd> manifest for the bundle to upload (required)</dd>
<dt><code>-d</code> DIR, <code>--directory</code> DIR</dt>
<dd> directory that contains the bundle parts (default: directory that contains the manifest)</dd>
<dt><code>--skipmanifest</code></dt>
<dd> do not upload the manifest</dd>
<dt><code>-b</code> BUCKET[/PREFIX], <code>--bucket</code> BUCKET[/PREFIX]</dt>
<dd> bucket to upload the bundle to (required)</dd>
<dt><code>--acl</code> {public-read,aws-exec-read,ec2-bundle-read}</dt>
<dd> canned ACL policy to apply to the bundle (default: aws-exec-read)</dd>
<dt><code>--upload-policy</code> POLICY</dt>
<dd> upload policy to use for authorization</dd>
<dt><code>--upload-policy-file</code> FILE</dt>
<dd> file containing an upload policy to use for authorization</dd>
<dt><code>--upload-policy-signature</code> SIGNATURE</dt>
<dd> signature for the upload policy (required when an &#8216;upload policy is used)</dd>
<dt><code>--location</code> LOCATION</dt>
<dd> location constraint of the destination bucket (default: inferred from s3-location-constraint in configuration, or otherwise none)</dd>
<dt><code>--retry</code></dt>
<dd> retry failed uploads up to 5 times</dd>
<dt><code>--progress</code></dt>
<dd> show progress (the default when run interactively)</dd>
<dt><code>--no-progress</code></dt>
<dd> do not show progress (the default when run noninteractively)</dd>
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
