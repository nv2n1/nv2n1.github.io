---
title: "Mail::MboxParser::Mail(3)"
name: "mail-mboxparser-mail"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-mboxparser-mail/"
description: "Mail::MboxParser::Mail – Provide mail-objects and methods upon"
---

<p>Mail::MboxParser::Mail – Provide mail-objects and methods upon</p> <h2>SYNOPSIS</h2>
<p>See Mail::MboxParser for an outline on usage. Examples however are also provided in this manpage further below.</p><h2>DESCRIPTION</h2>
<p>Mail::MboxParser::Mail objects are usually not created directly though, in theory, they could be. A description of the provided methods can be found in Mail::MboxParser.</p>
<p>However, go on reading if you want to use methods from MIME::Entity and learn about overloading.</p> <h2>METHODS</h2>
<dl> 
<dt><b>new(header, body)</b></dt> 
<dd>This is usually not called directly but instead by &quot;get_messages()&quot;. You could however create a mail-object manually providing the header and body each as either one string or as an array-ref representing the lines. <p>Here is a common scenario: Retrieving mails from a remote POP-server using Mail::POP3Client and directly feeding each mail to &quot;Mail::MboxParser::Mail-&gt;new&quot;:</p>  <pre>    use Mail::POP3Client;
    use Mail::MboxParser::Mail;
    
    my $pop = new Mail::POP3Client (...);
    for my $i (1 .. $pop-&gt;Count) {
        my $msg = Mail::MboxParser::Mail-&gt;new( [ $pop-&gt;Head($i) ],
                                               [ $pop-&gt;Body($i) ] );
        $msg-&gt;store_all_attachments( path =&gt; '/home/user/dump' );
    }
    </pre> <p>The above effectively behaves like an attachment-only retriever.</p> </dd> 
<dt><b>header</b></dt> 
<dd>Returns the mail-header as a hash-ref with header-fields as keys. All keys are turned to lower-case, so $header{Subject} has to be written as $header{subject}. <p>If a header-field occurs more than once in the header, the value of the key is an array_ref. Example:</p>  <pre>    my $field = $msg-&gt;header-&gt;{field};
    print $field-&gt;[0]; # first occurance of 'field'
    print $field-&gt;[1]; # second one
    ...
    </pre> </dd> 
<dt><b>from_line</b></dt> 
<dd>Returns the &quot;From &quot;-line of the message.</dd> 
<dt><b>trace</b></dt> 
<dd>This method returns the &quot;Received: &quot;-lines of the message as a list.</dd> 
<dt><b>body</b></dt> 
 
<dt><b>body(n)</b></dt> 
<dd>Returns a Mail::MboxParser::Mail::Body object. For methods upon that see further below. When called with the argument n, the n-th body of the message is retrieved. That is, the body of the n-th entity. <p>Sets &quot;$mail-&gt;error&quot; if something went wrong.</p> </dd> 
<dt><b>find_body</b></dt> 
<dd>This will return an index number that represents what Mail::MboxParser::Mail considers to be the actual (main)-body of an email. This is useful if you don't know about the structure of a message but want to retrieve the message's signature for instance:  <pre>        $signature = $msg-&gt;body($msg-&gt;find_body)-&gt;signature;
    </pre> <p>Changes are good that find_body does what it is supposed to do.</p> </dd> 
<dt><b>make_convertable</b></dt> 
<dd>Returns a Mail::MboxParser::Mail::Convertable object. For details on what you can do with it, read Mail::MboxParser::Mail::Convertable.</dd> 
<dt><b>get_field(headerfield)</b></dt> 
<dd>Returns the specified raw field from the message header, that is: the fieldname is not stripped off nor is any decoding done. Returns multiple lines as needed if the field is &quot;Received&quot; or another multi-line field. Not case sensitive. <p>&quot;get_field()&quot; always returns one string regardless of how many times the field occured in the header. Multiple occurances are separated by a newline and multiple whitespaces squeezed to one. That means you can process each occurance of the field thusly:</p>  <pre>    for my $field ( split /\n/, $msg-&gt;get_field('received') ) {
        # do something with $field
    }
    </pre> <p>Sets &quot;$mail-&gt;error&quot; if the field was not found in which case &quot;get_field()&quot; returns &quot;undef&quot;.</p> </dd> 
<dt><b>from</b></dt> 
<dd>Returns a hash-ref with the two fields 'name' and 'email'. Returns &quot;undef&quot; if empty. The name-field does not necessarily contain a value either. Example:  <pre>        print $mail-&gt;from-&gt;{email};
    </pre> <p>On behalf of suggestions I received from users, <b>from()</b> tries to be smart when 'name'is empty and 'email' has the form 'first.name@host.com'. In this case, 'name' is set to &quot;First Name&quot;.</p> </dd> 
<dt><b>to</b></dt> 
<dd>Returns an array of hash-references of all to-fields in the mail-header. Fields are the same as those of &quot;$mail-&gt;from&quot;. Example:  <pre>        for my $recipient ($mail-&gt;to) {
                print $recipient-&gt;{name} || &quot;&lt;no name&gt;&quot;, &quot;\n&quot;;
                print $recipient-&gt;{email};
        }
    </pre> <p>The same 'name'-smartness applies here as described under &quot;from()&quot;.</p> </dd> 
