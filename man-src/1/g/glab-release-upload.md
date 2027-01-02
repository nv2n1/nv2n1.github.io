---
title: "glab-release-upload(1)"
name: "glab-release-upload"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glab-release-upload/"
description: "glab-release-upload – Upload release asset files or links to a GitLab release."
---

<p>glab-release-upload – Upload release asset files or links to a GitLab release.</p>

 <h2>SYNOPSIS</h2>
<pre><code>glab release upload [...] [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Upload release assets to a GitLab release.</p>

<p>Define the display name by appending '#' after the filename. The link type comes after the display name, like this: 'myfile.tar.gz#My display name#package'</p>

 <h2>OPTIONS</h2>
<p><b>-a</b>, <b>--assets-links</b>=&quot;&quot; 	<b>JSON</b> string representation of assets links, like: <b>--assets-links='[{&quot;name&quot;: &quot;Asset1&quot;, &quot;url&quot;:&quot;https://&lt;domain&gt;/some/location/1&quot;, &quot;link_type&quot;: &quot;other&quot;, &quot;direct_asset_path&quot;: &quot;path/to/file&quot;}]'.</b></p>

 <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<p><b>--help</b>[=false] 	Show help for this command.</p>

<p><b>-R</b>, <b>--repo</b>=&quot;&quot; 	Select another repository. Can use either <b>OWNER/REPO</b> or <b>GROUP/NAMESPACE/REPO</b> format. Also accepts full URL or Git URL.</p>

 <h2>EXAMPLE</h2>
<pre># Upload a release asset with a display name. 'Type' defaults to 'other'.
$ glab release upload v1.0.1 '/path/to/asset.zip#My display label'
# Upload a release asset with a display name and type.
$ glab release upload v1.0.1 '/path/to/asset.png#My display label#image'
# Upload all assets in a specified folder. 'Type' defaults to 'other'.
$ glab release upload v1.0.1 ./dist/*
# Upload all tarballs in a specified folder. 'Type' defaults to 'other'.
$ glab release upload v1.0.1 ./dist/*.tar.gz
# Upload release assets links specified as JSON string
$ glab release upload v1.0.1 --assets-links='
  [
    {
      &quot;name&quot;: &quot;Asset1&quot;,
      &quot;url&quot;:&quot;https://&lt;domain&gt;/some/location/1&quot;,
      &quot;link_type&quot;: &quot;other&quot;,
      &quot;direct_asset_path&quot;: &quot;path/to/file&quot;
    }
  ]'
</pre>

 <h2>SEE ALSO</h2>
<p><b>glab-release(1)</b></p>
