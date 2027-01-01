---
title: "Plack::Request::Upload(3)"
name: "plack-request-upload"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plack-request-upload/"
description: "Plack::Request::Upload – handles file upload requests"
---

<p>Plack::Request::Upload – handles file upload requests</p> <h2>SYNOPSIS</h2>
<pre><code>  # $req is Plack::Request
  my $upload = $req-&gt;uploads-&gt;{field};
  $upload-&gt;size;
  $upload-&gt;path;
  $upload-&gt;content_type;
  $upload-&gt;basename;</code></pre><h2>METHODS</h2>
<dl> 
<dt>size</dt> 
<dd>Returns the size of Uploaded file.</dd> 
<dt>path</dt> 
<dd>Returns the path to the temporary file where uploaded file is saved.</dd> 
<dt>content_type</dt> 
<dd>Returns the content type of the uploaded file.</dd> 
<dt>filename</dt> 
<dd>Returns the original filename in the client.</dd> 
<dt>basename</dt> 
<dd>Returns basename for &quot;filename&quot;.</dd>
</dl> <h2>AUTHORS</h2>
<p>Kazuhiro Osawa</p>
<p>Tatsuhiko Miyagawa</p> <h2>SEE ALSO</h2>
<p>Plack::Request, Catalyst::Request::Upload</p>
