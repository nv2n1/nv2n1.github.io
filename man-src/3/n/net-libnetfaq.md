---
title: "Net::libnetFAQ(3)"
name: "net-libnetfaq"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-libnetfaq/"
description: "libnetFAQ – libnet Frequently Asked Questions"
---

<p>libnetFAQ – libnet Frequently Asked Questions</p> <h2>DESCRIPTION</h2> <h3>Where to get this document</h3>
<p>This document is distributed with the libnet distribution, and is also available on the libnet web page at</p>
<p>&lt;https://metacpan.org/release/libnet&gt;</p> <h3>How to contribute to this document</h3>
<p>You may report corrections, additions, and suggestions on the CPAN Request Tracker at</p>
<p>&lt;https://rt.cpan.org/Public/Bug/Report.html?Queue=libnet&gt;</p> <h2>Author and Copyright Information</h2>
<p>Copyright (C) 1997-1998 Graham Barr. All rights reserved. This document is free; you can redistribute it and/or modify it under the same terms as Perl itself, i.e. under the terms of either the GNU General Public License or the Artistic License, as specified in the <i>LICENCE</i> file.</p>
<p>Steve Hay &lt;shay@cpan.org &lt;mailto:shay@cpan.org&gt;&gt; is now maintaining libnet as of version 1.22_02.</p> <h3>Disclaimer</h3>
<p>This information is offered in good faith and in the hope that it may be of use, but is not guaranteed to be correct, up to date, or suitable for any particular purpose whatsoever. The authors accept no liability in respect of this information or its use.</p> <h2>Obtaining and installing libnet</h2> <h3>What is libnet ?</h3>
<p>libnet is a collection of perl5 modules which all related to network programming. The majority of the modules available provided the client side of popular server-client protocols that are used in the internet community.</p> <h3>Which version of perl do I need ?</h3>
<p>This version of libnet requires Perl 5.8.1 or higher.</p> <h3>What other modules do I need ?</h3>
<p>No non-core modules are required for normal use, except on os390, which requires Convert::EBCDIC.</p>
<p>Authen::SASL is required for AUTH support.</p>
<p>IO::Socket::SSL version 2.007 or higher is required for SSL support.</p>
<p>IO::Socket::IP version 0.25 or IO::Socket::INET6 version 2.62 is required for IPv6 support.</p> <h3>What machines support libnet ?</h3>
<p>libnet itself is an entirely perl-code distribution so it should work on any machine that perl runs on.</p> <h3>Where can I get the latest libnet release</h3>
<p>The latest libnet release is always on CPAN, you will find it in</p>
<p>&lt;https://metacpan.org/release/libnet&gt;</p> <h2>Using Net::FTP</h2> <h3>How do I download files from an FTP server ?</h3>
<p>An example taken from an article posted to comp.lang.perl.misc</p>

<pre>    #!/your/path/to/perl
    # a module making life easier
    use Net::FTP;
    # for debugging: $ftp = Net::FTP-&gt;new('site','Debug',10);
    # open a connection and log in!
    $ftp = Net::FTP-&gt;new('target_site.somewhere.xxx');
    $ftp-&gt;login('username','password');
    # set transfer mode to binary
    $ftp-&gt;binary();
    # change the directory on the ftp site
    $ftp-&gt;cwd('/some/path/to/somewhere/');
    foreach $name ('file1', 'file2', 'file3') {
    # get's arguments are in the following order:
    # ftp server's filename
    # filename to save the transfer to on the local machine
    # can be simply used as get($name) if you want the same name
      $ftp-&gt;get($name,$name);
    }
    # ftp done!
    $ftp-&gt;quit;
</pre> <h3>How do I transfer files in binary mode ?</h3>
<p>To transfer files without &lt;LF&gt;&lt;CR&gt; translation Net::FTP provides the &quot;binary&quot; method</p>

