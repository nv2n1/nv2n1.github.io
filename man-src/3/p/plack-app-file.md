---
title: "Plack::App::File(3)"
name: "plack-app-file"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plack-app-file/"
description: "Plack::App::File – Serve static files from root directory"
---

<p>Plack::App::File – Serve static files from root directory</p> <h2>SYNOPSIS</h2>
<pre><code>  use Plack::App::File;
  my $app = Plack::App::File-&gt;new(root =&gt; "/path/to/htdocs")-&gt;to_app;
  # Or map the path to a specific file
  use Plack::Builder;
  builder {
      mount "/favicon.ico" =&gt; Plack::App::File-&gt;new(file =&gt; '/path/to/favicon.ico')-&gt;to_app;
  };</code></pre><h2>DESCRIPTION</h2>
<p>This is a static file server PSGI application, and internally used by Plack::Middleware::Static. This application serves files from the document root if the path matches with the local file. Use Plack::App::Directory if you want to list files in the directory as well.</p> <h2>CONFIGURATION</h2>
<dl> 
<dt>root</dt> 
<dd>Document root directory. Defaults to &quot;.&quot; (current directory)</dd> 
<dt>file</dt> 
<dd>The file path to create responses from. Optional. <p>If it's set the application would <b>ALWAYS</b> create a response out of the file and there will be no security check etc. (hence fast). If it's not set, the application uses &quot;root&quot; to find the matching file.</p> </dd> 
<dt>encoding</dt> 
<dd>Set the file encoding for text files. Defaults to &quot;utf-8&quot;.</dd> 
<dt>content_type</dt> 
<dd>Set the file content type. If not set Plack::MIME will try to detect it based on the file extension or fall back to &quot;text/plain&quot;. Can be set to a callback which should work on $_[0] to check full path file name.</dd>
</dl> <h2>AUTHOR</h2>
<p>Tatsuhiko Miyagawa</p> <h2>SEE ALSO</h2>
<p>Plack::Middleware::Static Plack::App::Directory</p>
