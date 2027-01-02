---
title: "Email::MIME::CreateHTML(3)"
name: "email-mime-createhtml"
section: "3"
letter: "e"
url: "/docs/linux/man/3-email-mime-createhtml/"
description: "Email::MIME::CreateHTML – Multipart HTML Email builder"
---

<p>Email::MIME::CreateHTML – Multipart HTML Email builder</p> <h2>SYNOPSIS</h2>
<pre><code>        use Email::MIME::CreateHTML;
        my $email = Email::MIME-&gt;create_html(
                header =&gt; [
                        From =&gt; 'my@address',
                        To =&gt; 'your@address',
                        Subject =&gt; 'Here is the information you requested',
                ],
                body =&gt; $html,
                text_body =&gt; $plain_text
        );
        use Email::Send;
        my $sender = Email::Send-&gt;new({mailer =&gt; 'SMTP'});
        $sender-&gt;mailer_args([Host =&gt; 'smtp.example.com']);
        $sender-&gt;send($email);</code></pre><h2>DESCRIPTION</h2>
<p>This module allows you to build HTML emails, optionally with a text-only alternative and embedded media objects. For example, an HTML email with an alternative version in plain text and with all the required images contained in the mail.</p>
<p>The HTML content is parsed looking for embeddable media objects. A resource loading routine is used to fetch content from those URIs and replace the URIs in the HTML with CIDs. The default resource loading routine is deliberately conservative, only allowing resources to be fetched from the local filesystem. It's possible and relatively straightforward to plug in a custom resource loading routine that can resolve URIs using a broader range of protocols. An example of one using LWP is given later in the &quot;COOKBOOK&quot;.</p>
<p>The MIME structure is then assembled, embedding the content of the resources where appropriate. Note that this module does not send any mail, it merely does the work of building the appropriate MIME message. The message can be sent with Email::Send or any other mailer that can be fed a string representation of an email message.</p> <h3>Mail Construction</h3>
<p>The mail construction is compliant with rfc2557.</p>
<p>HTML, no embedded objects (images, flash, etc), no text alternative</p>

<pre>  text/html
</pre>
<p>HTML, no embedded objects, with text alternative</p>

<pre>  multipart/alternative
          text/plain
          text/html
</pre>
<p>HTML with embedded objects, no text alternative</p>

<pre>  multipart/related
          text/html
          embedded object one
          embedded object two
          ...
</pre>
<p>HTML with embedded objects, with text alternative</p>

<pre>  multipart/alternative
          text/plain
          multipart/related
                  text/html
                  embedded object one
                  embedded object two
                  ...
</pre> <h2>METHODS</h2>
<p>There is only one method, which is installed into the Email::MIME package:</p>
<dl> 
<dt>Email::MIME-&gt;create_html(%parameters)</dt> 
<dd>This method creates an Email::MIME object from a set of named parameters. Of these the &quot;header&quot; and &quot;body&quot; parameters are mandatory and all others are optional. See the &quot;PARAMETERS&quot; section for more information.</dd>
</dl> <h3>LOW-LEVEL API</h3>
<p>Email::MIME::CreateHTML also defines a lower-level interface of 3 building-block routines that you can use for finer-grain construction of HTML mails. These may be optionally imported:</p>

<pre>        use Email::MIME::CreateHTML qw(embed_objects parts_for_objects build_html_mail);
</pre>
<dl> 
<dt>($modified_html, $cid_mapping) = embed_objects($html, \%options)</dt> 
<dd>This parses the HTML and replaces URIs in the embed list with a CID. The modified HTML and CID to URI mapping is returned. Relevant parameters are:  <pre>        embed
        inline_css
        base
        object_cache
        resolver
    </pre> <p>The meanings and defaults of these parameters are explained below.</p> </dd> 
<dt>@mime_parts = parts_for_objects($cid_mapping, \%options)</dt> 
<dd>This creates a list of Email::MIME parts for each of the objects in the supplied CID mapping. Relevant options are:  <pre>        base
        object_cache
        resolver
    </pre> <p>The meanings and defaults of these parameters are explained below.</p> </dd> 
