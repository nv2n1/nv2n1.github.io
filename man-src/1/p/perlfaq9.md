---

title: "perlfaq9(1)"
name: "perlfaq9"
section: "1"
letter: "p"
url: "/docs/linux/man/1-perlfaq9/"
description: "perlfaq9 – Web, Email and Networking"
---

<p>perlfaq9 – Web, Email and Networking</p> <h2>VERSION</h2>
<p>version 5.20250619</p> <h2>DESCRIPTION</h2>
<p>This section deals with questions related to running web sites, sending and receiving email as well as general networking.</p> <h3>Should I use a web framework?</h3>
<p>Yes. If you are building a web site with any level of interactivity (forms / users / databases), you will want to use a framework to make handling requests and responses easier.</p>
<p>If there is no interactivity then you may still want to look at using something like Template Toolkit &lt;https://metacpan.org/module/Template&gt; or Plack::Middleware::TemplateToolkit so maintenance of your HTML files (and other assets) is easier.</p> <h3>Which web framework should I use?</h3>
<p>There is no simple answer to this question. Perl frameworks can run everything from basic file servers and small-scale intranets to massive multinational multilingual websites that are the core to international businesses.</p>
<p>Below is a list of a few frameworks with comments which might help you in making a decision, depending on your specific requirements. Start by reading the docs, then ask questions on the relevant mailing list or IRC channel.</p>
<dl> 
<dt>Catalyst</dt> 
<dd>Strongly object-oriented and fully-featured with a long development history and a large community and addon ecosystem. It is excellent for large and complex applications, where you have full control over the server.</dd> 
<dt>Dancer2</dt> 
<dd>Free of legacy weight, providing a lightweight and easy-to-learn API. Has a growing addon ecosystem. It is best used for smaller projects and very easy to learn for beginners.</dd> 
<dt>Mojolicious</dt> 
<dd>Self-contained and powerful for both small and larger projects, with a focus on HTML5 and real-time web technologies such as WebSockets.</dd> 
<dt>Web::Simple</dt> 
<dd>Strongly object-oriented and minimal, built for speed and intended as a toolkit for building micro web apps, custom frameworks or for tieing together existing Plack-compatible web applications with one central dispatcher.</dd>
</dl>
<p>All of these interact with or use Plack which is worth understanding the basics of when building a website in Perl (there is a lot of useful Plack::Middleware &lt;https://metacpan.org/search?q=plack%3A%3Amiddleware&gt;).</p> <h3>What is Plack and PSGI?</h3>
<p>PSGI is the Perl Web Server Gateway Interface Specification, it is a standard that many Perl web frameworks use, you should not need to understand it to build a web site, the part you might want to use is Plack.</p>
<p>Plack is a set of tools for using the PSGI stack. It contains middleware &lt;https://metacpan.org/search?q=plack%3A%3Amiddleware&gt; components, a reference server and utilities for Web application frameworks. Plack is like Ruby's Rack or Python's Paste for WSGI.</p>
<p>You could build a web site using Plack and your own code, but for anything other than a very basic web site, using a web framework (that uses &lt;https://plackperl.org&gt;) is a better option.</p> <h3>How do I remove HTML from a string?</h3>
<p>Use HTML::Strip, or HTML::FormatText which not only removes HTML but also attempts to do a little simple formatting of the resulting plain text.</p> <h3>How do I extract URLs?</h3>
<p>HTML::SimpleLinkExtor will extract URLs from HTML, it handles anchors, images, objects, frames, and many other tags that can contain a URL. If you need anything more complex, you can create your own subclass of HTML::LinkExtor or HTML::Parser. You might even use HTML::SimpleLinkExtor as an example for something specifically suited to your needs.</p>
<p>You can use URI::Find or URL::Search to extract URLs from an arbitrary text document.</p> <h3>How do I fetch an HTML file?</h3>
<p>(contributed by brian d foy)</p>
<p>The core HTTP::Tiny module can fetch web resources and give their content back to you as a string:</p>

<pre>    use HTTP::Tiny;
    my $ua = HTTP::Tiny-&gt;new;
    my $html = $ua-&gt;get( &quot;http://www.example.com/index.html&quot; )-&gt;{content};
</pre>
<p>It can also store the resource directly in a file:</p>

<pre>    $ua-&gt;mirror( &quot;http://www.example.com/index.html&quot;, &quot;foo.html&quot; );
</pre>
<p>If you need to do something more complicated, the HTTP::Tiny object can be customized by setting attributes, or you can use LWP::UserAgent from the libwww-perl distribution or Mojo::UserAgent from the Mojolicious distribution to make common tasks easier. If you want to simulate an interactive web browser, you can use the WWW::Mechanize module.</p> <h3>How do I automate an HTML form submission?</h3>
<p>If you are doing something complex, such as moving through many pages and forms or a web site, you can use WWW::Mechanize. See its documentation for all the details.</p>
<p>If you're submitting values using the GET method, create a URL and encode the form using the &quot;www_form_urlencode&quot; method from HTTP::Tiny:</p>

<pre>    use HTTP::Tiny;
    my $ua = HTTP::Tiny-&gt;new;
    my $query = $ua-&gt;www_form_urlencode([ q =&gt; 'DB_File', lucky =&gt; 1 ]);
    my $url = &quot;https://metacpan.org/search?$query&quot;;
    my $content = $ua-&gt;get($url)-&gt;{content};
</pre>
<p>If you're using the POST method, the &quot;post_form&quot; method will encode the content appropriately.</p>

<pre>    use HTTP::Tiny;
    my $ua = HTTP::Tiny-&gt;new;
    my $url = 'https://metacpan.org/search';
    my $form = [ q =&gt; 'DB_File', lucky =&gt; 1 ];
    my $content = $ua-&gt;post_form($url, $form)-&gt;{content};
</pre> <h3>How do I decode or create those %-encodings on the web?</h3>
<p>Most of the time you should not need to do this as your web framework, or if you are making a request, the LWP or other module would handle it for you.</p>
<p>To encode a string yourself, use the URI::Escape module. The &quot;uri_escape&quot; function returns the escaped string:</p>

<pre>    my $original = &quot;Colon : Hash # Percent %&quot;;
    my $escaped = uri_escape( $original );
    print &quot;$escaped\n&quot;; # 'Colon%20%3A%20Hash%20%23%20Percent%20%25'
</pre>
<p>To decode the string, use the &quot;uri_unescape&quot; function:</p>

<pre>    my $unescaped = uri_unescape( $escaped );
    print $unescaped; # back to original
</pre>
<p>Remember not to encode a full URI, you need to escape each component separately and then join them together.</p> <h3>How do I redirect to another page?</h3>
<p>Most Perl Web Frameworks will have a mechanism for doing this, using the Catalyst framework it would be:</p>

<pre>    $c-&gt;res-&gt;redirect($url);
    $c-&gt;detach();
</pre>
<p>If you are using Plack (which most frameworks do), then Plack::Middleware::Rewrite is worth looking at if you are migrating from Apache or have URL's you want to always redirect.</p> <h3>How do I put a password on my web pages?</h3>
<p>See if the web framework you are using has an authentication system and if that fits your needs.</p>
<p>Alternatively, look at Plack::Middleware::Auth::Basic, or one of the other Plack authentication &lt;https://metacpan.org/search?q=plack+auth&gt; options.</p> <h3>How do I make sure users can't enter values into a form that causes my CGI script to do bad things?</h3>
<p>(contributed by brian d foy)</p>
<p>You can't prevent people from sending your script bad data. Even if you add some client-side checks, people may disable them or bypass them completely. For instance, someone might use a module such as LWP to submit to your web site. If you want to prevent data that try to use SQL injection or other sorts of attacks (and you should want to), you have to not trust any data that enter your program.</p>
<p>The perlsec documentation has general advice about data security. If you are using the DBI module, use placeholders to fill in data. If you are running external programs with &quot;system&quot; or &quot;exec&quot;, use the list forms. There are many other precautions that you should take, too many to list here, and most of them fall under the category of not using any data that you don't intend to use. Trust no one.</p> <h3>How do I parse a mail header?</h3>
<p>Use the Email::MIME module. It's well-tested and supports all the craziness that you'll see in the real world (comment-folding whitespace, encodings, comments, etc.).</p>

<pre>  use Email::MIME;
  my $message = Email::MIME-&gt;new($rfc2822);
  my $subject = $message-&gt;header('Subject');
  my $from    = $message-&gt;header('From');
</pre>
<p>If you've already got some other kind of email object, consider passing it to Email::Abstract and then using its cast method to get an Email::MIME object:</p>

<pre>  my $abstract = Email::Abstract-&gt;new($mail_message_object);
  my $email_mime_object = $abstract-&gt;cast('Email::MIME');
</pre> <h3>How do I check a valid mail address?</h3>
<p>(partly contributed by Aaron Sherman)</p>
<p>This isn't as simple a question as it sounds. There are two parts:</p>
<p>a) How do I verify that an email address is correctly formatted?</p>
<p>b) How do I verify that an email address targets a valid recipient?</p>
<p>Without sending mail to the address and seeing whether there's a human on the other end to answer you, you cannot fully answer part <i>b</i>, but the Email::Valid module will do both part <i>a</i> and part <i>b</i> as far as you can in real-time.</p>
<p>Our best advice for verifying a person's mail address is to have them enter their address twice, just as you normally do to change a password. This usually weeds out typos. If both versions match, send mail to that address with a personal message. If you get the message back and they've followed your directions, you can be reasonably assured that it's real.</p>
<p>A related strategy that's less open to forgery is to give them a PIN (personal ID number). Record the address and PIN (best that it be a random one) for later processing. In the mail you send, include a link to your site with the PIN included. If the mail bounces, you know it's not valid. If they don't click on the link, either they forged the address or (assuming they got the message) following through wasn't important so you don't need to worry about it.</p> <h3>How do I decode a MIME/BASE64 string?</h3>
<p>The MIME::Base64 package handles this as well as the MIME/QP encoding. Decoding base 64 becomes as simple as:</p>

<pre>    use MIME::Base64;
    my $decoded = decode_base64($encoded);
</pre>
<p>The Email::MIME module can decode base 64-encoded email message parts transparently so the developer doesn't need to worry about it.</p> <h3>How do I find the user's mail address?</h3>
<p>Ask them for it. There are so many email providers available that it's unlikely the local system has any idea how to determine a user's email address.</p>
<p>The exception is for organization-specific email (e.g. foo@yourcompany.com) where policy can be codified in your program. In that case, you could look at $ENV{USER}, $ENV{LOGNAME}, and getpwuid($&lt;) in scalar context, like so:</p>

<pre>  my $user_name = getpwuid($&lt;)
</pre>
<p>But you still cannot make assumptions about whether this is correct, unless your policy says it is. You really are best off asking the user.</p> <h3>How do I send email?</h3>
<p>Use the Email::Stuffer module, like so:</p>

<pre>  # first, create your message
  my $message = Email::Stuffer-&gt;from('you@example.com')
                              -&gt;to('friend@example.com')
                              -&gt;subject('Happy birthday!')
                              -&gt;text_body(&quot;Happy birthday to you!\n&quot;);
  $message-&gt;send_or_die;
</pre>
<p>By default, Email::Sender::Simple (the &quot;send&quot; and &quot;send_or_die&quot; methods use this under the hood) will try &quot;sendmail&quot; first, if it exists in your $PATH. This generally isn't the case. If there's a remote mail server you use to send mail, consider investigating one of the Transport classes. At the time of writing, the available transports include:</p>
<dl> 
<dt>Email::Sender::Transport::Sendmail</dt> 
<dd>This is the default. If you can use the <b><a href="/docs/linux/man/1-mail/">mail</a></b>(1) or <b><a href="/docs/linux/man/1-mailx/">mailx</a></b>(1) program to send mail from the machine where your code runs, you should be able to use this.</dd> 
<dt>Email::Sender::Transport::SMTP</dt> 
<dd>This transport contacts a remote SMTP server over TCP. It optionally uses TLS or SSL and can authenticate to the server via SASL.</dd>
</dl>
<p>Telling Email::Stuffer to use your transport is straightforward.</p>

<pre>  $message-&gt;transport($email_sender_transport_object)-&gt;send_or_die;
</pre> <h3>How do I use MIME to make an attachment to a mail message?</h3>
<p>Email::MIME directly supports multipart messages. Email::MIME objects themselves are parts and can be attached to other Email::MIME objects. Consult the Email::MIME documentation for more information, including all of the supported methods and examples of their use.</p>
<p>Email::Stuffer uses Email::MIME under the hood to construct messages, and wraps the most common attachment tasks with the simple &quot;attach&quot; and &quot;attach_file&quot; methods.</p>

<pre>  Email::Stuffer-&gt;to('friend@example.com')
                -&gt;subject('The file')
                -&gt;attach_file('stuff.csv')
                -&gt;send_or_die;
</pre> <h3>How do I read email?</h3>
<p>Use the Email::Folder module, like so:</p>

<pre>  use Email::Folder;
  my $folder = Email::Folder-&gt;new('/path/to/email/folder');
  while(my $message = $folder-&gt;next_message) {
    # next_message returns Email::Simple objects, but we want
    # Email::MIME objects as they're more robust
    my $mime = Email::MIME-&gt;new($message-&gt;as_string);
  }
</pre>
<p>There are different classes in the Email::Folder namespace for supporting various mailbox types. Note that these modules are generally rather limited and only support <b>reading</b> rather than writing.</p> <h3>How do I find out my hostname, domainname, or IP address?</h3>
<p>(contributed by brian d foy)</p>
<p>The Net::Domain module, which is part of the Standard Library starting in Perl 5.7.3, can get you the fully qualified domain name (FQDN), the host name, or the domain name.</p>

<pre>    use Net::Domain qw(hostname hostfqdn hostdomain);
    my $host = hostfqdn();
</pre>
<p>The Sys::Hostname module, part of the Standard Library, can also get the hostname:</p>

<pre>    use Sys::Hostname;
    $host = hostname();
</pre>
<p>The Sys::Hostname::Long module takes a different approach and tries harder to return the fully qualified hostname:</p>

<pre>  use Sys::Hostname::Long 'hostname_long';
  my $hostname = hostname_long();
</pre>
<p>To get the IP address, you can use the &quot;gethostbyname&quot; built-in function to turn the name into a number. To turn that number into the dotted octet form (a.b.c.d) that most people expect, use the &quot;inet_ntoa&quot; function from the Socket module, which also comes with perl.</p>

<pre>    use Socket;
    my $address = inet_ntoa(
        scalar gethostbyname( $host || 'localhost' )
    );
</pre> <h3>How do I fetch/put an (S)FTP file?</h3>
<p>Net::FTP, and Net::SFTP allow you to interact with FTP and SFTP (Secure FTP) servers.</p> <h3>How can I do RPC in Perl?</h3>
<p>Use one of the RPC modules( &lt;https://metacpan.org/search?q=RPC&gt; ).</p> <h2>AUTHOR AND COPYRIGHT</h2>
<p>Copyright (c) 1997-2010 Tom Christiansen, Nathan Torkington, and other authors as noted. All rights reserved.</p>
<p>This documentation is free; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>Irrespective of its distribution, all code examples in this file are hereby placed into the public domain. You are permitted and encouraged to use this code in your own programs for fun or for profit as you see fit. A simple comment in the code giving credit would be courteous but is not required.</p>
