---

title: "libnetcfg(1)"
name: "libnetcfg"
section: "1"
letter: "l"
url: "/docs/linux/man/1-libnetcfg/"
description: "libnetcfg – configure libnet"
---

<p>libnetcfg – configure libnet</p> <h2>DESCRIPTION</h2>
<p>The libnetcfg utility can be used to configure the libnet. Starting from perl 5.8 libnet is part of the standard Perl distribution, but the libnetcfg can be used for any libnet installation.</p> <h2>USAGE</h2>
<p>Without arguments libnetcfg displays the current configuration.</p>

<pre>    $ libnetcfg
    # old config ./libnet.cfg
    daytime_hosts        ntp1.none.such
    ftp_int_passive      0
    ftp_testhost         ftp.funet.fi
    inet_domain          none.such
    nntp_hosts           nntp.none.such
    ph_hosts             
    pop3_hosts           pop.none.such
    smtp_hosts           smtp.none.such
    snpp_hosts           
    test_exist           1
    test_hosts           1
    time_hosts           ntp.none.such
    # libnetcfg -h for help
    $
</pre>
<p>It tells where the old configuration file was found (if found).</p>
<p>The &quot;-h&quot; option will show a usage message.</p>
<p>To change the configuration you will need to use either the &quot;-c&quot; or the &quot;-d&quot; options.</p>
<p>The default name of the old configuration file is by default &quot;libnet.cfg&quot;, unless otherwise specified using the -i option, &quot;-i oldfile&quot;, and it is searched first from the current directory, and then from your module path.</p>
<p>The default name of the new configuration file is &quot;libnet.cfg&quot;, and by default it is written to the current directory, unless otherwise specified using the -o option, &quot;-o newfile&quot;.</p> <h2>SEE ALSO</h2>
<p>Net::Config, libnetFAQ</p> <h2>AUTHORS</h2>
<p>Graham Barr, the original Configure script of libnet.</p>
<p>Jarkko Hietaniemi, conversion into libnetcfg for inclusion into Perl 5.8.</p>