<dt>$email = build_html_email(\@headers, $html, \%body_attributes, \@html_mime_parts, $plain_text_mime)</dt> 
<dd>The assembles a ready-to-send Email::MIME object (that can be sent with Email::Send).</dd>
</dl> <h2>PARAMETERS</h2>
<dl> 
<dt>header =&gt; <i>list</i></dt> 
<dd>A list reference containing a set of headers to be created. If no Date header is specified, one will be provided for you based on the <b>gmtime()</b> of the local machine.</dd> 
<dt>body =&gt; <i>scalar</i></dt> 
<dd>A scalar value holding the HTML message body.</dd> 
<dt>body_attributes =&gt; <i>hash reference</i></dt> 
<dd>This is passed as the attributes parameter to the &quot;create&quot; method (supplied by &quot;Email::MIME::Creator&quot;) that creates the html part of the mail. The body content-type will be set to &quot;text/html&quot; unless it is overidden here.</dd> 
<dt>embed =&gt; <i>boolean</i></dt> 
<dd>Attach relative images and other media to the message. This is enabled by default. The module will attempt to embed objects defined by &quot;embed_elements&quot;. Note that this option only affects the parsing of the HTML and will not affect the &quot;objects&quot; option. <p>The object's URI will be rewritten as a Content ID.</p> </dd> 
<dt>embed_elements =&gt; <i>reference to hash of hashes with boolean values</i></dt> 
<dd>The set of elements that you want to be embedded. Defaults to the %Email::MIME::CreateHTML::EMBED package global. This should be a data structure of the form:  <pre>        embed_elements =&gt; {
                $elementname_1 =&gt; {$attrname_1 =&gt; $boolean_1},
                $elementname_2 =&gt; {$attrname_2 =&gt; $boolean_2},
                ...
        }
    </pre> <p>i.e. resource will be embedded if &quot;$embed_elements-&gt;{$elementname}-&gt;{$attrname}&quot; is true.</p> </dd> 
<dt>resolver =&gt; <i>object</i></dt> 
<dd>If a resolver is supplied this will be used to fetch the resources that are embedded as MIME objects in the email. If no resolver is given the default behaviour is to choose the best available resolver to read $uri with any $base value prefixed. Resources fetched using the resolver will be cached if an &quot;object_cache&quot; is supplied.</dd> 
<dt>base =&gt; <i>scalar</i></dt> 
<dd>This must be a filepath or a URI. <p>If &quot;embed&quot; is true (the default) then &quot;base&quot; will be used when fetching the objects.</p> <p>Examples of good bases:</p>  <pre>  ./local/images
  /home/somewhere/images
  http://mywebserver/images
    </pre> </dd> 
<dt>inline_css =&gt; <i>boolean</i></dt> 
<dd>Inline any CSS external CSS files referenced through link elements. Enabled by default. Some mail clients will only interpret css if it is inlined.</dd> 
<dt>objects =&gt; <i>hash reference</i></dt> 
<dd>A reference to a hash of external objects. Keys are Content Ids and the values are filepaths or URIs used to fetch the resource with the resolver. We use &quot;MIME::Types&quot; to derive the type from the file extension. For example in an HTML mail you would use the file keyed on '12345678@bbc.co.uk' like &quot;&lt;img src=&quot;cid:12345678@bbc.co.uk&quot; alt=&quot;a test&quot; width=&quot;20&quot; height=&quot;20&quot; /&gt;&quot;</dd> 
<dt>object_cache =&gt; <i>cache object</i></dt> 
<dd>A cache object can be supplied to cache external resources such as images. This must support the following interface:  <pre>        $o = new ...
        $o-&gt;set($key, $value)
        $value = $o-&gt;get($key)
    </pre> <p>Both the Cache and Cache::Cache distributions on CPAN conform to this.</p> </dd> 
<dt>text_body =&gt; <i>scalar</i></dt> 
<dd>A scalar value holding the contents of an additional <i>plain text</i> message body.</dd> 
<dt>text_body_attributes =&gt; <i>hash reference</i></dt> 
<dd>This is passed as the attributes parameter to the &quot;create&quot; method (supplied by &quot;Email::MIME::Creator&quot;) that creates the plain text part of the mail. The body Content-Type will be set to &quot;text/plain&quot; unless it is overidden here.</dd>
</dl> <h2>GLOBAL VARIABLES</h2>
<dl> 
<dt>%Email::MIME::CreateHTML::EMBED</dt> 
<dd>This is the default set of elements (and the relevant attributes that point at a resource) that will be embedded. The for this is:  <pre>        'bgsound' =&gt; {'src'=&gt;1},
        'body'    =&gt; {'background'=&gt;1},
        'img'     =&gt; {'src'=&gt;1},
        'input'   =&gt; {'src'=&gt;1},
        'table'   =&gt; {'background'=&gt;1},
        'td'      =&gt; {'background'=&gt;1},
        'th'      =&gt; {'background'=&gt;1},
        'tr'      =&gt; {'background'=&gt;1}
    </pre> <p>You can override this using the &quot;embed_elements&quot; parameter.</p> </dd>
