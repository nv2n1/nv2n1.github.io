---
title: "Net::OpenSSH::Compat::Perl(3)"
name: "net-openssh-compat-perl"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-openssh-compat-perl/"
description: "Net::OpenSSH::Compat::Perl – Net::OpenSSH adapter for Net::SSH::Perl API compatibility"
---

<p>Net::OpenSSH::Compat::Perl – Net::OpenSSH adapter for Net::SSH::Perl API compatibility</p> <h2>SYNOPSIS</h2>
<pre><code>  use Net::OpenSSH::Compat::Perl qw(:supplant);
  use Net::SSH::Perl;
  my $ssh = Net::SSH::Perl-&gt;new('host');
  $ssh-&gt;login($user, $passwd);
  my ($out, $err, $rc) = $ssh-&gt;cmd($cmd);</code></pre><h2>DESCRIPTION</h2>
<p>This module implements a subset of Net::SSH::Perl API on top of Net::OpenSSH.</p>
<p>After the module is loaded as...</p>

<pre>  use Net::OpenSSH::Compat::Perl qw(:supplant);
</pre>
<p>... it supplants the Net::SSH::Perl module as if it were installed on the machine using Net::OpenSSH under the hood to handle SSH operations.</p> <h3>Setting defaults</h3>
<p>The hash %Net::OpenSSH::Compat::Perl::DEFAULTS can be used to set default values for Net::OpenSSH and other modules called under the hood and otherwise not accessible through the Net::SSH::Perl API.</p>
<p>The entries currently supported are:</p>
<dl> 
<dt>connection =&gt; [ %opts ]</dt> 
<dd>Extra options passed to &quot;Net::OpenSSH::new&quot; constructor. <p>Example:</p>  <pre>  $Net::OpenSSH::Compat::SSH::Perl::DEFAULTS{connection} =
    [ ssh_path =&gt; &quot;/opt/SSH/bin/ssh&quot; ];
    </pre> </dd>
</dl> <h2>BUGS AND SUPPORT</h2>
<p><b>This is a work in progress.</b></p>
<p>&quot;register_handler&quot; method is not supported.</p>
<p>Net::SSH::Perl submodules (i.e. Net::SSH::Perl::Channel) are not emulated.</p>
<p>Anyway, if your Net::SSH::Perl script fails, fill a bug report at the CPAN RT bugtracker (&lt;https://rt.cpan.org/Ticket/Create.html?Queue=Net-OpenSSH-Compat&gt;) or just send me an e-mail with the details.</p>
<p>Include at least:</p>
<dl> 
<dt>1 - The full source of the script</dt> 
 
<dt>2 - A description of what happens in your machine</dt> 
 
<dt>3 - What you thing it should be happening</dt> 
 
<dt>4 - What happens when you use the real Net::SSH::Perl</dt> 
 
<dt>5 - The version and name of your operating system</dt> 
 
<dt>6 - The version of the OpenSSH ssh client installed on your machine (&quot;ssh -V&quot;)</dt> 
 
<dt>7 - The Perl version (&quot;perl -V&quot;)</dt> 
 
<dt>8 - The versions of the Perl packages Net::OpenSSH, IO::Pty and this Net::OpenSSH::Compat.</dt> 

</dl> <h3>Git repository</h3>
<p>The source code repository is at &lt;https://github.com/salva/p5-Net-OpenSSH-Compat&gt;.</p> <h3>My wishlist</h3>
<p>If you like this module and you're feeling generous, take a look at my Amazon Wish List: &lt;http://amzn.com/w/1WU1P6IR5QZ42&gt;</p>
<p>Also consider contributing to the OpenSSH project this module builds upon: &lt;http://www.openssh.org/donations.html&gt;.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2011, 2014-2016 by Salvador Fandiño (sfandino@yahoo.com)</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.10.0 or, at your option, any later version of Perl 5 you may have available.</p>
