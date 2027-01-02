---
title: "AnyEvent::FTP::Client::Site::Microsoft(3)"
name: "anyevent-ftp-client-site-microsoft"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-ftp-client-site-microsoft/"
description: "AnyEvent::FTP::Client::Site::Microsoft – Site specific commands for Microsoft FTP Service"
---

<p>AnyEvent::FTP::Client::Site::Microsoft – Site specific commands for Microsoft FTP Service</p> <h2>VERSION</h2>
<p>version 0.20</p> <h2>SYNOPSIS</h2>
<pre><code> use AnyEvent::FTP::Client;
 my $client = AnyEvent::FTP::Client-&gt;new;
 $client-&gt;connect('ftp://iisserver')-&gt;cb(sub {
   # toggle dir style
   $client-&gt;site-&gt;microsoft-&gt;dirstyle-&gt;cb(sub {
 
     $client-&gt;list-&gt;cb(sub {
       my $list = shift
       # $list is in first style.
 
       $client-&gt;site-&gt;microsoft-&gt;dirstyle-&gt;cb(sub {
 
         $client-&gt;list-&gt;cb(sub {
           my $list = shift;
           # list is in second style.
         });
 
       });
     });
 
   });
 });</code></pre><h2>DESCRIPTION</h2>
<p>This class provides Microsoft's IIS SITE commands.</p> <h2>METHODS</h2> <h3>dirstyle</h3>
<pre> $client-&gt;site-&gt;microsoft-&gt;dirstyle
</pre>
<p>Toggle between directory listing output styles.</p> <h2>AUTHOR</h2>
<p>Author: Graham Ollis &lt;plicease@cpan.org&gt;</p>
<p>Contributors:</p>
<p>Ryo Okamoto</p>
<p>Shlomi Fish</p>
<p>José Joaquín Atria</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017-2022 by Graham Ollis.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
