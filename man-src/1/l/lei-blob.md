---
title: "lei-blob(1)"
name: "lei-blob"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lei-blob/"
description: "lei-blob – display a git blob, reconstructing from mail if necessary"
---

<p>lei-blob – display a git blob, reconstructing from mail if necessary</p> <h2>SYNOPSIS</h2>
<pre><code>lei blob [OPTIONS] OID</code></pre><h2>DESCRIPTION</h2>
<p>Display a git blob. The blob may correspond to a message from the local store, any local external, or blobs associated with a project git repository (if run from a git (working) directory). For blobs which do not exist, it will attempt to recreate the blob using patch emails.</p> <h2>OPTIONS</h2>
<dl> 
<dt>--git-dir=DIR</dt> 
<dd>Specify an additional .git/ directory to scan. This option may be given multiple times. <p>Default: the output of &quot;git rev-parse --git-dir&quot;</p> </dd> 
<dt>--no-cwd</dt> 
<dd>Do not look in the git repository of the current working directory.</dd> 
<dt>--no-mail</dt> 
<dd>Do not look in mail storage for &quot;OID&quot;. This is implied by &quot;--oid-a&quot;, &quot;--path-a&quot;, and &quot;--path-b&quot;.</dd> 
<dt>-A OID-A</dt> 
 
<dt>--oid-a=OID-A</dt> 
<dd>Provide pre-image object ID as a hint for reconstructing &quot;OID&quot;.</dd> 
<dt>-a PATH-A</dt> 
 
<dt>--path-a=PATH-A</dt> 
<dd>Provide pre-image pathname as a hint for reconstructing &quot;OID&quot;.</dd> 
<dt>-b PATH-B</dt> 
 
<dt>--path-b=PATH-B</dt> 
<dd>Provide post-image pathname as a hint for reconstructing &quot;OID&quot;.</dd> 
<dt>-v</dt> 
 
<dt>--verbose</dt> 
<dd>Provide more feedback on stderr.</dd>
</dl>
<p>The following options are also supported and are described in <b>lei-q</b>(1).</p>
<dl> 
<dt>--remote</dt> 
<dd>Remote externals only get queried when the blob needs to be reconstructed from patch emails.</dd> 
<dt>--no-local</dt> 
 
<dt>--no-external</dt> 
 
<dt>-I LOCATION, --include=LOCATION</dt> 
 
<dt>--exclude=LOCATION</dt> 
 
<dt>--only=LOCATION</dt> 
 
<dt>--no-import-remote</dt> 
 
<dt>--torsocks=auto|no|yes</dt> 
 
<dt>--no-torsocks</dt> 
 
<dt>--proxy=PROTOCOL://HOST[:PORT]</dt> 

</dl> <h2>CONTACT</h2>
<p>Feedback welcome via plain-text mail to &lt;mailto:meta@public-inbox.org&gt;</p>
<p>The mail archives are hosted at &lt;https://public-inbox.org/meta/&gt; and &lt;http://4uok3hntl7oi7b4uf4rtfwefqeexfzil2w6kgk2jn5z2f764irre7byd.onion/meta/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2021 all contributors &lt;mailto:meta@public-inbox.org&gt;</p>
<p>License: AGPL-3.0+ &lt;https://www.gnu.org/licenses/agpl-3.0.txt&gt;</p> <h2>SEE ALSO</h2>
<p><b>lei-add-external</b>(1), <b>lei-q</b>(1)</p>