<pre>    $ftp-&gt;binary;
</pre> <h3>How can I get the size of a file on a remote FTP server ?</h3> <h3>How can I get the modification time of a file on a remote FTP server ?</h3> <h3>How can I change the permissions of a file on a remote server ?</h3>
<p>The FTP protocol does not have a command for changing the permissions of a file on the remote server. But some ftp servers may allow a chmod command to be issued via a SITE command, eg</p>

<pre>    $ftp-&gt;quot('site chmod 0777',$filename);
</pre>
<p>But this is not guaranteed to work.</p> <h3>Can I do a reget operation like the ftp command ?</h3> <h3>How do I get a directory listing from an FTP server ?</h3> <h3>Changing directory to &quot;&quot; does not fail ?</h3>
<p>Passing an argument of &quot;&quot; to -&gt;<b>cwd()</b> has the same affect of calling -&gt;<b>cwd()</b> without any arguments. Turn on Debug (<i>See below</i>) and you will see what is happening</p>

<pre>    $ftp = Net::FTP-&gt;new($host, Debug =&gt; 1);
    $ftp-&gt;login;
    $ftp-&gt;cwd(&quot;&quot;);
</pre>
<p>gives</p>

<pre>    Net::FTP=GLOB(0x82196d8)&gt;&gt;&gt; CWD /
    Net::FTP=GLOB(0x82196d8)&lt;&lt;&lt; 250 CWD command successful.
</pre> <h3>I am behind a SOCKS firewall, but the Firewall option does not work ?</h3>
<p>The Firewall option is only for support of one type of firewall. The type supported is an ftp proxy.</p>
<p>To use Net::FTP, or any other module in the libnet distribution, through a SOCKS firewall you must create a socks-ified perl executable by compiling perl with the socks library.</p> <h3>I am behind an FTP proxy firewall, but cannot access machines outside ?</h3>
<p>Net::FTP implements the most popular ftp proxy firewall approach. The scheme implemented is that where you log in to the firewall with &quot;user@hostname&quot;</p>
<p>I have heard of one other type of firewall which requires a login to the firewall with an account, then a second login with &quot;user@hostname&quot;. You can still use Net::FTP to traverse these firewalls, but a more manual approach must be taken, eg</p>

<pre>    $ftp = Net::FTP-&gt;new($firewall) or die $@;
    $ftp-&gt;login($firewall_user, $firewall_passwd) or die $ftp-&gt;message;
    $ftp-&gt;login($ext_user . '@' . $ext_host, $ext_passwd) or die $ftp-&gt;message.
</pre> <h3>My ftp proxy firewall does not listen on port 21</h3>
<p>FTP servers usually listen on the same port number, port 21, as any other FTP server. But there is no reason why this has to be the case.</p>
<p>If you pass a port number to Net::FTP then it assumes this is the port number of the final destination. By default Net::FTP will always try to connect to the firewall on port 21.</p>
<p>Net::FTP uses IO::Socket to open the connection and IO::Socket allows the port number to be specified as part of the hostname. So this problem can be resolved by either passing a Firewall option like &quot;hostname:1234&quot; or by setting the &quot;ftp_firewall&quot; option in Net::Config to be a string in the same form.</p> <h3>Is it possible to change the file permissions of a file on an FTP server ?</h3>
<p>The answer to this is &quot;maybe&quot;. The FTP protocol does not specify a command to change file permissions on a remote host. However many servers do allow you to run the chmod command via the &quot;SITE&quot; command. This can be done with</p>

