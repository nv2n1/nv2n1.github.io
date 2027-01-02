---
title: "Authen::Simple(3)"
name: "authen-simple"
section: "3"
letter: "a"
url: "/docs/linux/man/3-authen-simple/"
description: "Authen::Simple – Simple Authentication"
---

<p>Authen::Simple – Simple Authentication</p> <h2>SYNOPSIS</h2>
<pre><code>    use Authen::Simple;
    use Authen::Simple::Kerberos;
    use Authen::Simple::SMB;
    my $simple = Authen::Simple-&gt;new(
        Authen::Simple::Kerberos-&gt;new( realm =&gt; 'REALM.COMPANY.COM' ),
        Authen::Simple::SMB-&gt;new( domain =&gt; 'DOMAIN', pdc =&gt; 'PDC' )
    );
    
    if ( $simple-&gt;authenticate( $username, $password ) ) {
        # successfull authentication
    }</code></pre><h2>DESCRIPTION</h2>
<p>Simple and consistent framework for authentication.</p> <h2>METHODS</h2>
<ul> <li>new <p>This method takes an array of &quot;Authen::Simple&quot; adapters. Required.</p> </li> <li>authenticate( $username, $password ) <p>Returns true on success and false on failure.</p> </li>
</ul> <h2>SEE ALSO</h2>
<p>Authen::Simple::ActiveDirectory.</p>
<p>Authen::Simple::CDBI.</p>
<p>Authen::Simple::DBI.</p>
<p>Authen::Simple::FTP.</p>
<p>Authen::Simple::HTTP.</p>
<p>Authen::Simple::Kerberos.</p>
<p>Authen::Simple::LDAP.</p>
<p>Authen::Simple::NIS.</p>
<p>Authen::Simple::PAM.</p>
<p>Authen::Simple::Passwd.</p>
<p>Authen::Simple::POP3.</p>
<p>Authen::Simple::RADIUS.</p>
<p>Authen::Simple::SMB.</p>
<p>Authen::Simple::SMTP.</p>
<p>Authen::Simple::SSH.</p> <h2>AUTHOR</h2>
<p>Christian Hansen &quot;chansen@cpan.org&quot;</p> <h2>COPYRIGHT</h2>
<p>This program is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p>
