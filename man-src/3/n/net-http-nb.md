---
title: "Net::HTTP::NB(3)"
name: "net-http-nb"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-http-nb/"
description: "Net::HTTP::NB – Non-blocking HTTP client"
---

<p>Net::HTTP::NB – Non-blocking HTTP client</p> <h2>VERSION</h2>
<p>version 6.24</p> <h2>SYNOPSIS</h2>
<pre><code> use Net::HTTP::NB;
 my $s = Net::HTTP::NB-&gt;new(Host =&gt; "www.perl.com") || die $@;
 $s-&gt;write_request(GET =&gt; "/");
 use IO::Select;
 my $sel = IO::Select-&gt;new($s);
 READ_HEADER: {
    die "Header timeout" unless $sel-&gt;can_read(10);
    my($code, $mess, %h) = $s-&gt;read_response_headers;
    redo READ_HEADER unless $code;
 }
 while (1) {
    die "Body timeout" unless $sel-&gt;can_read(10);
    my $buf;
    my $n = $s-&gt;read_entity_body($buf, 1024);
    last unless $n;
    print $buf;
 }</code></pre><h2>DESCRIPTION</h2>
<p>Same interface as &quot;Net::HTTP&quot; but it will never try multiple reads when the <b>read_response_headers()</b> or <b>read_entity_body()</b> methods are invoked. This make it possible to multiplex multiple Net::HTTP::NB using select without risk blocking.</p>
<p>If <b>read_response_headers()</b> did not see enough data to complete the headers an empty list is returned.</p>
<p>If <b>read_entity_body()</b> did not see new entity data in its read the value -1 is returned.</p> <h2>SEE ALSO</h2>
<p>Net::HTTP</p> <h2>AUTHOR</h2>
<p>Gisle Aas &lt;gisle@activestate.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2001 by Gisle Aas.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