<pre>  $ftp-&gt;site('chmod','0775',$file);
</pre> <h3>I have seen scripts call a method message, but cannot find it documented ?</h3>
<p>Net::FTP, like several other packages in libnet, inherits from Net::Cmd, so all the methods described in Net::Cmd are also available on Net::FTP objects.</p> <h3>Why does Net::FTP not implement mput and mget methods</h3>
<p>The quick answer is because they are easy to implement yourself. The long answer is that to write these in such a way that multiple platforms are supported correctly would just require too much code. Below are some examples how you can implement these yourself.</p>
<p>sub mput { <br/> my($ftp,$pattern) = @_; <br/> foreach my $file (glob($pattern)) { <br/> $ftp-&gt;put($file) or warn $ftp-&gt;message; <br/> } }</p>
<p>sub mget { <br/> my($ftp,$pattern) = @_; <br/> foreach my $file ($ftp-&gt;ls($pattern)) { <br/> $ftp-&gt;get($file) or warn $ftp-&gt;message; <br/> } }</p> <h2>Using Net::SMTP</h2> <h3>Why can't the part of an Email address after the @ be used as the hostname ?</h3>
<p>The part of an Email address which follows the @ is not necessarily a hostname, it is a mail domain. To find the name of a host to connect for a mail domain you need to do a DNS MX lookup</p> <h3>Why does Net::SMTP not do DNS MX lookups ?</h3>
<p>Net::SMTP implements the SMTP protocol. The DNS MX lookup is not part of this protocol.</p> <h3>The verify method always returns true ?</h3>
<p>Well it may seem that way, but it does not. The verify method returns true if the command succeeded. If you pass verify an address which the server would normally have to forward to another machine, the command will succeed with something like</p>

<pre>    252 Couldn't verify &lt;someone@there&gt; but will attempt delivery anyway
</pre>
<p>This command will fail only if you pass it an address in a domain the server directly delivers for, and that address does not exist.</p> <h2>Debugging scripts</h2> <h3>How can I debug my scripts that use Net::* modules ?</h3>
<p>Most of the libnet client classes allow options to be passed to the constructor, in most cases one option is called &quot;Debug&quot;. Passing this option with a non-zero value will turn on a protocol trace, which will be sent to STDERR. This trace can be useful to see what commands are being sent to the remote server and what responses are being received back.</p>

<pre>    #!/your/path/to/perl
    use Net::FTP;
    my $ftp = new Net::FTP($host, Debug =&gt; 1);
    $ftp-&gt;login('gbarr','password');
    $ftp-&gt;quit;
</pre>
<p>this script would output something like</p>

<pre> Net::FTP: Net::FTP(2.22)
 Net::FTP:   Exporter
 Net::FTP:   Net::Cmd(2.0801)
 Net::FTP:   IO::Socket::INET
 Net::FTP:     IO::Socket(1.1603)
 Net::FTP:       IO::Handle(1.1504)
 Net::FTP=GLOB(0x8152974)&lt;&lt;&lt; 220 imagine FTP server (Version wu-2.4(5) Tue Jul 29 11:17:18 CDT 1997) ready.
 Net::FTP=GLOB(0x8152974)&gt;&gt;&gt; user gbarr
 Net::FTP=GLOB(0x8152974)&lt;&lt;&lt; 331 Password required for gbarr.
 Net::FTP=GLOB(0x8152974)&gt;&gt;&gt; PASS ....
 Net::FTP=GLOB(0x8152974)&lt;&lt;&lt; 230 User gbarr logged in.  Access restrictions apply.
 Net::FTP=GLOB(0x8152974)&gt;&gt;&gt; QUIT
 Net::FTP=GLOB(0x8152974)&lt;&lt;&lt; 221 Goodbye.
</pre>
<p>The first few lines tell you the modules that Net::FTP uses and their versions, this is useful data to me when a user reports a bug. The last seven lines show the communication with the server. Each line has three parts. The first part is the object itself, this is useful for separating the output if you are using multiple objects. The second part is either &quot;&lt;&lt;&lt;&lt;&quot; to show data coming from the server or &quot;&amp;gt&amp;gt&amp;gt&amp;gt&quot; to show data going to the server. The remainder of the line is the command being sent or response being received.</p> <h2>AUTHOR AND COPYRIGHT</h2>
<p>Copyright (C) 1997-1998 Graham Barr. All rights reserved.</p>
