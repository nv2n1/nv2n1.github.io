---

title: "pwhois(1)"
name: "pwhois"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pwhois/"
description: "pwhois – Perl written whois client"
---

<p>pwhois – Get Whois information of domains and IP addresses.</p> <h2>VERSION</h2>
<p>version 2.99043</p> <h2>SYNOPSIS</h2>
<pre><code>        pwhois perl.com
        pwhois gnu.org
        pwhois -s police.co.il
        pwhois -c there.is.no.tld.called.foobar
        pwhois yahoo.com whois.networksolutions.com
        pwhois -T 10 funet.fi</code></pre><p>etc etc.....</p><h2>DESCRIPTION</h2>
<p>Just invoke with a domain name, optionally with a whois server name. Switches: <br/> <b>-s</b> attempt to strip the copyright message or disclaimer. <br/> <b>-c</b> attempts to return an empty answer for failed searches. <br/> <b>-e</b> forces die if connection rate to server have been exceeded. <br/> <b>-T</b> set timeout for connection attempts <br/> <b>-t</b> enables caching. <br/> <b>-a</b> specify an ip address that should be used as source address <br/> <b>-d</b> enables debugging messages. <br/> <b>-F</b> returns results of the first query of recursive whois requests <br/> <b>-L</b> returns results of the last query of recursive whois requests (the default) <br/> <b>-A</b> returns results of the all queries of recursive whois requests</p> <h2>NAME</h2>
<p>pwhois - Perl written whois client</p> <h2>AUTHORS</h2>
<p>Ariel Brosh <b>schop@cpan.org</b> Walery Studennikov <b>despair@cpan.org</b></p>
<p>Current Maintainer: Alexander Nalobin <b>nalobin@cpan.org</b></p> <h2>SEE ALSO</h2>
<p>Net::Whois::Raw.</p> <h2>AUTHOR</h2>
<p>Alexander Nalobin &lt;alexander@nalobin.ru&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2002-2026 by Alexander Nalobin.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