<dt><b>cc</b></dt> 
<dd>Identical with <b>to()</b> but returning the hash-refed &quot;Cc: &quot;-line. <p>The same 'name'-smartness applies here as described under &quot;from()&quot;.</p> </dd> 
<dt><b>id</b></dt> 
<dd>Returns the message-id of a message cutting off the leading and trailing '&lt;' and '&gt;' respectively.</dd> 
<dt><b>num_entities</b></dt> 
<dd>Returns the number of MIME-entities. That is, the number of sub-entitities actually. If 0 is returned and you think this is wrong, check &quot;$mail-&gt;log&quot;.</dd> 
<dt><b>get_entities</b></dt> 
 
<dt><b>get_entities(n)</b></dt> 
<dd>Either returns an array of all MIME::Entity objects or one particular if called with a number. If no entity whatsoever could be found, an empty list is returned. <p>&quot;$mail-&gt;log&quot; instantly called after get_entities will give you some information of what internally may have failed. If set, this will be an error raised by MIME::Entity but you don't need to worry about it at all. It's just for the record.</p> </dd> 
<dt><b>get_entity_body(n)</b></dt> 
<dd>Returns the body of the n-th MIME::Entity as a single string, undef otherwise in which case you could check &quot;$mail-&gt;error&quot;.</dd> 
<dt><b>store_entity_body(n, handle =&gt; FILEHANDLE)</b></dt> 
<dd>Stores the stringified body of n-th entity to the specified filehandle. That's basically the same as:  <pre> my $body = $mail-&gt;get_entity_body(0);
 print FILEHANDLE $body;
    </pre> <p>and could be shortened to this:</p>  <pre> $mail-&gt;store_entity_body(0, handle =&gt; \*FILEHANDLE);
    </pre> <p>It returns a true value on success and undef on failure. In this case, examine the value of $mail-&gt;error since the entity you specified with 'n' might not exist.</p> </dd> 
<dt><b>store_attachment(n)</b></dt> 
 
<dt><b>store_attachment(n, options)</b></dt> 
<dd>It is really just a call to store_entity_body but it will take care that the n-th entity really is a saveable attachment. That is, it wont save anything with a MIME-type of, say, text/html or so. <p>Unless further 'options' have been given, an attachment (if found) is stored into the current directory under the recommended filename given in the MIME-header. 'options' are specified in key/value pairs:</p>  <pre>    key:       | value:        | description:
    ===========|================|===============================
    path       | relative or    | directory to store attachment
    (&quot;.&quot;)      | absolute       |
               | path           |
    -----------|----------------|-------------------------------
    encode     | encoding       | Some platforms store files 
               | suitable for   | in e.g. UTF-8. Specify the
               | Encode::encode | appropriate encoding here and
               |                | and the filename will be en-
               |                | coded accordingly.
    -----------|----------------|-------------------------------
    store_only | a compiled     | store only files whose file
               | regex-pattern  | names match this pattern
    -----------|----------------|-------------------------------
    code       | an anonym      | first argument will be the 
               | subroutine     | $msg-object, second one the 
               |                | index-number of the current
               |                | MIME-part
               |                | should return a filename for
               |                | the attachment
    -----------|----------------|-------------------------------
    prefix     | prefix for     | all filenames are prefixed
               | filenames      | with this value
    -----------|----------------|-------------------------------
    args       | additional     | this array-ref will be passed  
               | arguments as   | on to the 'code' subroutine
               | array-ref      | as a dereferenced array
    </pre> <p>Example:</p>  <pre>        $msg-&gt;store_attachment(1, 
                            path =&gt; &quot;/home/ethan/&quot;, 
                            code =&gt; sub {
                                        my ($msg, $n, @args) = @_;
                                        return $msg-&gt;id.&quot;+$n&quot;;
                                        },
                            args =&gt; [ &quot;Foo&quot;, &quot;Bar&quot; ]);
    </pre> <p>This will save the attachment found in the second entity under the name that consists of the message-ID and the appendix &quot;+1&quot; since the above code works on the second entity (that is, with index = 1). 'args' isn't used in this example but should demonstrate how to pass additional arguments. Inside the 'code' sub, @args equals (&quot;Foo&quot;, &quot;Bar&quot;).</p> <p>If 'path' does not exist, it will try to create the directory for you.</p> <p>You can specify to save only files matching a certain pattern. To do that, use the store-only switch:</p>  <pre>    $msg-&gt;store_attachment(1, path       =&gt; &quot;/home/ethan/&quot;, 
                              store_only =&gt; qr/\.jpg$/i);
    </pre> <p>The above will only save files that end on '.jpg', not case-sensitive. You could also use a non-compiled pattern if you want, but that would make for instance case-insensitive matching a little cumbersome:</p>  <pre>    store_only =&gt; '(?i)\.jpg$'
    </pre> <p>If you are working on a platform that requires a certain encoding for filenames on disk, you can use the 'encode' option. This becomes necessary for instance on Mac OS X which internally is UTF-8 based. If the filename contains 8bit characters (like the German umlauts or French accented characters as in 'é'), storing the attachment under a non-encoded name will most likely fail. In this case, use something like this:</p>  <pre>    $msg-&gt;store_attachment(1, path =&gt; '/tmp', encode =&gt; 'utf-8');
    </pre> <p>See Encode::Supported for a list of encodings that you may use.</p> <p>Returns the filename under which the attachment has been saved. undef is returned in case the entity did not contain a saveable attachment, there was no such entity at all or there was something wrong with the 'path' you specified. Check &quot;$mail-&gt;error&quot; to find out which of these possibilities apply.</p> </dd> 
