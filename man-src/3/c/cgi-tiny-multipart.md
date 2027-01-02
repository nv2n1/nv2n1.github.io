---
title: "CGI::Tiny::Multipart(3)"
name: "cgi-tiny-multipart"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-tiny-multipart/"
description: "CGI::Tiny::Multipart – Tiny multipart/form-data form parser"
---

<p>CGI::Tiny::Multipart – Tiny multipart/form-data form parser</p> <h2>SYNOPSIS</h2>
<pre><code>  use CGI::Tiny::Multipart qw(extract_multipart_boundary parse_multipart_form_data);
  my $boundary = extract_multipart_boundary($content_type) // die "Failed to parse multipart boundary";
  my $parts = parse_multipart_form_data($fh, $content_length, $boundary) // die "Malformed multipart/form-data content";</code></pre><h2>DESCRIPTION</h2>
<p>CGI::Tiny::Multipart is a tiny &quot;multipart/form-data&quot; parser for CGI::Tiny, based on RFC 2388 &lt;https://datatracker.ietf.org/doc/html/rfc2388&gt; and RFC 7578 &lt;https://datatracker.ietf.org/doc/html/rfc7578&gt;.</p> <h2>FUNCTIONS</h2>
<p>The following functions are exported on request.</p> <h3>extract_multipart_boundary</h3>
<pre>  my $boundary = extract_multipart_boundary($content_type);
</pre>
<p>Extracts the multipart boundary from a &quot;Content-Type&quot; header. Returns &quot;undef&quot; if the boundary was not found.</p> <h3>parse_multipart_form_data</h3>
<pre>  my $parts = parse_multipart_form_data($fh, $content_length, $boundary, \%options);
  my $parts = parse_multipart_form_data(\$bytes, length($bytes), $boundary, \%options);
</pre>
<p>Parses &quot;multipart/form-data&quot; request content into an ordered array reference, or returns &quot;undef&quot; if the request content is malformed and cannot be parsed. The input parameter may be a filehandle, which will have &quot;binmode&quot; applied to remove any translation layers, or a scalar reference to a string containing the request content. Bytes will be read from the input up to the specified $content_length.</p>
<p>The following options may be specified in an optional hashref parameter:</p>
<dl> 
<dt>buffer_size</dt> 
<dd> <pre>  buffer_size =&gt; 262144
    </pre> <p>Buffer size (number of bytes to read at once) for reading the request body from an input filehandle. Defaults to 262144 (256 KiB). A value of 0 will use the default value.</p> </dd> 
<dt>parse_as_files</dt> 
<dd> <pre>  parse_as_files =&gt; 1
  parse_as_files =&gt; 0
    </pre> <p>If set to a true value, all form field values will be parsed as file uploads, calling &quot;on_file_buffer&quot; or storing the contents in a tempfile. If set to a false (but defined) value, all form field values will be returned as &quot;content&quot;, even file uploads. By default, text field values will be returned as &quot;content&quot; and file uploads will be parsed by &quot;on_file_buffer&quot; or stored in tempfiles.</p> </dd> 
<dt>on_file_buffer</dt> 
<dd> <pre>  on_file_buffer =&gt; sub { my ($bytes, $hashref, $eof) = @_; }
    </pre> <p>Callback for custom parsing of file upload form fields. If specified, it will be called with each (possibly empty) chunk of file contents that is read from the form as bytes. The hash reference representing this form field is passed as the second argument. The third argument will be true the last time the callback is called for a particular form field.</p> <p>The hash reference passed to the callback persists between calls for the same form field, and is the same hash reference that will ultimately be returned to represent the form field. It will contain the &quot;headers&quot;, undecoded &quot;name&quot; and &quot;filename&quot;, and &quot;size&quot; of contents read so far (including the bytes just passed to the callback). Modifying these values may result in unexpected behavior, but other modifications to the hash reference are allowed.</p> <p>If &quot;on_file_buffer&quot; is not specified, file uploads will be stored in &quot;file&quot; as a File::Temp object created with &quot;tempfile_args&quot;.</p>  <pre>  # approximate the default behavior
  on_file_buffer =&gt; sub {
    my ($bytes, $hashref, $eof) = @_;
    $hashref-&gt;{file} //= File::Temp-&gt;new;
    print {$hashref-&gt;{file}} $bytes;
    if ($eof) {
      $hashref-&gt;{file}-&gt;flush;
      seek $hashref-&gt;{file}, 0, 0;
    }
  }
    </pre> </dd> 
<dt>tempfile_args</dt> 
<dd> <pre>  tempfile_args =&gt; [TEMPLATE =&gt; 'tempXXXXX', SUFFIX =&gt; '.dat']
    </pre> <p>Arguments to pass to the File::Temp constructor when creating tempfiles for file uploads. By default no arguments are passed. Not used if a custom &quot;on_file_buffer&quot; callback is passed.</p> </dd> 
<dt>discard_files</dt> 
<dd> <pre>  discard_files =&gt; 1
    </pre> <p>If set to a true value, file upload field contents will be discarded without calling &quot;on_file_buffer&quot;, and neither &quot;content&quot; nor &quot;file&quot; will be provided for those form fields. Note that this discards the contents of form fields with a defined &quot;filename&quot; regardless of the &quot;parse_as_files&quot; setting.</p> </dd>
</dl>
<p>Form fields are represented as hash references containing:</p>
<dl> 
<dt>headers</dt> 
<dd>Hash reference of form field headers. Header names are represented in lowercase.</dd> 
<dt>name</dt> 
<dd>Form field name from &quot;Content-Disposition&quot; header, undecoded.</dd> 
<dt>filename</dt> 
<dd>Filename from &quot;Content-Disposition&quot; header if present, undecoded.</dd> 
<dt>size</dt> 
<dd>Size of form field contents in bytes.</dd> 
<dt>content</dt> 
<dd>Form field contents as undecoded bytes, for form fields without a defined &quot;filename&quot;, or for all form fields if the &quot;parse_as_files&quot; option was set to a false value. File uploads are stored in a temporary &quot;file&quot; instead by default.</dd> 
<dt>file</dt> 
<dd>File::Temp object referencing temporary file containing the form field contents, for form fields with a defined &quot;filename&quot;, or for all form fields if the &quot;parse_as_files&quot; option was set to a true value.</dd>
</dl> <h2>BUGS</h2>
<p>Report any issues on the public bugtracker.</p> <h2>AUTHOR</h2>
<p>Dan Book &lt;dbook@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2021 by Dan Book.</p>
<p>This is free software, licensed under:</p>

<pre>  The Artistic License 2.0 (GPL Compatible)
</pre> <h2>SEE ALSO</h2>
<p>HTTP::Body::MultiPart</p>
