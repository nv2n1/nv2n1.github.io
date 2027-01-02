---
title: "Data::FormValidator::Constraints::Upload(3)"
name: "data-formvalidator-constraints-upload"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-formvalidator-constraints-upload/"
description: "Data::FormValidator::Constraints::Upload – Validate File Uploads"
---

<p>Data::FormValidator::Constraints::Upload – Validate File Uploads</p> <h2>SYNOPSIS</h2>
<pre><code>    # Be sure to use a CGI.pm or CGI::Simple object as the form
    # input when using this constraint
    my $q = CGI-&gt;new;
    use Data::FormValidator::Constraints::Upload qw(
            file_format
            file_max_bytes
            image_max_dimensions
            image_min_dimensions
    );
    my $dfv = Data::FormValidator-&gt;check($q,$my_profile);
    # In a Data::FormValidator Profile:
    constraint_methods =&gt; {
        image_name =&gt; [
            file_format(),
            file_max_bytes(10),
            image_max_dimensions(200,200),
            image_min_dimensions(100,100),
         ],
    }</code></pre><h2>DESCRIPTION</h2>
<p><b>Note:</b> This is a new module is a new addition to Data::FormValidator and is should be considered &quot;Beta&quot;.</p>
<p>These module is meant to be used in conjunction with the Data::FormValidator module to automate the task of validating uploaded files. The following validation routines are supplied.</p>
<p>To use any of them, the input data passed to Data::FormValidator must be a CGI.pm object.</p>
<dl> 
<dt>file_format</dt> 
<dd>This function checks the format of the file, based on the MIME type if it's available, and a case-insensitive version of the file extension otherwise. By default, it tries to validate JPEG, GIF and PNG images. The params are:  <pre> optional hash reference of parameters. A key named I&lt;mime_types&gt; points to
 array references of valid values.
   file_format( mime_types =&gt; [qw!image/jpeg image/gif image/png!] );
    </pre> <p>Calling this function sets some meta data which can be retrieved through the &quot;meta()&quot; method of the Data::FormValidator::Results object. The meta data added is &quot;extension&quot; and &quot;mime_type&quot;.</p> <p>The MIME type of the file will first be tried to figured out by using the &lt;File::MMagic&gt; module to examine the file. If that doesn't turn up a result, we'll use a MIME type from the browser if one has been provided. Otherwise, we give up. The extension we return is based on the MIME type we found, rather than trusting the one that was uploaded.</p> <p><b>NOTE:</b> if we have to fall back to using the MIME type provided by the browser, we access it from the original <i>input</i> data and not the <i>filtered</i> data. This should only cause issue when you have used a filter to alter the type of file that was uploaded (e.g. image conversion).</p> </dd> 
<dt>file_max_bytes</dt> 
<dd>This function checks the maximum size of an uploaded file. By default, it checks to make sure files are smaller than 1 Meg. The params are:  <pre> reference to max file size in bytes
    file_max_bytes(1024), # 1 k
    </pre> <p>Calling this function sets some meta data which can be retrieved through the &quot;meta()&quot; method of the Data::FormValidator::Results object. The meta data added is &quot;bytes&quot;.</p> </dd> 
<dt>image_max_dimensions</dt> 
<dd>This function checks to make sure an uploaded image is no longer than some maximum dimensions. The params are:  <pre> reference to max pixel width
 reference to max pixel height
    image_max_dimensions(200,200),
    </pre> <p>Calling this function sets some meta data which can be retrieved through the &quot;meta()&quot; method of the Data::FormValidator::Results object. The meta data added is &quot;width&quot; and &quot;height&quot;.</p> </dd> 
<dt>image_min_dimensions</dt> 
<dd>This function checks to make sure an uploaded image is longer than some minimum dimensions. The params are:  <pre> reference to min pixel width
 reference to min pixel height
    image_min_dimensions(100,100),
    </pre> <p>Calling this function sets some meta data which can be retrieved through the &quot;meta()&quot; method of the Data::FormValidator::Results object. The meta data added is &quot;width&quot; and &quot;height&quot;.</p> </dd>
</dl> <h3>BACKWARDS COMPATIBILITY</h3>
<p>An older more awkward interface to the constraints in this module is still supported. To use it, you have to load the package with 'validator_packages', and call each constraint in a hashref style, passing the parameters by reference. It looks like this:</p>

<pre>    validator_packages =&gt; [qw(Data::FormValidator::Constraints::Upload)],
    constraints =&gt; {
        image_name =&gt; [
            {
                constraint_method =&gt; 'image_max_dimensions',
                params =&gt; [\200,\200],
            }
         ],
    }
</pre>
<p>I told you it was more awkward. That was before I grokked the magic of closures, which is what drives the current interface.</p> <h2>SEE ALSO</h2>
<p>FileMetadata, Data::FormValidator, CGI, perl</p> <h2>AUTHOR</h2>
<p>Mark Stosberg, &lt;mark@summersault.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2003-2005 by Mark Stosberg</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
