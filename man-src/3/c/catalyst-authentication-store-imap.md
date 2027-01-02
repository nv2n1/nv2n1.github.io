---
title: "Catalyst::Authentication::Store::IMAP(3)"
name: "catalyst-authentication-store-imap"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-authentication-store-imap/"
description: "Catalyst::Authentication::Store::IMAP – Authentication store accessing an IMAP server."
---

<p>Catalyst::Authentication::Store::IMAP – Authentication store accessing an IMAP server.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Catalyst qw(
      Authentication
      );
    __PACKAGE__-&gt;config(
      'authentication' =&gt; {
         default_realm =&gt; "imap",
         realms =&gt; {
           imap =&gt; {
             credential =&gt; {
               class          =&gt; "Password",
               password_field =&gt; "password",
               password_type  =&gt; "self_check",
             },
             store =&gt; {
               class =&gt; 'IMAP',
               host  =&gt; 'localhost',
             },
           },
         },
       },
    );
    sub login : Global {
        my ( $self, $c ) = @_;
        $c-&gt;authenticate({
                          id          =&gt; $c-&gt;req-&gt;param("login"), 
                          password    =&gt; $c-&gt;req-&gt;param("password") 
                         });
        $c-&gt;res-&gt;body("Welcome " . $c-&gt;user-&gt;username . "!");
    }</code></pre><h2>DESCRIPTION</h2>
<p>This plugin implements the Catalyst::Authentication v.10 API. Read that documentation first if you are upgrading from a previous version of this plugin.</p>
<p>This plugin uses &quot;Mail::IMAPClient&quot; to let your application authenticate against an IMAP server. The used imap client object is stored on the stash as imapclient for use in other components.</p> <h2>CONFIGURATION OPTIONS</h2> <h3>host</h3>
<p>Sets the host name (or IP address) of the IMAP server.</p> <h3>port</h3>
<p>Optionally set the port to connect to, defaults to 143. If you specify port 993, IO::Socket::SSL will be used for connecting.</p> <h2>ATTRIBUTES</h2> <h3>host</h3>
<p>The host name used to connect to.</p> <h2>METHODS</h2> <h3>new</h3> <h3>from_session</h3> <h3>find_user</h3> <h2>SEE ALSO</h2>
<p>Catalyst::Authentication::Store::IMAP::User Catalyst::Plugin::Authentication, Mail::IMAPClient</p> <h2>AUTHORS</h2>
<p>Stefan Seifert &lt;nine@cpan.org&gt;</p> <h2>LICENSE</h2>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p>
