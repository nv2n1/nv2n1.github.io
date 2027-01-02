---
title: "Mail::MboxParser::Mail::Convertable(3)"
name: "mail-mboxparser-mail-convertable"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-mboxparser-mail-convertable/"
description: "Mail::MboxParser::Mail::Convertable – convert mail for sending etc."
---

<p>Mail::MboxParser::Mail::Convertable – convert mail for sending etc.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Mail::MboxParser;
    [...]
    
    # $msg is a Mail::MboxParser::Mail-object
    my $mail = $msg-&gt;make_convertable; 
    $mail-&gt;delete_from_header('date', 'message-id');
    $mail-&gt;replace_in_header('to', 'john.doe@foobar.com');
    $mail-&gt;add_to_header( ['cc', 'john.does.brother@foobar.com'],
                          where =&gt; 'BEHIND' );
    $mail-&gt;send('sendmail');</code></pre><h2>DESCRIPTION</h2>
<p>This class adds means to convert an email object into something that could be send via SMTP, NNTP or dumped to a file or filehandle. Therefore, methods are provided that change the structure of an email which includes adding and removing of header-fields, MIME-parts etc and transforming them into objects of related modules.</p>
<p>Currently, only basic manipulation of the header and sending using Mail::Mailer is provided. More is to come soon.</p>
<p>This class works non-destructive. You first create a Convertable-object and do any modifications on this while the Mail-object from which it was derived will not be touched.</p> <h2>METHODS</h2>
<dl> 
<dt>delete_from_header(header-fields)</dt> 
<dd>Given a list of header-field names, these fields will be removed from the header. If you want to re-send a message, you could for instance remove the cc-field cause otherwise the message would be carbon-copied to the addresses listed in the cc-field.</dd> 
<dt>add_to_header(array-ref)</dt> 
 
<dt>add_to_header(array-ref, where =&gt; 'BEFORE' | 'BEHIND')</dt> 
<dd><b>add_to_header()</b> takes a reference to a two-element list whose first element specifies the header-field to add or to add to while the second elements specifies the data that should be added. 'where' specifies whether to add at the beginning or at the end of the header. Defaults to 'BEHIND' if not given.</dd> 
<dt>replace_in_header(header-field, new_data)</dt> 
<dd>First element must be the header-field to be replaced while the second argument must be a string indicating what will be the new content of the header-field.</dd> 
<dt>send(command, args)</dt> 
<dd>Literally inherited from Mail::Internet. Commands can be &quot;mail&quot; (using the UNIX-mail program), &quot;sendmail&quot; (using a configured sendmail or compatible MTA like exim), &quot;smtp&quot; (for using Net::SMTP) and &quot;test&quot; which will only display what would be sent using /bin/echo. Additional arguments will be passed on to Mail::Mailer-&gt;<b>new()</b> which is in fact what Mail::Internet-&gt;<b>send()</b> uses. <p>For more details, see Mail::Mailer</p> </dd>
</dl> <h2>VERSION</h2>
<p>This is version 0.55.</p> <h2>AUTHOR AND COPYRIGHT</h2>
<p>Tassilo von Parseval &lt;tassilo.von.parseval@rwth-aachen.de&gt;</p>
<p>Copyright (c) 2001-2005 Tassilo von Parseval. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Mail::Internet, Mail::Mailer</p>
