---
title: "Dancer::Request::Upload(3)"
name: "dancer-request-upload"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer-request-upload/"
description: "Dancer::Request::Upload – class representing file uploads requests"
---

<p>Dancer::Request::Upload – class representing file uploads requests</p> <h2>VERSION</h2>
<p>version 1.3522</p> <h2>SYNOPSIS</h2>
<pre><code>    # somewhere in your view:
    &lt;form action="/upload" method="POST" enctype="multipart/form-data"&gt;
      &lt;input type="file" name="filename"&gt;
      &lt;input type="submit"&gt;
    &lt;/form&gt;
   
    # and then in your application handler:
    post '/upload' =&gt; sub {
      my $file = request-&gt;upload('filename');
      $file-&gt;copy_to($upload_dir);  # or whatever you need
    };</code></pre><h2>DESCRIPTION</h2>
<p>This class implements a representation of file uploads for Dancer. These objects are accessible within route handlers via the request-&gt;uploads keyword. See Dancer::Request for details.</p> <h2>METHODS</h2>
<dl> 
<dt>filename</dt> 
<dd>Returns the filename as sent by the client.</dd> 
<dt>basename</dt> 
<dd>Returns basename for &quot;filename&quot;.</dd> 
<dt>tempname</dt> 
<dd>Returns the name of the temporary file the data has been saved to. <p>This will be in e.g. /tmp, and given a random name, with no file extension.</p> </dd> 
<dt>link_to</dt> 
<dd>Creates a hard link to the temporary file. Returns true for success, false for failure.  <pre>    $upload-&gt;link_to('/path/to/target');
    </pre> </dd> 
<dt>file_handle</dt> 
<dd>Returns a read-only file handle on the temporary file.</dd> 
<dt>content</dt> 
<dd>Returns a scalar containing the contents of the temporary file.</dd> 
<dt>copy_to</dt> 
<dd>Copies the temporary file using File::Copy. Returns true for success, false for failure.  <pre>    $upload-&gt;copy_to('/path/to/target')
    </pre> </dd> 
<dt>size</dt> 
<dd>The size of the upload, in bytes.</dd> 
<dt>headers</dt> 
<dd>Returns a hash ref of the headers associated with this upload.</dd> 
<dt>type</dt> 
<dd>The Content-Type of this upload.</dd>
</dl> <h2>AUTHORS</h2>
<p>This module as been written by Alexis Sukrieh, heavily based on Plack::Request::Upload. Kudos to Plack authors.</p> <h2>SEE ALSO</h2>
<p>Dancer</p> <h2>AUTHOR</h2>
<p>Dancer Core Developers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by Alexis Sukrieh.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
