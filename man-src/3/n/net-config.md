---
title: "Net::Config(3)"
name: "net-config"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-config/"
description: "Net::Config – Local configuration data for libnet"
---

<p>Net::Config – Local configuration data for libnet</p> <h2>SYNOPSIS</h2>
<pre><code>    use Net::Config qw(%NetConfig);</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Net::Config&quot; holds configuration data for the modules in the libnet distribution. During installation you will be asked for these values.</p>
<p>The configuration data is held globally in &quot;/etc/perl/Net/libnet.cfg&quot;, but a user may override any of these values by providing their own. This can be done by having a &quot;.libnetrc&quot; file in their home directory. This file should return a reference to a HASH containing the keys described below. For example</p>

<pre>    # .libnetrc
    {
        nntp_hosts =&gt; [ &quot;my_preferred_host&quot; ],
        ph_hosts   =&gt; [ &quot;my_ph_server&quot; ],
    }
    __END__
</pre> <h3>Class Methods</h3>
<p>&quot;Net::Config&quot; defines the following methods. They are methods as they are invoked as class methods. This is because &quot;Net::Config&quot; inherits from &quot;Net::LocalCfg&quot; so you can override these methods if you want.</p>
<dl> 
<dt>requires_firewall($host)</dt> 
<dd>Attempts to determine if a given host is outside your firewall. Possible return values are.  <pre>  -1  Cannot lookup hostname
   0  Host is inside firewall (or there is no ftp_firewall entry)
   1  Host is outside the firewall
    </pre> <p>This is done by using hostname lookup and the &quot;local_netmask&quot; entry in the configuration data.</p> </dd>
</dl> <h3>NetConfig Values</h3>
<dl> 
<dt>nntp_hosts</dt> 
 
<dt>snpp_hosts</dt> 
 
<dt>pop3_hosts</dt> 
 
<dt>smtp_hosts</dt> 
 
<dt>ph_hosts</dt> 
 
<dt>daytime_hosts</dt> 
 
<dt>time_hosts</dt> 
<dd>Each is a reference to an array of hostnames (in order of preference), which should be used for the given protocol</dd> 
<dt>inet_domain</dt> 
<dd>Your internet domain name</dd> 
<dt>ftp_firewall</dt> 
<dd>If you have an FTP proxy firewall (<b>NOT</b> an HTTP or SOCKS firewall) then this value should be set to the firewall hostname. If your firewall does not listen to port 21, then this value should be set to &quot;hostname:port&quot; (eg &quot;hostname:99&quot;)</dd> 
<dt>ftp_firewall_type</dt> 
<dd>There are many different ftp firewall products available. But unfortunately there is no standard for how to traverse a firewall. The list below shows the sequence of commands that Net::FTP will use  <pre>  user        Username for remote host
  pass        Password for remote host
  fwuser      Username for firewall
  fwpass      Password for firewall
  remote.host The hostname of the remote ftp server
    </pre> </dd>
</dl> <dl> 
<dt>0</dt> 
<dd>There is no firewall</dd> 
<dt>1</dt> 
<dd> <pre>     USER user@remote.host
     PASS pass
    </pre> </dd> 
<dt>2</dt> 
<dd> <pre>     USER fwuser
     PASS fwpass
     USER user@remote.host
     PASS pass
    </pre> </dd> 
<dt>3</dt> 
<dd> <pre>     USER fwuser
     PASS fwpass
     SITE remote.site
     USER user
     PASS pass
    </pre> </dd> 
<dt>4</dt> 
<dd> <pre>     USER fwuser
     PASS fwpass
     OPEN remote.site
     USER user
     PASS pass
    </pre> </dd> 
<dt>5</dt> 
<dd> <pre>     USER user@fwuser@remote.site
     PASS pass@fwpass
    </pre> </dd> 
<dt>6</dt> 
<dd> <pre>     USER fwuser@remote.site
     PASS fwpass
     USER user
     PASS pass
    </pre> </dd> 
<dt>7</dt> 
<dd> <pre>     USER user@remote.host
     PASS pass
     AUTH fwuser
     RESP fwpass
    </pre> </dd>
</dl> 
<dl> 
<dt>ftp_ext_passive</dt> 
 
<dt>ftp_int_passive</dt> 
<dd>FTP servers can work in passive or active mode. Active mode is when you want to transfer data you have to tell the server the address and port to connect to. Passive mode is when the server provide the address and port and you establish the connection. <p>With some firewalls active mode does not work as the server cannot connect to your machine (because you are behind a firewall) and the firewall does not re-write the command. In this case you should set &quot;ftp_ext_passive&quot; to a <i>true</i> value.</p> <p>Some servers are configured to only work in passive mode. If you have one of these you can force &quot;Net::FTP&quot; to always transfer in passive mode; when not going via a firewall, by setting &quot;ftp_int_passive&quot; to a <i>true</i> value.</p> </dd> 
<dt>local_netmask</dt> 
<dd>A reference to a list of netmask strings in the form &quot;134.99.4.0/24&quot;. These are used by the &quot;requires_firewall&quot; function to determine if a given host is inside or outside your firewall.</dd>
</dl>
<p>The following entries are used during installation &amp; testing on the libnet package</p>
<dl> 
<dt>test_hosts</dt> 
<dd>If true then &quot;make test&quot; may attempt to connect to hosts given in the configuration.</dd> 
<dt>test_exists</dt> 
<dd>If true then &quot;Configure&quot; will check each hostname given that it exists</dd>
</dl> <h2>EXPORTS</h2>
<p>The following symbols are, or can be, exported by this module:</p>
<dl> 
<dt>Default Exports</dt> 
<dd>%NetConfig.</dd> 
<dt>Optional Exports</dt> 
<dd><i>None</i>.</dd> 
<dt>Export Tags</dt> 
<dd><i>None</i>.</dd>
</dl> <h2>KNOWN BUGS</h2>
<p><i>None</i>.</p> <h2>AUTHOR</h2>
<p>Graham Barr &lt;gbarr@pobox.com &lt;mailto:gbarr@pobox.com&gt;&gt;.</p>
<p>Steve Hay &lt;shay@cpan.org &lt;mailto:shay@cpan.org&gt;&gt; is now maintaining libnet as of version 1.22_02.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2000 Graham Barr. All rights reserved.</p>
<p>Copyright (C) 2013-2014, 2016, 2020 Steve Hay. All rights reserved.</p> <h2>LICENCE</h2>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself, i.e. under the terms of either the GNU General Public License or the Artistic License, as specified in the <i>LICENCE</i> file.</p> <h2>VERSION</h2>
<p>Version 3.15</p> <h2>DATE</h2>
<p>20 March 2023</p> <h2>HISTORY</h2>
<p>See the <i>Changes</i> file.</p>
