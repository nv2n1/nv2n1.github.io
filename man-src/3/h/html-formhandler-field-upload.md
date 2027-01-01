---
title: "HTML::FormHandler::Field::Upload(3)"
name: "html-formhandler-field-upload"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formhandler-field-upload/"
description: "HTML::FormHandler::Field::Upload – file upload field"
---

<p>HTML::FormHandler::Field::Upload – file upload field</p> <h2>VERSION</h2>
<p>version 0.40068</p> <h2>DESCRIPTION</h2>
<p>This field is designed to be used with a blessed object with a 'size' method, such as Catalyst::Request::Upload, or a filehandle. Validates that the file is not empty and is within the 'min_size' and 'max_size' limits (limits are in bytes). A form containing this field must have the enctype set.</p>

<pre>    package My::Form::Upload;
    use HTML::FormHandler::Moose;
    extends 'HTML::FormHandler';
    has '+enctype' =&gt; ( default =&gt; 'multipart/form-data');
    has_field 'file' =&gt; ( type =&gt; 'Upload', max_size =&gt; '2000000' );
    has_field 'submit' =&gt; ( type =&gt; 'Submit', value =&gt; 'Upload' );
</pre>
<p>In your controller:</p>

<pre>    my $form = My::Form::Upload-&gt;new;
    my @params = ( file =&gt; $c-&gt;req-&gt;upload('file') )
             if $c-&gt;req-&gt;method eq 'POST';
    $form-&gt;process( params =&gt; { @params } );
    return unless ( $form-&gt;validated );
</pre>
<p>You can set the min_size and max_size limits to undef if you don't want them to be validated.</p> <h2>DEPENDENCIES</h2> <h3>widget</h3>
<p>Widget type is 'upload'</p> <h2>AUTHOR</h2>
<p>FormHandler Contributors - see HTML::FormHandler</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Gerda Shank.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