<dt><b>store_all_attachments</b></dt> 
 
<dt><b>store_all_attachments(options)</b></dt> 
<dd>Walks through an entire mail and stores all apparent attachments. 'options' are exactly the same as in &quot;store_attachment()&quot; with the same behaviour if no options are given. <p>Returns a list of files that have been successfully saved and an empty list if no attachment could be extracted.</p> <p>&quot;$mail-&gt;error&quot; will tell you possible failures and a possible explanation for that.</p> </dd> 
<dt><b>get_attachments</b></dt> 
 
<dt><b>get_attachments(file)</b></dt> 
<dd>This method returns a mapping from attachment-names (if those are saveable) to index-numbers of the MIME-part that represents this attachment. It returns a hash-reference, the file-names being the key and the index the value:  <pre>    my $mapping = $msg-&gt;get_attachments;
    for my $filename (keys %$mapping) {
        print &quot;$filename =&gt; $mapping-&gt;{$filename}\n&quot;;
    }
    </pre> <p>If called with a string as argument, it tries to look up this filename. If it can't be found, undef is returned. In this case you also should have an error-message patiently awaiting you in the return value of &quot;$mail-&gt;error&quot;.</p> <p>Even though it looks tempting, don't do the following:</p>  <pre>    # BAD!
    for my $file (qw/file1.ext file2.ext file3.ext file4.ext/) {
        print &quot;$file is in message &quot;, $msg-&gt;id, &quot;\n&quot;  
            if defined $msg-&gt;get_attachments($file);
    }
    </pre> <p>The reason is that &quot;get_attachments()&quot; is currently <b>not</b> optimized to cache the filename mapping. So, each time you call it on (even the same) message, it will scan it from beginning to end. Better would be:</p>  <pre>    # GOOD!
    my $mapping = $msg-&gt;get_attachments;
    for my $file (qw/file1.ext file2.ext file3.ext file4.ext/) {
        print &quot;$file is in message &quot;, $msg-&gt;id, &quot;\n&quot; 
            if exists $mapping-&gt;{$file};
    }
    </pre> </dd> 
<dt><b>as_string</b></dt> 
<dd>Returns the message as one string. This is the method that string overloading depends on, so these two are the same:  <pre>    print $msg;
    
    print $msg-&gt;as_string;
    </pre> </dd>
</dl> <h2>EXTERNAL METHODS</h2>
<p>Mail::MboxParser::Mail implements an autoloader that will do the appropriate type-casts for you if you invoke methods from external modules. This, however, currently only works with MIME::Entity. Support for other modules will follow. Example:</p>

<pre>        my $mb = Mail::MboxParser-&gt;new(&quot;/home/user/Mail/received&quot;);
        for my $msg ($mb-&gt;get_messages) {
                print $msg-&gt;effective_type, &quot;\n&quot;;
        }
</pre>
<p>&quot;effective_type()&quot; is not implemented by Mail::MboxParser::Mail and thus the corresponding method of MIME::Entity is automatically called.</p>
<p>To learn about what methods might be useful for you, you should read the &quot;Access&quot;-part of the section &quot;PUBLIC INTERFACE&quot; in the MIME::Entity manpage. It may become handy if you have mails with a lot of MIME-parts and you not just want to handle binary-attachments but any kind of MIME-data.</p> <h2>OVERLOADING</h2>
<p>Mail::MboxParser::Mail overloads the &quot; &quot; operator. Overloading operators is a fancy feature of Perl and some other languages (C++ for instance) which will change the behaviour of an object when one of those overloaded operators is applied onto it. Here you get the stringified mail when you write $mail while otherwise you'd get the stringified reference: &quot;Mail::MboxParser::Mail=HASH(...)&quot;.</p> <h2>VERSION</h2>
<p>This is version 0.55.</p> <h2>AUTHOR AND COPYRIGHT</h2>
<p>Tassilo von Parseval &lt;tassilo.von.parseval@rwth-aachen.de&gt;</p>
<p>Copyright (c) 2001-2005 Tassilo von Parseval. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>MIME::Entity</p>
<p>Mail::MboxParser, Mail::MboxParser::Mail::Body, Mail::MboxParser::Mail::Convertable</p>
