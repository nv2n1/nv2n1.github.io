---
title: "Net::OpenSSH::Compat::SSH2(3)"
name: "net-openssh-compat-ssh2"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-openssh-compat-ssh2/"
description: "Net::OpenSSH::Compat::SSH2 – Net::OpenSSH adapter for Net::SSH2 API compatibility"
---

<p>Net::OpenSSH::Compat::SSH2 – Net::OpenSSH adapter for Net::SSH2 API compatibility</p> <h2>SYNOPSIS</h2>
<pre><code>  use Net::OpenSSH::Compat::SSH2 qw(:supplant);
  use Net::SSH2;
  my $ssh2 = Net::SSH2-&gt;new;
  $ssh2-&gt;connect('host');
  $ssh2-&gt;auth_publickey("jsmith",
                        "/home/jsmith/.ssh/id_dsa.pub",
                        "/home/jsmith/.ssh/id_dsa");
  my $c = $ssh2-&gt;channel;
  $c-&gt;exec("ls");
  print while &lt;$c&gt;;
  $c-&gt;close;
  print "exit status: ", $c-&gt;exit_status, "\n";</code></pre><h2>DESCRIPTION</h2>
<p>This module implements Net::SSH2 API on top of Net::OpenSSH.</p>
<p>After the module is loaded as...</p>

<pre>  use Net::OpenSSH::Compat::SSH2 qw(:supplant);
</pre>
<p>it will supplant the Net::SSH2 module as if it was installed on the machine and use Net::OpenSSH under the hood to handle SSH operations.</p>
<p>Most programs using Net::SSH2 should continue to work without any change.</p> <h3>Setting defaults</h3>
<p>The hash %Net::OpenSSH::Compat::SSH2::DEFAULTS can be used to set default values for Net::OpenSSH and other modules called under the hood and otherwise not accessible through the Net::SSH2 API.</p>
<p>The entries currently supported are:</p>
<dl> 
<dt>connection =&gt; [ %opts ]</dt> 
<dd>Extra options passed to &quot;Net::OpenSSH::new&quot; constructor. <p>Example:</p>  <pre>  $Net::OpenSSH::Compat::SSH2::DEFAULTS{connection} =
    [ ssh_path =&gt; &quot;/opt/SSH/bin/ssh&quot; ];
    </pre> </dd> 
<dt>channel =&gt; [ %opts ]</dt> 
<dd>Extra options passed to &quot;Net::OpenSSH::open_ex&quot; method.</dd> 
<dt>sftp =&gt; [ %opts ]</dt> 
<dd>Extra options passed to &quot;Net::SFTP::Foreign::new&quot; constructor.  <pre>  $Net::OpenSSH::Compat::SSH2::DEFAULTS{connection} =
    [ read_ahead =&gt; 128 * 1024, queue_size =&gt; 20 ];
    </pre> </dd>
</dl> <h2>BUGS AND SUPPORT</h2>
<p><b>This is a work in progress.</b></p>
<p>Besides that, there are some functionality of Net::SSH2 that can not be emulated with Net::OpenSSH. Fortunately, the missing bits are rarely used so probably you may not need them at all.</p>
<p>Specifically, the return values from the &quot;$ssh2-&gt;method($ATTR)&quot; are not real but faked ones. &quot;auth_list&quot; return value is also faked.</p>
<p>Anyway, if your Net::SSH2 script fails, fill a bug report at the CPAN RT bugtracker (&lt;https://rt.cpan.org/Ticket/Create.html?Queue=Net-OpenSSH-Compat&gt;) or just send me an e-mail with the details.</p>
<p>Include at least:</p>
<dl> 
<dt>1 - The full source of the script</dt> 
 
<dt>2 - A description of what happens in your machine</dt> 
 
<dt>3 - What you thing it should be happening</dt> 
 
<dt>4 - What happens when you use the real Net::SSH2</dt> 
 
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
