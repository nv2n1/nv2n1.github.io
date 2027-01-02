---
title: "Net::ManageSieve(3)"
name: "net-managesieve"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-managesieve/"
description: "Net::ManageSieve – ManageSieve Protocol Client"
---

<p>Net::ManageSieve – ManageSieve Protocol Client</p> <h2>SYNOPSIS</h2>
<pre><code>    use Net::ManageSieve;
    # Constructors
    $sieve = Net::ManageSieve-&gt;new('localhost');
    $sieve = Net::ManageSieve-&gt;new('localhost', Timeout =&gt; 60);</code></pre><h2>DESCRIPTION</h2>
<p>This module implements a client interface to the ManageSieve protocol (&lt;http://tools.ietf.org/html/draft-martin-managesieve-09&gt;). This documentation assumes that you are familiar with the concepts of the protocol.</p>
<p>A new Net::ManageSieve object must be created with the <i>new</i> method. Once this has been done, all ManageSieve commands are accessed through this object.</p>
<p><i>Note</i>: ManageSieve allows one to manipulate scripts on a host running a ManageSieve service, this module does not perform, validate or something like that Sieve scipts themselves.</p>
<p>This module works in taint mode.</p> <h2>EXAMPLES</h2>
<p>This example prints the capabilities of the server known as mailhost:</p>

<pre>    #!/usr/local/bin/perl -w
    use Net::ManageSieve;
    $sieve = Net::ManageSieve-&gt;new('mailhost');
    print &quot;$k=$v\n&quot; while ($k, $v) = each %{ $sieve-&gt;capabilities };
    $sieve-&gt;logout;
</pre>
<p>This example lists all storred scripts on the server and requires TLS:</p>

<pre>    #!/usr/local/bin/perl -w
    use Net::ManageSieve;
    my $sieve = Net::ManageSieve-&gt;new('mailhost', tls =&gt; 'require')
      or die &quot;$@\n&quot;;
    print &quot;Cipher: &quot;, $sieve-&gt;get_cipher(), &quot;\n&quot;;
    $sieve-&gt;login('user', 'password')
      or die &quot;Login: &quot;.$sieve-&gt;error().&quot;\n&quot;;
    my $scripts = $sieve-&gt;listscripts
      or die &quot;List: &quot;.$sieve-&gt;error().&quot;\n&quot;;
    my $activeScript = pop(@$scripts);
        print &quot;$_\n&quot; for sort @$scripts;
    print $activeScript
      ? 'active script: ' . $activeScript
      : 'no script active'
     , &quot;\n&quot;;
    $sieve-&gt;logout;
</pre> <h2>ERROR HANDLING</h2>
<p>By default all functions return &quot;undef&quot; on failure and set an error description into $@, which can be retrieved with the method &quot;error()&quot; as well.</p>
<p>The constructor accepts the setting &quot;on_fail&quot;, which alters this behaviour by changing the step to assign $@: If its value is:</p>
<dl> 
<dt>&quot;warn&quot;</dt> 
<dd>the program carps the error description. <p>If &quot;debug&quot; is enabled, too, the description is printed twice.</p> </dd> 
<dt>&quot;die&quot;</dt> 
<dd>the program croaks.</dd> 
<dt>is a CODE ref</dt> 
<dd>this subroutine is called with the arguments:  <pre> &amp;code_ref ( $object, $error_message )
    </pre> <p>The return value controls, whether or not the error message will be assigned to $@. Private functions may just signal that an error occurred, but keep $@ unchanged. In this case $@ remains unchanged, if code_ref returns true.</p> <p><i>Note</i>: Even if the code ref returns false, $@ might bi clobberred by called modules. This is especially true in the &quot;new()&quot; constructor.</p> </dd> 
<dt>otherwise</dt> 
<dd>the default behaviour is retained by setting $@.</dd>
</dl> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>new ( [ HOST ] [, OPTIONS ] )</dt> 
<dd>This is the constructor for a new Net::ManageSieve object. &quot;HOST&quot; is the name of the remote host to which an ManageSieve connection is required. <p>&quot;HOST&quot; is optional. If &quot;HOST&quot; is not given then it may instead be passed as the &quot;Host&quot; option described below. If neither is given then &quot;localhost&quot; will be used.</p> <p>&quot;OPTIONS&quot; are passed in a hash like fashion, using key and value pairs. Possible options are:</p> <p><b>Host</b> - ManageSieve host to connect to. It may be a single scalar, as defined for the &quot;PeerAddr&quot; option in IO::Socket::INET, or a reference to an array with hosts to try in turn. The &quot;host&quot; method will return the value which was used to connect to the host.</p> <p><b>LocalAddr</b> and <b>LocalPort</b> - These parameters are passed directly to IO::Socket to allow binding the socket to a local port.</p> <p><b>Timeout</b> - Maximum time, in seconds, to wait for a response from the ManageSieve server (default: 120)</p> <p><b>Port</b> - Select a port on the remote host to connect to (default is 2000)</p> <p><b>Debug</b> or <b>debug</b> - enable debugging if true (default OFF)</p> <p><i>Note</i>: All of the above options are passed through to IO::Socket::INET.</p> <p><b>tls</b> - issue STARTTLS right after connect. If <b>tls</b> is a HASH ref, the mode is in member &quot;mode&quot;, otherwise &quot;tls&quot; itself is the mode and an empty SSL option HASH is passed to <b>starttls()</b>. The &quot;mode&quot; may be one of &quot;require&quot; to fail, if TLS negotiation fails, or &quot;auto&quot;, &quot;on&quot; or &quot;yes&quot;, if TLS is to attempt, but a failure is ignored. (Aliases: <b>TLS</b>, <b>Tls</b>)</p> <p><b>on_fail</b> - Changes the error handling of all functions that would otherwise return undef and set $@. See section ERROR HANDLING (Aliases: <b>On_fail</b>)</p> <p>Example:</p>  <pre>    $sieve = Net::ManageSieve-&gt;new('mailhost',
                           Timeout =&gt; 30,
        );
    </pre> <p>use the first host one can connect to successfully &quot;mailhost&quot; on port 2000, the default port, then &quot;localhost&quot; on port 2008.</p>  <pre>    $sieve = Net::ManageSieve-&gt;new(Host =&gt; [ 'mailhost', 'localhost:2008' ],
                           Timeout =&gt; 30,
                           tls =&gt; {
                                mode =&gt; require,
                                SSL_ca_path =&gt; '/usr/ssl/cert',
                           }
        );
    </pre> </dd>
</dl> <h2>METHODS</h2>
<p>Unless otherwise stated all methods return either a <i>true</i> or <i>false</i> value, with <i>true</i> meaning that the operation was a success. When a method states that it returns a value, failure will be returned as <i>undef</i> or an empty list. The error is specified in $@ and can be returned with the &quot;error&quot; method. Please see section ERROR HANDLING for an alternative error handling scheme.</p>
<dl> 
<dt>close ()</dt> 
<dd>Closes the connection to the server. Any already cached data is kept active, though, there should be no pending data, if an user calls this function.</dd> 
<dt>starttls ( %SSL_opts )</dt> 
<dd>Initiates a TLS session, may be used only before any authentication. <p>The &quot;SSL_opts&quot; is a HASH containing any options you can pass to IO::Socket::SSL-&gt;<b>new()</b>. No one is passed by default.</p> <p>In order to detect in the later run, if the connection is encrypted, use the &quot;encrypted()&quot; function.</p> <p>Return: $self or &quot;undef&quot; on failure - the socket is still functioning, but is not encrypted.</p> </dd> 
<dt>encrypted ()</dt> 
<dd>Returns &quot;undef&quot;, if the connection is not encrypted, otherwise &quot;true&quot;.</dd> 
<dt>get_cipher (), dump_peer_certificate (), peer_certificate ($field)</dt> 
<dd>Returns &quot;undef&quot;, if the connection is not encrypted, otherwise the functions directly calls the equally named function of IO::Socket::SSL.</dd> 
<dt>auth (USER [, PASSWORD [, AUTHNAME ] ])</dt> 
<dd>Authentificates as &quot;USER&quot;. <p>If the module Authen::SASL is available, this module is tried first. In this case, the &quot;USER&quot; parameter may be a &quot;Authen::SASL&quot; object, that is not furtherly modified. If &quot;USER&quot; is no &quot;Authen::SASL&quot; object, &quot;USER&quot; is passed as &quot;user&quot;, &quot;PASSWORD&quot; as &quot;pass&quot; and &quot;AUTHNAME&quot; as &quot;authname&quot; to &quot;Authen::SASL-&gt;new()&quot;. If &quot;AUTHNAME&quot; is undefined, &quot;USER&quot; is passed as &quot;authname&quot;. This way you can authentificate against Cyrus: &quot;auth('cyrus', $password, $username)&quot;.</p> <p>If Authen::SASL is <i>not</i> available or the initialization of it fails, this function attempts to authentificate via the &quot;PLAIN&quot; method.</p> <p>Aliases: &quot;login&quot;, &quot;authentificate&quot;.</p> </dd> 
<dt>logout ()</dt> 
<dd>Sends the &quot;LOGOUT&quot; command to the server and closes the connection to the server. <p>Aliases: &quot;quit&quot;, &quot;bye&quot;.</p> </dd> 
<dt>host ()</dt> 
<dd>Returns the remote host of the connection.</dd> 
<dt>capabilities ([reget])</dt> 
<dd>Returns the capabilities as HASH ref, e.g.:  <pre>        {
          'starttls' =&gt; 1,
          'sasl' =&gt; 'PLAIN LOGIN',
          'implementation' =&gt; 'dovecot',
          'sieve' =&gt; 'fileinto reject envelope vacation imapflags notify subaddress relational comparator-i;ascii-numeric regex'
        };
    </pre> <p>If the argument &quot;bool&quot; is specified and is boolean &quot;TRUE&quot;, the capabilities are reaquired from the server using the <i>CAPABILITY</i> command. Note: The initial capabilities may be different from the set acquired later.</p> </dd> 
<dt>havespace (NAME, SIZE)</dt> 
<dd>Return whether or not a script with the specified size (and name) might fit into the space of the user on the server. <p>Due to various reasons, the result of this function is not very reliable, because in the meantime lots of changes may take place on the server.</p> </dd> 
<dt>putscript (NAME, SCRIPT)</dt> 
<dd>Stores the &quot;SCRIPT&quot; as name &quot;NAME&quot; on the server, the script is <i>not</i> activated by default. &quot;SCRIPT&quot; is a scalar in UTF-8. <p>The script must not be empty.</p> </dd> 
<dt>listscripts ()</dt> 
<dd>returns an ARRAY ref of the names of the scripts. <p>The last entry in the list, specifies the active script, it is an empty string &quot;&quot;, if there is none.</p> <p>e.g.:</p>  <pre>        [       &quot;script1&quot;,
                &quot;script2&quot;,
                &quot;script1&quot;
        ]
    </pre> <p>means that &quot;script1&quot; is active currently.</p> </dd> 
<dt>setactive (NAME)</dt> 
<dd>Activates the script named &quot;NAME&quot;.</dd> 
<dt>getscript (NAME)</dt> 
<dd>Returns the named script. The contents is in perl-internal UTF8.</dd> 
<dt>deletescript (NAME)</dt> 
<dd>Deletes the script named &quot;NAME&quot;.</dd> 
<dt>error ()</dt> 
<dd>Returns the locally cached error information in the form:  <pre> error description respn=last server response
    </pre> </dd> 
<dt>debug ( [state] )</dt> 
<dd>Returns the current state of debugging. <p>If &quot;state&quot; is given, the boolean value enables or disables debugging.</p> </dd> 
<dt>&quot;str2utf8([encoding,] string)&quot;</dt> 
<dd>Encodes the string into internal UTF8. <p>If encoding is specified, it is tried first; then &quot;utf-8-strict&quot;, and, if all fails, &quot;Latin1&quot;, which is not fail.</p> </dd>
</dl> <h2>BUGS</h2>
<p>The modules tries hard to pass valid UTF8 data to the server and transforms the results into perl internal UTF8. If latter fails, the transmitted octets are decoded using Latin1.</p>
<p>Script names, user names and passwords are not checked or &quot;SASLprep&quot;'ed (RFC 4013/3454). Script names with &quot;[\0\r\n]&quot; are rejected.</p>
<p>We accept non-synchronizing literals &quot;{num+}&quot; from the server.</p> <h2>SEE ALSO</h2>
<p>&lt;http://tools.ietf.org/html/draft-martin-managesieve-09&gt;</p> <h2>AUTHOR</h2>
<p>Steffen Kaiser This module heavily bases on Net::SMTP and Net::Cmd.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2008-2010 Steffen Kaiser. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
