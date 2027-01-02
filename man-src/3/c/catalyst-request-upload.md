---
title: "Catalyst::Request::Upload(3)"
name: "catalyst-request-upload"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-request-upload/"
description: "Catalyst::Request::Upload – handles file upload requests"
---

<p>Catalyst::Request::Upload – handles file upload requests</p> <h2>SYNOPSIS</h2>
<pre><code>    my $upload = $c-&gt;req-&gt;upload('field');
    $upload-&gt;basename;
    $upload-&gt;copy_to;
    $upload-&gt;fh;
    $upload-&gt;decoded_fh
    $upload-&gt;filename;
    $upload-&gt;headers;
    $upload-&gt;link_to;
    $upload-&gt;size;
    $upload-&gt;slurp;
    $upload-&gt;decoded_slurp;
    $upload-&gt;tempname;
    $upload-&gt;type;
    $upload-&gt;charset;</code></pre><p>To specify where Catalyst should put the temporary files, set the 'uploadtmp' option in the Catalyst config. If unset, Catalyst will use the system temp dir.</p><pre><code>    __PACKAGE__-&gt;config( uploadtmp =&gt; '/path/to/tmpdir' );</code></pre><p>See also Catalyst.</p><h2>DESCRIPTION</h2>
<p>This class provides accessors and methods to handle client upload requests.</p> <h2>METHODS</h2> <h3>$upload-&gt;new</h3>
<p>Simple constructor.</p> <h3>$upload-&gt;copy_to</h3>
<p>Copies the temporary file using File::Copy. Returns true for success, false for failure.</p>

<pre>     $upload-&gt;copy_to('/path/to/target');
</pre>
<p>Please note the filename used for the copy target is the 'tempname' that is the actual filename on the filesystem, NOT the 'filename' that was part of the upload headers. This might seem counter intuitive but at this point this behavior is so established that its not something we can change.</p>
<p>You can always create your own copy routine that munges the target path as you wish.</p> <h3>$upload-&gt;is_utf8_encoded</h3>
<p>Returns true of the upload defines a character set at that value is 'UTF-8'. This does not try to inspect your upload and make any guesses if the Content Type charset is undefined.</p> <h3>$upload-&gt;fh</h3>
<p>Opens a temporary file (see tempname below) and returns an IO::File handle.</p>
<p>This is a filehandle that is opened with no additional IO Layers.</p> <h3>$upload-&gt;decoded_fh(?$encoding)</h3>
<p>Returns a filehandle that has binmode set to UTF-8 if a UTF-8 character set is found. This also accepts an override encoding value that you can use to force a particular PerlIO layer. If neither are found the filehandle is set to :raw.</p>
<p>This is useful if you are pulling the file into code and inspecting bits and maybe then sending those bits back as the response. (Please note this is not a suitable filehandle to set in the body; use &quot;fh&quot; if you are doing that).</p>
<p>Please note that using this method sets the underlying filehandle IO layer so once you use this method if you go back and use the &quot;fh&quot; method you still get the IO layer applied.</p> <h3>$upload-&gt;filename</h3>
<p>Returns the client-supplied filename.</p> <h3>$upload-&gt;headers</h3>
<p>Returns an HTTP::Headers object for the request.</p> <h3>$upload-&gt;link_to</h3>
<p>Creates a hard link to the temporary file. Returns true for success, false for failure.</p>

<pre>    $upload-&gt;link_to('/path/to/target');
</pre> <h3>$upload-&gt;size</h3>
<p>Returns the size of the uploaded file in bytes.</p> <h3>$upload-&gt;slurp(?$encoding)</h3>
<p>Optionally accepts an argument to define an IO Layer (which is applied to the filehandle via binmode; if no layer is defined the default is set to &quot;:raw&quot;.</p>
<p>Returns a scalar containing the contents of the temporary file.</p>
<p>Note that this will cause the filehandle pointed to by &quot;$upload-&gt;fh&quot; to be reset to the start of the file using seek and the file handle to be put into whatever encoding mode is applied.</p> <h3>$upload-&gt;decoded_slurp(?$encoding)</h3>
<p>Works just like &quot;slurp&quot; except we use &quot;decoded_fh&quot; instead of &quot;fh&quot; to open a filehandle to slurp. This means if your upload charset is UTF8 we binmode the filehandle to that encoding.</p> <h3>$upload-&gt;basename</h3>
<p>Returns basename for &quot;filename&quot;. This filters the name through a regexp &quot;basename =~ s|[^\w\.-]+|_|g&quot; to make it safe for filesystems that don't like advanced characters. This will of course filter UTF8 characters. If you need the exact basename unfiltered use &quot;raw_basename&quot;.</p> <h3>$upload-&gt;raw_basename</h3>
<p>Just like &quot;basename&quot; but without filtering the filename for characters that don't always write to a filesystem.</p> <h3>$upload-&gt;tempname</h3>
<p>Returns the path to the temporary file.</p> <h3>$upload-&gt;type</h3>
<p>Returns the client-supplied Content-Type.</p> <h3>$upload-&gt;charset</h3>
<p>The character set information part of the content type, if any. Useful if you need to figure out any encodings on the file upload.</p> <h3>meta</h3>
<p>Provided by Moose</p> <h2>AUTHORS</h2>
<p>Catalyst Contributors, see Catalyst.pm</p> <h2>COPYRIGHT</h2>
<p>This library is free software. You can redistribute it and/or modify it under the same terms as Perl itself.</p>