</dl> <h2>COOKBOOK</h2> <h3>The basics</h3>
<p>This builds an HTML email:</p>

<pre>        my $email = Email::MIME-&gt;create_html(
                header =&gt; [
                        From =&gt; 'my@address',
                        To =&gt; 'your@address',
                        Subject =&gt; 'My speedy HTML',
                ],
                body =&gt; $html
        );
</pre>
<p>If you want a plaintext alternative, include the &quot;text_body&quot; option:</p>

<pre>        my $email = Email::MIME-&gt;create_html(
                header =&gt; [
                        From =&gt; 'my@address',
                        To =&gt; 'your@address',
                        Subject =&gt; 'Here is the information you requested',
                ],
                body =&gt; $html,
                text_body =&gt; $plain_text #&lt;--
        );
</pre>
<p>If you want your images to remain as links (rather than be embedded in the email) disable the &quot;embed&quot; option:</p>

<pre>        my $email = Email::MIME-&gt;create_html(
                header =&gt; [
                        From =&gt; 'my@address',
                        To =&gt; 'your@address',
                        Subject =&gt; 'My speedy HTML',
                ],
                body =&gt; $html,
                embed =&gt; 0 #&lt;--
        );
</pre> <h3>Optimising out HTML parsing</h3>
<p>By default, the HTML is parsed to look for objects and stylesheets that need embedding. If you are controlling the construction of the HTML yourself, you can use Content Ids as the URIs within your HTML and then pass in a set of objects to associate with those Content IDs:</p>

<pre>        my $html = qq{
                &lt;html&gt;&lt;head&gt;&lt;title&gt;My Document&lt;/title&gt;&lt;/head&gt;&lt;body&gt;
                        &lt;p&gt;Here is a picture:&lt;/p&gt;&lt;img src=&quot;cid:some_image_jpg@bbc.co.uk&quot;&gt;
                &lt;/body&gt;&lt;/html&gt;  
        };
</pre>
<p>You then need to create a mapping of the Content IDs to object filenames:</p>

<pre>        my %objects = (
                &quot;some_image_jpg@bbc.co.uk&quot; =&gt; &quot;/var/html/some_image.jpg&quot;
        );
</pre>
<p>Finally you need to disable both the &quot;embed&quot; and &quot;inline_css&quot; options to turn off HTML parsing, and pass in your mapping:</p>

<pre>        my $quick_to_assemble_mime = Email::MIME-&gt;create_html(
                header =&gt; [
                        From =&gt; 'my@address',
                        To =&gt; 'your@address',
                        Subject =&gt; 'My speedy HTML',
                ],
                body =&gt; $html,
                embed =&gt; 0,          #&lt;--
                inline_css =&gt; 0,     #&lt;--
                objects =&gt; \%objects #&lt;--
        );
</pre>
<p><i>Preprocessing templates</i></p>
<p>If you have for example a personalised newsletter where your HTML will vary slightly from one email to the next, but you don't want to re-parse the HTML each time to re-fetch and attach objects, you can use the &quot;embed_objects&quot; function to pre-process the template, converting URIs into CIDs:</p>

<pre>        use Email::MIME::CreateHTML qw(embed_objects);
        my ($preproc_tmpl_content, $cid_mapping) = embed_objects($tmpl_content);
</pre>
<p>You can then reuse this and the CID mapping:</p>

<pre>        my $template = compile_template($preproc_tmpl_content);
        foreach $newsletter (@newsletters) {
                
                #Do templating
                my $html = $template-&gt;process($newsletter);
                
                #Build MIME structure
                my $mime = Email::MIME-&gt;create_html(
                        header =&gt; [
                                From =&gt; $reply_address,
                                To =&gt; $newsletter-&gt;address,
                                Subject =&gt; 'Weekly newsletter',
                        ],
                        body =&gt; $html,
                        embed =&gt; 0,              #Already done
                        inline_css =&gt; 0,         #Already done
                        objects =&gt; $cid_mapping  #Here's one we prepared earlier
                );
                
                #Send email
                send_email($mime);
        }
