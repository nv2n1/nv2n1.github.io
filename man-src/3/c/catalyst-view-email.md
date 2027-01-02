---
title: "Catalyst::View::Email(3)"
name: "catalyst-view-email"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-view-email/"
description: "Catalyst::View::Email – Send Email from Catalyst"
---

<p>Catalyst::View::Email – Send Email from Catalyst</p> <h2>SYNOPSIS</h2>
<pre><code>This module sends out emails from a stash key specified in the configuration settings.</code></pre><h2>CONFIGURATION</h2>
<p>WARNING: since version 0.10 the configuration options slightly changed!</p>
<p>Use the helper to create your View:</p>

<pre>    $ script/myapp_create.pl view Email Email
</pre>
<p>In your app configuration:</p>

<pre>    __PACKAGE__-&gt;config(
        'View::Email' =&gt; {
            # Where to look in the stash for the email information.
            # 'email' is the default, so you don't have to specify it.
            stash_key =&gt; 'email',
            # Define the defaults for the mail
            default =&gt; {
                # Defines the default content type (mime type). Mandatory
                content_type =&gt; 'text/plain',
                # Defines the default charset for every MIME part with the 
                # content type text.
                # According to RFC2049 a MIME part without a charset should
                # be treated as US-ASCII by the mail client.
                # If the charset is not set it won't be set for all MIME parts
                # without an overridden one.
                # Default: none
                charset =&gt; 'utf-8'
            },
            # Setup how to send the email
            # all those options are passed directly to Email::Sender::Simple
            sender =&gt; {
                # if mailer doesn't start with Email::Sender::Simple::Transport::,
                # then this is prepended.
                mailer =&gt; 'SMTP',
                # mailer_args is passed directly into Email::Sender::Simple 
                mailer_args =&gt; {
                    host     =&gt; 'smtp.example.com', # defaults to localhost
                    sasl_username =&gt; 'sasl_username',
                    sasl_password =&gt; 'sasl_password',
            }
          }
        }
    );
</pre> <h2>NOTE ON SMTP</h2>
<p>If you use SMTP and don't specify host, it will default to localhost and attempt delivery. This often means an email will sit in a queue and not be delivered.</p> <h2>SENDING EMAIL</h2>
<p>Sending email is just filling the stash and forwarding to the view:</p>

<pre>    sub controller : Private {
        my ( $self, $c ) = @_;
        $c-&gt;stash-&gt;{email} = {
            to      =&gt; 'jshirley@gmail.com',
            cc      =&gt; 'abraxxa@cpan.org',
            from    =&gt; 'no-reply@foobar.com',
            subject =&gt; 'I am a Catalyst generated email',
            body    =&gt; 'Body Body Body',
        };
        
        $c-&gt;forward( $c-&gt;view('Email') );
    }
</pre>
<p>Alternatively you can use a more raw interface and specify the headers as an array reference like it is passed to Email::MIME::Creator. Note that you may also mix both syntaxes if you like ours better but need to specify additional header attributes. The attributes are appended to the header array reference without overwriting contained ones.</p>

