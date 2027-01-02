---
title: "Net::OpenSSH::Compat(3)"
name: "net-openssh-compat"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-openssh-compat/"
description: "Net::OpenSSH::Compat – Compatibility modules for Net::OpenSSH"
---

<p>Net::OpenSSH::Compat – Compatibility modules for Net::OpenSSH</p> <h2>SYNOPSIS</h2>
<pre><code>  use Net::OpenSSH::Compat 'Net::SSH2';
  use Net::OpenSSH::Compat 'Net::SSH::Perl';</code></pre><h2>DESCRIPTION</h2>
<p>This package contains a set of adapter modules that run on top of Net::OpenSSH providing the APIs of other SSH modules available from CPAN.</p>
<p>Currently, there are adapters available for Net::SSH2 and Net::SSH::Perl. Adapters for Net::SSH and Net::SFTP are planned... maybe also for Net::SCP and Net::SCP::Expect if somebody request them.</p> <h2>BUGS AND SUPPORT</h2>
<p><b>This is a work in progress.</b></p>
<p>If you find any bug fill a report at the CPAN RT bugtracker (&lt;https://rt.cpan.org/Ticket/Create.html?Queue=Net-OpenSSH-Compat&gt;) or just send me an e-mail with the details.</p> <h3>Git repository</h3>
<p>The source code repository is at &lt;https://github.com/salva/p5-Net-OpenSSH-Compat&gt;.</p> <h3>My wishlist</h3>
<p>If you like this module and you're feeling generous, take a look at my Amazon Wish List: &lt;http://amzn.com/w/1WU1P6IR5QZ42&gt;</p>
<p>Also consider contributing to the OpenSSH project this module builds upon: &lt;http://www.openssh.org/donations.html&gt;.</p> <h2>SEE ALSO</h2>
<p>Net::OpenSSH, Net::OpenSSH::Compat::SSH2, Net::OpenSSH::Compat::Perl.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2011, 2014-2016 by Salvador Fandiño (sfandino@yahoo.com)</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.10.1 or, at your option, any later version of Perl 5 you may have available.</p>
