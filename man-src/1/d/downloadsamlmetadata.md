---
title: "downloadSamlMetadata(1)"
name: "downloadsamlmetadata"
section: "1"
letter: "d"
url: "/docs/linux/man/1-downloadsamlmetadata/"
description: "downloadSamlMetadata – Script to download SAML federation metadata"
---

<p>downloadSamlMetadata – Script to download SAML federation metadata</p> <h2>SYNOPSIS</h2>
<p>downloadSamlMetadata -m &lt;metadata URL&gt; -o &lt;output file&gt; [options]</p><p>Options:</p><pre><code>    -m, --metadata          URL of metadata document
    -o, --output            Destination file
    -n, --dry-run           do not replace the existing file
    -v, --verbose           increase verbosity of output
    -h, --help              print full documentation</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-m </b><b><i>URL</i></b>, <b>--metadata=</b><b><i>URL</i></b><b></b></dt> 
<dd>Specifies the &lt;URL&gt; of the metadata document to import</dd> 
<dt><b>-o </b><b><i>FILE</i></b>, <b>--output=</b><b><i>FILE</i></b><b></b></dt> 
<dd>Specifies the &lt;FILE&gt; to which the metadata will be downloaded. If the destination file already exists, it will be atomically replaced.</dd> 
<dt><b>-n</b>, <b>--dry-run</b></dt> 
<dd>This option prevents the destination file from being replaced. It can be used for testing.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Increase verbosity during script execution</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Displays the script's documentation</dd>
</dl> <h2>SEE ALSO</h2>
<p>&lt;http://lemonldap-ng.org/&gt;</p> <h2>AUTHORS</h2>
<dl> 
<dt>Clement Oudot, &lt;clement@oodo.net&gt;</dt> 

</dl> <h2>BUG REPORT</h2>
<p>Use OW2 system to report bug or ask for features: &lt;https://gitlab.ow2.org/lemonldap-ng/lemonldap-ng/issues&gt;</p> <h2>DOWNLOAD</h2>
<p>Lemonldap::NG is available at &lt;https://lemonldap-ng.org/download&gt;</p>