<pre>    $c-&gt;stash-&gt;{email} = {
        header =&gt; [
            To      =&gt; 'jshirley@gmail.com',
            Cc      =&gt; 'abraxxa@cpan.org',
            Bcc     =&gt; join ',', qw/hidden@secret.com hidden2@foobar.com/,
            From    =&gt; 'no-reply@foobar.com',
            Subject =&gt; 'Note the capitalization differences',
        ],
        body =&gt; qq{Ain't got no body, and nobody cares.},
        # Or, send parts
        parts =&gt; [
            Email::MIME-&gt;create(
                attributes =&gt; {
                    content_type =&gt; 'text/plain',
                    disposition  =&gt; 'attachment',
                    charset      =&gt; 'US-ASCII',
                },
                body =&gt; qq{Got a body, but didn't get ahead.},
            )
        ],
    };
</pre>
<p>You can set the envelope sender and recipient as well:</p>

<pre>  $c-&gt;stash-&gt;{email} = {
    envelope_from =&gt; 'envelope-from@example.com',
    from          =&gt; 'header-from@example.com',
    envelope_to   =&gt; [ 'foo@example.com', 'bar@example.com' ],
    to            =&gt; 'Undisclosed Recipients:;',
    ...
  };
</pre> <h2>HANDLING ERRORS</h2>
<p>If the email fails to send, the view will die (throw an exception). After your forward to the view, it is a good idea to check for errors:</p>

<pre>    $c-&gt;forward( $c-&gt;view('Email') );
    
    if ( scalar( @{ $c-&gt;error } ) ) {
        $c-&gt;error(0); # Reset the error condition if you need to
        $c-&gt;response-&gt;body('Oh noes!');
    } else {
        $c-&gt;response-&gt;body('Email sent A-OK! (At least as far as we can tell)');
    }
</pre> <h2>USING TEMPLATES FOR EMAIL</h2>
<p>Now, it's no fun to just send out email using plain strings. Take a look at Catalyst::View::Email::Template to see how you can use your favourite template engine to render the mail body.</p> <h2>METHODS</h2>
<dl> 
<dt>new</dt> 
<dd>Validates the base config and creates the Email::Sender::Simple object for later use by process.</dd> 
<dt>process($c)</dt> 
<dd>The process method does the actual processing when the view is dispatched to. <p>This method sets up the email parts and hands off to Email::Sender::Simple to handle the actual email delivery.</p> </dd> 
<dt>setup_attributes($c, $attr)</dt> 
<dd>Merge attributes with the configured defaults. You can override this method to return a structure to pass into generate_message which subsequently passes the return value of this method to Email::MIME-&gt;create under the &quot;attributes&quot; key.</dd> 
<dt>generate_message($c, $attr)</dt> 
<dd>Generate a message part, which should be an Email::MIME object and return it. <p>Takes the attributes, merges with the defaults as necessary and returns a message object.</p> </dd>
</dl> <h2>TROUBLESHOOTING</h2>
<p>As with most things computer related, things break. Email even more so. Typically any errors are going to come from using SMTP as your sending method, which means that if you are having trouble the first place to look is at Email::Sender::Transport::SMTP. This module is just a wrapper for Email::Sender::Simple, so if you get an error on sending, it is likely from there anyway.</p>
<p>If you are using SMTP and have troubles sending, whether it is authentication or a very bland &quot;Can't send&quot; message, make sure that you have Net::SMTP and, if applicable, Net::SMTP::SSL installed.</p>
<p>It is very simple to check that you can connect via Net::SMTP, and if you do have sending errors the first thing to do is to write a simple script that attempts to connect. If it works, it is probably something in your configuration so double check there. If it doesn't, well, keep modifying the script and/or your mail server configuration until it does!</p> <h2>SEE ALSO</h2> <h3>Catalyst::View::Email::Template - Send fancy template emails with Cat</h3> <h3>Catalyst::Manual - The Catalyst Manual</h3> <h3>Catalyst::Manual::Cookbook - The Catalyst Cookbook</h3> <h2>AUTHORS</h2>
<p>J. Shirley &lt;jshirley@gmail.com&gt;</p>
<p>Alexander Hartmaier &lt;abraxxa@cpan.org&gt;</p> <h2>CONTRIBUTORS</h2>
<p>(Thanks!)</p>
<p>Matt S Trout</p>
<p>Daniel Westermann-Clark</p>
<p>Simon Elliott &lt;cpan@browsing.co.uk&gt;</p>
<p>Roman Filippov</p>
<p>Lance Brown &lt;lance@bearcircle.net&gt;</p>
<p>Devin Austin &lt;dhoss@cpan.org&gt;</p>
<p>Chris Nehren &lt;apeiron@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2007 - 2009 the Catalyst::View::Email &quot;AUTHORS&quot; and &quot;CONTRIBUTORS&quot; as listed above.</p> <h2>LICENSE</h2>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p>
