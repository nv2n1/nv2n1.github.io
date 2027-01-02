---
title: "Catalyst::View::Email::Template(3)"
name: "catalyst-view-email-template"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-view-email-template/"
description: "Catalyst::View::Email::Template – Send Templated Email from Catalyst"
---

<p>Catalyst::View::Email::Template – Send Templated Email from Catalyst</p> <h2>SYNOPSIS</h2>
<p>Sends templated mail, based upon your default view. It captures the output of the rendering path, slurps in based on mime-types and assembles a multi-part email using Email::MIME::Creator and sends it out.</p><h2>CONFIGURATION</h2>
<p>WARNING: since version 0.10 the configuration options slightly changed!</p>
<p>Use the helper to create your view:</p>

<pre>    $ script/myapp_create.pl view Email::Template Email::Template
</pre>
<p>For basic configuration look at &quot;CONFIGURATION&quot; in Catalyst::View::Email.</p>
<p>In your app configuration (example in YAML):</p>

<pre>    View::Email::Template:
        # Optional prefix to look somewhere under the existing configured
        # template  paths.
        # Default: none
        template_prefix: email
        # Define the defaults for the mail
        default:
            # Defines the default view used to render the templates.
            # If none is specified neither here nor in the stash
            # Catalysts default view is used.
            # Warning: if you don't tell Catalyst explicit which of your views should
            # be its default one, C::V::Email::Template may choose the wrong one!
            view: TT
</pre> <h2>SENDING EMAIL</h2>
<p>Sending email works just like for Catalyst::View::Email but by specifying the template instead of the body and forwarding to your Email::Template view:</p>

<pre>    sub controller : Private {
        my ( $self, $c ) = @_;
        $c-&gt;stash-&gt;{email} = {
            to          =&gt; 'jshirley@gmail.com',
            cc          =&gt; 'abraxxa@cpan.org',
            from        =&gt; 'no-reply@foobar.com',
            subject     =&gt; 'I am a Catalyst generated email',
            template    =&gt; 'test.tt',
            content_type =&gt; 'multipart/alternative'
        };
        
        $c-&gt;forward( $c-&gt;view('Email::Template') );
    }
</pre>
<p>Alternatively if you want more control over your templates you can use the following idiom to override the defaults. If charset and encoding given, the body become properly encoded.</p>

<pre>    templates =&gt; [
        {
            template        =&gt; 'email/test.html.tt',
            content_type    =&gt; 'text/html',
            charset         =&gt; 'utf-8',
            encoding        =&gt; 'quoted-printable',
            view            =&gt; 'TT', 
        },
        {
            template        =&gt; 'email/test.plain.mason',
            content_type    =&gt; 'text/plain',
            charset         =&gt; 'utf-8',
            encoding        =&gt; 'quoted-printable',
            view            =&gt; 'Mason', 
        }
    ]
</pre> <h2>HANDLING ERRORS</h2>
<p>See &quot;HANDLING ERRORS&quot; in Catalyst::View::Email.</p> <h2>METHODS</h2>
<dl> 
<dt>generate_part</dt> 
<dd>Generates a MIME part to include in the email. Since the email is template based every template piece is a separate part that is included in the email.</dd> 
<dt>process</dt> 
<dd>The process method is called when the view is dispatched to. This creates the multipart message and then sends the message contents off to Catalyst::View::Email for processing, which in turn hands off to Email::Sender::Simple.</dd>
</dl> <h2>TODO</h2> <h3>ATTACHMENTS</h3>
<p>There needs to be a method to support attachments. What I am thinking is something along these lines:</p>

<pre>    attachments =&gt; [
        # Set the body to a file handle object, specify content_type and
        # the file name. (name is what it is sent at, not the file)
        { body =&gt; $fh, name =&gt; &quot;foo.pdf&quot;, content_type =&gt; &quot;application/pdf&quot; },
        # Or, specify a filename that is added, and hey, encoding!
        { filename =&gt; &quot;foo.gif&quot;, name =&gt; &quot;foo.gif&quot;, content_type =&gt; &quot;application/pdf&quot;, encoding =&gt; &quot;quoted-printable&quot; },
        # Or, just a path to a file, and do some guesswork for the content type
        &quot;/path/to/somefile.pdf&quot;,
    ]
</pre> <h2>SEE ALSO</h2> <h3>Catalyst::View::Email - Send plain boring emails with Catalyst</h3> <h3>Catalyst::Manual - The Catalyst Manual</h3> <h3>Catalyst::Manual::Cookbook - The Catalyst Cookbook</h3> <h2>AUTHORS</h2>
<p>J. Shirley &lt;jshirley@gmail.com&gt;</p>
<p>Simon Elliott &lt;cpan@browsing.co.uk&gt;</p>
<p>Alexander Hartmaier &lt;abraxxa@cpan.org&gt;</p> <h2>LICENSE</h2>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p>