</pre>
<p>Note that one caveat with this approach is that all possible images that might be used in the template will be attached to the email. Depending on your template logic, it may be that some are never actually referenced from within the email (e.g. if an image is conditionally displayed) so this may create unnecessarily large emails.</p> <h3>Plugging in a custom resource resolver</h3>
<p>A custom resource resolver can be specified by passing your own object to resolver:</p>

<pre>        my $mime = Email::MIME-&gt;create_html(
                header =&gt; [
                        From =&gt; 'my@address',
                        To =&gt; 'your@address',
                        Subject =&gt; 'Here is the information you requested',
                ],
                body =&gt; $html,
                base =&gt; 'http://internal.foo.co.uk/images/',
                resolver =&gt; new MyResolver,         #&lt;--
        );
</pre>
<p>The object needs to have the following API:</p>

<pre>        package MyResolver;
        sub new {
                my ($self, $options) = @_;
                my $base_uri = $options-&gt;{base};
                #... YOUR CODE HERE ... (probably want to stash $base_uri in $self)
        }
        sub get_resource {
                my ($self, $uri) = @_;
                my ($content,$filename,$mimetype,$xfer_encoding);
                #... YOUR CODE HERE ...
                return ($content,$filename,$mimetype,$xfer_encoding);                   
        }
</pre>
<p>where:</p>

<pre>        $uri is the URI of the object we are embedding (taken from the markup or passed in via the CID mapping)
        $base_uri is base URI used to resolve relative URIs
        
        $content is a scalar containing the contents of the file
        $filename is used to set the name attribute of the Email::MIME object
        $mimetype is used to set the content_type attribute of the Email::MIME object
        $xfer_encoding is used to set the encoding attribute of the Email::MIME object
        (note this is the suitable transfer encoding NOT a character encoding)
</pre> <h3>Plugging in different types of object cache</h3>
<p>You can use a cache from the Cache::Cache distribution:</p>

<pre>        use Cache::MemoryCache;
        my $mime = Email::MIME-&gt;create_html(
                header =&gt; \@headers,
                body =&gt; $html,
                object_cache =&gt; new Cache::MemoryCache( { 
                        'namespace' =&gt; 'MyNamespace',
                        'default_expires_in' =&gt; 600 
                } )
        );
</pre>
<p>Or a cache from the Cache distribution:</p>

<pre>        use Cache::File;
        my $mime = Email::MIME-&gt;create_html(
                header =&gt; \@headers,
                body =&gt; $html,
                object_cache =&gt; Cache::File-&gt;new( 
                        cache_root =&gt; '/tmp/mycache',
                        default_expires =&gt; '600 sec'
                )
        );
</pre>
<p>Alternatively you can roll your own. You just need to define an object with get and set methods:</p>

<pre>        my $mime = Email::MIME-&gt;create_html(
                header =&gt; \@headers,
                body =&gt; $html,
                object_cache =&gt; new MyCache() 
        );
        
        package MyCache;        
        our %Cache;
        sub new {return bless({}, shift())}
        sub get {return $Cache{shift()}}
        sub set {$Cache{shift()} = shift()}
        1;
</pre> <h2>SEE ALSO</h2>
<p>Perl Email Project &lt;http://pep.pobox.com&gt;</p>
<p>Email::Simple, Email::MIME, Email::Send, Email::MIME::Creator</p> <h2>TODO</h2>
<p>Maybe add option to control the order that the text + html parts appear in the MIME message.</p> <h2>AUTHOR</h2>
<p>Tony Hennessy and Simon Flack with cookbook + some refactoring by John Alden &lt;cpan _at_ bbc _dot_ co _dot_ uk&gt; with additional contributions by Ricardo Signes &lt;rjbs@cpan.org&gt; and Henry Van Styn &lt;vanstyn@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>(c) BBC 2005,2006. This program is free software; you can redistribute it and/or modify it under the GNU GPL.</p>
<p>See the file COPYING in this distribution, or http://www.gnu.org/licenses/gpl.txt</p>
