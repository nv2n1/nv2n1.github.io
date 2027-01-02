---
title: "Net::EPP::Simple(3)"
name: "net-epp-simple"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-epp-simple/"
description: "Net::EPP::Simple – a simple EPP client interface for the most common jobs."
---

<p>Net::EPP::Simple – a simple EPP client interface for the most common jobs.</p> <h2>SYNOPSIS</h2>
<pre><code>    #!/usr/bin/perl
    use Net::EPP::Simple;
    use strict;
    my $epp = Net::EPP::Simple-&gt;new(
        host =&gt; 'epp.nic.tld',
        user =&gt; 'my-id',
        pass =&gt; 'my-password',
    );
    my $domain = 'example.tld';
    if ($epp-&gt;check_domain($domain) == 1) {
        print "Domain is available\n" ;
    } else {
        my $info = $epp-&gt;domain_info($domain);
        printf("Domain was registered on %s by %s\n", $info-&gt;{crDate}, $info-&gt;{crID});
    }</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a high level interface to EPP. It hides all the boilerplate of connecting, logging in, building request frames and parsing response frames behind a simple, Perlish interface.</p>
<p>It is based on the Net::EPP::Client module and uses Net::EPP::Frame to build request frames.</p> <h2>CONSTRUCTOR</h2>
<pre>    my $epp = Net::EPP::Simple-&gt;new(%PARAMS);
</pre>
<p>The constructor accepts the following arguments:</p>
<ul> <li>&quot;host&quot; identifies the EPP server to connect to.</li> <li>&quot;port&quot; specifies the port, which defaults to 700.</li> <li>&quot;user&quot; and &quot;pass&quot; parameters specify authentication information.</li> <li>&quot;newPW&quot; specifies a new password that is set during login.</li> <li>The &quot;login_security&quot; parameter can be used to force the use of the Login Security Extension (see RFC 8807 &lt;https://www.rfc-editor.org/rfc/rfc8807.html&gt;). &quot;Net::EPP::Simple&quot; will automatically use this extension if the server supports it, but clients may wish to force this behaviour to prevent downgrade attacks.</li> <li>The &quot;appname&quot; parameter can be used to specify the value of the &quot;&lt;app&gt;&quot; element in the Login Security extension (if used). Unless specified, the name and current version of &quot;Net::EPP::Simple&quot; will be used.</li> <li>The &quot;timeout&quot; parameter controls how long the client waits for a response from the server before returning an error.</li> <li>if &quot;debug&quot; is set, &quot;Net::EPP::Simple&quot; will output verbose debugging information on &quot;STDERR&quot;, including all frames sent to and received from the server.</li> <li>&quot;reconnect&quot; can be used to disable automatic reconnection (it is enabled by default). Before sending a frame to the server, &quot;Net::EPP::Simple&quot; will send a &quot;&lt;hello&gt;&quot; to check that the connection is up, if not, it will try to reconnect, aborting after the <i>n</i>th time, where <i>n</i> is the value of &quot;reconnect&quot; (the default is 3).</li> <li>&quot;login&quot; can be used to disable automatic logins. If you set it to 0, you can manually log in using the &quot;$epp-&gt;_login()&quot; method.</li> <li>&quot;objects&quot; is a reference to an array of the EPP object namespace URIs that the client requires.</li> <li>&quot;stdobj&quot; is a flag saying the client only requires the standard EPP &quot;contact-1.0&quot;, &quot;domain-1.0&quot;, and &quot;host-1.0&quot; namespaces.</li> <li>If neither &quot;objects&quot; nor &quot;stdobj&quot; is specified then the client will echo the server's object namespace list.</li> <li>&quot;extensions&quot; is a reference to an array of the EPP extension namespace URIs that the client requires.</li> <li>&quot;stdext&quot; is a flag saying the client only requires the standard EPP &quot;secDNS-1.1&quot; DNSSEC extension namespace.</li> <li>If neither &quot;extensions&quot; nor &quot;stdext&quot; is specified then the client will echo the server's extension namespace list.</li> <li>The &quot;lang&quot; parameter can be used to specify the language. The default is &quot;&quot;en&quot;&quot;.</li>
</ul>
<p>The constructor will establish a connection to the server and retrieve the greeting (which is available via &quot;$epp-&gt;greeting&quot;) and then send a &quot;&lt;login&gt;&quot; request.</p>
<p>If the login fails, the constructor will return &quot;undef&quot; and set $Net::EPP::Simple::Error and $Net::EPP::Simple::Code.</p> <h3>CLIENT AND SERVER SSL OPTIONS</h3>
<p>RFC 5730 requires that all EPP instances must be protected using &quot;mutual, strong client-server authentication&quot;. In practice, this means that both client and server must present an SSL certificate, and that they must both verify the certificate of their peer.</p>
<p><i>SERVER CERTIFICATE VERIFICATION</i></p>
<p>&quot;Net::EPP::Simple&quot; will verify the certificate presented by a server if the &quot;verify&quot;, and either &quot;ca_file&quot; or &quot;ca_path&quot; are passed to the constructor:</p>

<pre>    my $epp = Net::EPP::Simple-&gt;new(
        host    =&gt; 'epp.nic.tld',
        user    =&gt; 'my-id',
        pass    =&gt; 'my-password',
        verify  =&gt; 1,
        ca_file =&gt; '/etc/pki/tls/certs/ca-bundle.crt',
        ca_path =&gt; '/etc/pki/tls/certs',
    );
</pre>
<p>&quot;Net::EPP::Simple&quot; will fail to connect to the server if the certificate is not valid.</p>
<p>You can disable SSL certificate verification by omitting the &quot;verify&quot; argument or setting it to &quot;undef&quot;. This is strongly discouraged, particularly in production environments.</p>
<p>You may wish to use Mozilla::CA to provide a value for the &quot;ca_file&quot; parameter.</p>
<p><i>SSL CIPHER SELECTION</i></p>
<p>You can restrict the ciphers that you will use to connect to the server by passing a &quot;ciphers&quot; parameter to the constructor. This is a colon- separated list of cipher names and aliases. See &lt;http://www.openssl.org/docs/apps/ciphers.html#CIPHER_STRINGS&gt; for further details. As an example, the following cipher list is suggested for clients who wish to ensure high-security connections to servers:</p>

<pre> HIGH:!ADH:!MEDIUM:!LOW:!SSLv2:!EXP
</pre>
<p><i>CLIENT CERTIFICATES</i></p>
<p>If you are connecting to an EPP server which requires a client certificate, you can configure &quot;Net::EPP::Simple&quot; to use one as follows:</p>

<pre>    my $epp = Net::EPP::Simple-&gt;new(
        host        =&gt; 'epp.nic.tld',
        user        =&gt; 'my-id',
        pass        =&gt; 'my-password',
        key         =&gt; '/path/to/my.key',
        cert        =&gt; '/path/to/my.crt',
        passphrase  =&gt; 'foobar123',
    );
</pre>
<p>&quot;key&quot; is the filename of the private key, &quot;cert&quot; is the filename of the certificate. If the private key is encrypted, the &quot;passphrase&quot; parameter will be used to decrypt it.</p> <h2>AVAILABILITY CHECKS</h2>
<p>You can do a simple &quot;&lt;check&gt;&quot; request for an object like so:</p>

<pre>    my $result = $epp-&gt;check_domain($domain);
    my $result = $epp-&gt;check_host($host);
    my $result = $epp-&gt;check_contact($contact);
</pre>
<p>Each of these methods has the same profile. They will return one of the following:</p>
<ul> <li>&quot;undef&quot; in the case of an error (check $Net::EPP::Simple::Error and $Net::EPP::Simple::Code).</li> <li>0 if the object is already provisioned.</li> <li>1 if the object is available.</li>
</ul> <h2>RETRIEVING OBJECT INFORMATION</h2> <h3>DOMAIN OBJECTS</h3>
<pre>    my $info = $epp-&gt;domain_info($domain, $authInfo, $follow);
</pre>
<p>This method constructs an &quot;&lt;info&gt;&quot; frame and sends it to the server, then parses the response into a simple hash ref. If there is an error, this method will return &quot;undef&quot;, and you can then check $Net::EPP::Simple::Error and $Net::EPP::Simple::Code.</p>
<p>If $authInfo is defined, it will be sent to the server as per RFC 5731, Section 3.1.2.</p>
<p>If the $follow parameter is true, then &quot;Net::EPP::Simple&quot; will also retrieve the relevant host and contact details for a domain: instead of returning an object name or ID for the domain's registrant, contact associations, DNS servers or subordinate hosts, the values will be replaced with the return value from the appropriate host_info() or contact_info() command (unless there was an error, in which case the original object ID will be used instead).</p> <h3>HOST OBJECTS</h3>
<pre>    my $info = $epp-&gt;host_info($host);
</pre>
<p>This method constructs an &quot;&lt;info&gt;&quot; frame and sends it to the server, then parses the response into a simple hash ref. If there is an error, this method will return &quot;undef&quot;, and you can then check $Net::EPP::Simple::Error and $Net::EPP::Simple::Code.</p> <h3>CONTACT OBJECTS</h3>
<pre>    my $info = $epp-&gt;contact_info($contact, $authInfo, $roid);
</pre>
<p>This method constructs an &quot;&lt;info&gt;&quot; frame and sends it to the server, then parses the response into a simple hash ref. If there is an error, this method will return &quot;undef&quot;, and you can then check $Net::EPP::Simple::Error and $Net::EPP::Simple::Code.</p>
<p>If $authInfo is defined, it will be sent to the server as per RFC RFC 5733, Section 3.1.2.</p>
<p>If the $roid parameter to host_info() is set, then the &quot;roid&quot; attribute will be set on the &quot;&lt;authInfo&gt;&quot; element.</p> <h3>DOMAIN INFORMATION</h3>
<p>The hash ref returned by domain_info() will usually look something like this:</p>

<pre>    {
        'contacts' =&gt; {
            'admin' =&gt; 'contact-id' 'tech' =&gt; 'contact-id' 'billing' =&gt; 'contact-id'
        },
        'registrant' =&gt; 'contact-id',
        'clID'       =&gt; 'registrar-id',
        'roid'       =&gt; 'tld-12345',
        'status'     =&gt; ['ok'],
        'authInfo'   =&gt; 'abc-12345',
        'name'       =&gt; 'example.tld',
        'trDate'     =&gt; '2011-01-18T11:08:03.0Z',
        'ns'         =&gt; ['ns0.example.com', 'ns1.example.com',],
        'crDate'     =&gt; '2011-02-16T12:06:31.0Z',
        'exDate'     =&gt; '2011-02-16T12:06:31.0Z',
        'crID'       =&gt; 'registrar-id',
        'upDate'     =&gt; '2011-08-29T04:02:12.0Z',
        hosts        =&gt; ['ns0.example.tld', 'ns1.example.tld',],
    }
</pre>
<p>Members of the &quot;contacts&quot; hash ref may be strings or, if there are multiple associations of the same type, an anonymous array of strings. If the server uses the Host Attribute model instead of the Host Object model, then the &quot;ns&quot; member will look like this:</p>

<pre>    [
        {
            name  =&gt; 'ns0.example.com',
            addrs =&gt; [
                version =&gt; 'v4',
                addr    =&gt; '10.0.0.1',
            ],
        },
        {
            name  =&gt; 'ns1.example.com',
            addrs =&gt; [
                version =&gt; 'v4',
                addr    =&gt; '10.0.0.2',
            ],
        },
    ]
</pre>
<p>Note that there may be multiple members in the &quot;addrs&quot; section and that the &quot;version&quot; attribute is optional.</p> <h3>HOST INFORMATION</h3>
<p>The hash ref returned by host_info() will usually look something like this:</p>

<pre>    {
        'crDate' =&gt; '2011-09-17T15:38:56.0Z',
        'clID'   =&gt; 'registrar-id',
        'crID'   =&gt; 'registrar-id',
        'roid'   =&gt; 'tld-12345',
        'status' =&gt; ['linked', 'serverDeleteProhibited',],
        'name'   =&gt; 'ns0.example.tld',
        'addrs'  =&gt; [
            {
                'version' =&gt; 'v4',
                'addr'    =&gt; '10.0.0.1'
            }
        ]
    }
</pre>
<p>Note that hosts may have multiple addresses, and that &quot;version&quot; is optional.</p> <h3>CONTACT INFORMATION</h3>
<p>The hash ref returned by contact_info() will usually look something like this:</p>

<pre>    {
        'id'         =&gt; 'contact-id',
        'postalInfo' =&gt; {
            'int' =&gt; {
                'name' =&gt; 'John Doe',
                'org'  =&gt; 'Example Inc.',
                'addr' =&gt; {
                    'street' =&gt; ['123 Example Dr.', 'Suite 100'],
                    'city'   =&gt; 'Dulles',
                    'sp'     =&gt; 'VA',
                    'pc'     =&gt; '20116-6503',
                    'cc'     =&gt; 'US',
                }}
        },
        'clID'   =&gt; 'registrar-id',
        'roid'   =&gt; 'CNIC-HA321983',
        'status' =&gt; ['linked', 'serverDeleteProhibited'],
        'voice'  =&gt; '+1.7035555555x1234',
        'fax'    =&gt; '+1.7035555556',
        'email'  =&gt; 'jdoe@example.com',
        'crDate' =&gt; '2011-09-23T03:51:29.0Z',
        'upDate' =&gt; '1999-11-30T00:00:00.0Z'
    }
</pre>
<p>There may be up to two members of the &quot;postalInfo&quot; hash, corresponding to the &quot;int&quot; and &quot;loc&quot; internationalised and localised types.</p> <h2>OBJECT TRANSFERS</h2>
<p>The EPP &quot;&lt;transfer&gt;&quot; command suppots five different operations: query, request, cancel, approve, and reject. &quot;Net::EPP::Simple&quot; makes these available using the following methods:</p>

<pre>    # For domain objects:
    $epp-&gt;domain_transfer_query($domain);
    $epp-&gt;domain_transfer_cancel($domain);
    $epp-&gt;domain_transfer_request($domain, $authInfo, $period);
    $epp-&gt;domain_transfer_approve($domain);
    $epp-&gt;domain_transfer_reject($domain);
    # For contact objects:
    $epp-&gt;contact_transfer_query($contact);
    $epp-&gt;contact_transfer_cancel($contact);
    $epp-&gt;contact_transfer_request($contact, $authInfo);
    $epp-&gt;contact_transfer_approve($contact);
    $epp-&gt;contact_transfer_reject($contact);
</pre>
<p>Most of these methods will just set the value of $Net::EPP::Simple::Code and return either true or false. However, the domain_transfer_request(), domain_transfer_query(), contact_transfer_request() and contact_transfer_query() methods will return a hash ref that looks like this:</p>

<pre>    {
        'name'     =&gt; 'example.tld',
        'reID'     =&gt; 'losing-registrar',
        'acDate'   =&gt; '2011-12-04T12:24:53.0Z',
        'acID'     =&gt; 'gaining-registrar',
        'reDate'   =&gt; '2011-11-29T12:24:53.0Z',
        'trStatus' =&gt; 'pending'
    }
</pre> <h2>CREATING OBJECTS</h2>
<p>The following methods can be used to create a new object at the server:</p>

<pre>    $epp-&gt;create_domain($domain);
    $epp-&gt;create_host($host);
    $epp-&gt;create_contact($contact);
</pre>
<p>The argument for these methods is a hash ref of the same format as that returned by the info methods above. As a result, cloning an existing object is as simple as the following:</p>

<pre>    my $info = $epp-&gt;contact_info($contact);
    # set a new contact ID to avoid clashing with the existing object
    $info-&gt;{id} = $new_contact;
    # randomize authInfo:
    $info-&gt;{authInfo} = $random_string;
    $epp-&gt;create_contact($info);
</pre>
<p>&quot;Net::EPP::Simple&quot; will ignore object properties that it does not recognise, and those properties (such as server-managed status codes) that clients are not permitted to set.</p> <h3>CREATING NEW DOMAINS</h3>
<p>When creating a new domain object, you may also specify a &quot;period&quot; key, like so:</p>

<pre>    $epp-&gt;create_domain({
        'name'       =&gt; 'example.tld',
        'period'     =&gt; 2,
        'registrant' =&gt; 'contact-id',
        'contacts'   =&gt; {
            'tech'    =&gt; 'contact-id',
            'admin'   =&gt; 'contact-id',
            'billing' =&gt; 'contact-id',
        },
        'status' =&gt; ['clientTransferProhibited',],
        'ns'     =&gt; {'ns0.example.com', 'ns1.example.com',},
        # this will be ignored if the server does not support the TTL extension
        'ttl'    =&gt; {'NS' =&gt; 3600, 'DS' =&gt; 60},
    });
</pre>
<p>The &quot;period&quot; key is assumed to be in years rather than months. &quot;Net::EPP::Simple&quot; assumes the registry uses the host object model rather than the host attribute model.</p> <h3>CREATING HOSTS</h3>
<pre>    $epp-&gt;create_host({
        name  =&gt; 'ns1.example.tld',
        addrs =&gt; [
            {ip =&gt; '192.0.2.1', version =&gt; 'v4'},
            {ip =&gt; '192.0.2.2',  version =&gt; 'v4'},
        ],
        # this will be ignored if the server does not support the TTL extension
        'ttl' =&gt; {
            'A'    =&gt; 3600,
            'AAAA' =&gt; 900,
        }
    });
</pre> <h2>UPDATING OBJECTS</h2>
<p>The following methods can be used to update an object at the server:</p>

<pre>    $epp-&gt;update_domain($domain);
    $epp-&gt;update_host($host);
    $epp-&gt;update_contact($contact);
</pre>
<p>Each of these methods has the same profile. They will return one of the following:</p>
<ul> <li>undef in the case of an error (check $Net::EPP::Simple::Error and $Net::EPP::Simple::Code).</li> <li>1 if the update request was accepted.</li>
</ul>
<p>You may wish to check the value of $Net::EPP::Simple::Code to determine whether the response code was 1000 (OK) or 1001 (action pending).</p> <h3>UPDATING DOMAINS</h3>
<p>Use update_domain($info) method to update a domain name.</p>
<p>The $info argument should look like this:</p>

<pre>    {
        name =&gt; $domain,
        chg  =&gt; {
            registrant =&gt; $new_registrant_id,
            authInfo   =&gt; $new_domain_password,
            # this will be ignored if the server does not support the TTL extension
            ttl        =&gt; {'NS' =&gt; 3600, 'DS' =&gt; 60},
        },
        add =&gt; {
            ns       =&gt; [qw/ns1.example.com ns2.example.com/],
            contacts =&gt; {
                tech    =&gt; 'contact-id',
                billing =&gt; 'contact-id',
                admin   =&gt; 'contact-id',
            },
            # Status info, simple form:
            status =&gt; [qw/ clientUpdateProhibited clientHold /],
            # Status info may be in more detailed form:
            # status =&gt; {
            #    clientUpdateProbhibited  =&gt; 'Avoid accidental change',
            #    clientHold               =&gt; 'This domain is not delegated',
            # },
        },
        rem =&gt; {
            ns       =&gt; [...],
            contacts =&gt; {
                tech    =&gt; 'old_tech_id',
                billing =&gt; 'old_billing_id',
                admin   =&gt; 'old_admin_id',
            },
            status =&gt; [qw/ clientTransferProhibited ... /],
        },
    }
</pre>
<p>All fields except &quot;name&quot; are optional.</p> <h3>UPDATING CONTACTS</h3>
<p>Use update_contact(info) method to update a contact object.</p>
<p>The $info argument should look like this:</p>

<pre>    {
        id  =&gt; $contact_id,
        add =&gt; {
            status =&gt; [qw/ clientDeleteProhibited /],
            # OR
            # status =&gt; {
            #    clientDeleteProhibited  =&gt; 'Avoid accidental removal',
            # },
        },
        rem =&gt; {
            status =&gt; [qw/ clientUpdateProhibited /],
        },
        chg =&gt; {
            postalInfo =&gt; {
                int =&gt; {
                    name =&gt; 'John Doe',
                    org  =&gt; 'Example Inc.',
                    addr =&gt; {
                        street =&gt; ['123 Example Dr.', 'Suite 100'],
                        city   =&gt; 'Dulles',
                        sp     =&gt; 'VA',
                        pc     =&gt; '20116-6503',
                        cc     =&gt; 'US',
                    },
                },
            },
            voice    =&gt; '+1.7035555555x1234',
            fax      =&gt; '+1.7035555556',
            email    =&gt; 'jdoe@example.com',
            authInfo =&gt; 'new-contact-password',
        },
    }
</pre>
<p>All fields except &quot;id&quot; are optional.</p> <h3>UPDATING HOSTS</h3>
<p>Use update_host($info) method to update a host object.</p>
<p>The $info argument should look like this:</p>

<pre>    {
        name =&gt; 'ns1.example.com',
        add  =&gt; {
            status =&gt; [qw/ clientDeleteProhibited /],
            # OR
            # status =&gt; {
            #    clientDeleteProhibited  =&gt; 'Avoid accidental removal',
            # },
            addrs =&gt; [{ip =&gt; '123.45.67.89', version =&gt; 'v4'}, {ip =&gt; '98.76.54.32', version =&gt; 'v4'},],
        },
        rem =&gt; {
            status =&gt; [qw/ clientUpdateProhibited /],
            addrs  =&gt; [{ip =&gt; '1.2.3.4', version =&gt; 'v4'}, {ip =&gt; '5.6.7.8', version =&gt; 'v4'},],
        },
        chg =&gt; {
            name =&gt; 'ns2.example.com',
            # this will be ignored if the server does not support the TTL extension
            ttl    =&gt; {NS =&gt; 3600, DS =&gt; 60},
        },
    }
</pre>
<p>All fields except &quot;name&quot; are optional.</p> <h2>DELETING OBJECTS</h2>
<p>The following methods can be used to delete an object at the server:</p>

<pre>    $epp-&gt;delete_domain($domain);
    $epp-&gt;delete_host($host);
    $epp-&gt;delete_contact($contact);
</pre>
<p>Each of these methods has the same profile. They will return one of the following:</p>
<ul> <li>undef in the case of an error (check $Net::EPP::Simple::Error and $Net::EPP::Simple::Code).</li> <li>1 if the deletion request was accepted.</li>
</ul>
<p>You may wish to check the value of $Net::EPP::Simple::Code to determine whether the response code was 1000 (OK) or 1001 (action pending).</p> <h2>DOMAIN RENEWAL</h2>
<p>You can extend the validity period of the domain object by issuing a <b>renew_domain()</b> command.</p>

<pre> my $result = $epp-&gt;renew_domain({
     name         =&gt; 'example.com',
     cur_exp_date =&gt; '2011-02-05',  # current expiration date
     period       =&gt; 2,             # prolongation period in years
 });
</pre>
<p>Return value is 1 on success and &quot;undef&quot; on error. In the case of error $Net::EPP::Simple::Error contains the appropriate error message.</p> <h2>MISCELLANEOUS METHODS</h2>
<pre>    my $greeting = $epp-&gt;greeting;
</pre>
<p>Returns the a Net::EPP::Frame::Greeting object representing the greeting returned by the server.</p>

<pre>    $epp-&gt;ping;
</pre>
<p>Checks that the connection is up by sending a &quot;&lt;hello&gt;&quot; to the server. Returns false if no response is received.</p> <h2>OVERRIDDEN METHODS FROM Net::EPP::Client</h2>
<p>&quot;Net::EPP::Simple&quot; overrides some methods inherited from Net::EPP::Client. These are described below:</p> <h3>request()</h3>
<p>&quot;Net::EPP::Simple&quot; overrides this method so it can automatically populate the &quot;&lt;clTRID&gt;&quot; element with a unique string. It then passes the frame back up to Net::EPP::Client.</p> <h3>get_frame()</h3>
<p>&quot;Net::EPP::Simple&quot; overrides this method so it can catch timeouts and network errors. If such an error occurs it will return &quot;undef&quot;.</p>

<pre>    $bool = $epp-&gt;server_has_object($xmlns);
    $bool = $epp-&gt;server_has_extension($xmlns);
</pre>
<p>These methods both return a true value if the object/extension identified by $xmlns was present in the server's greeting.</p>

<pre>    $authenticated = $epp-&gt;authenticated;
</pre>
<p>Returns a boolean if &quot;Net::EPP::Simple&quot; has successfully authenticated with the server.</p> <h2>PACKAGE VARIABLES</h2> <h3>$Net::EPP::Simple::Error</h3>
<p>This variable contains an english text message explaining the last error to occur. This is may be due to invalid parameters being passed to a method, a network error, or an error response being returned by the server.</p> <h3>$Net::EPP::Simple::Message</h3>
<p>This variable contains the contains the text content of the &quot;&lt;msg&gt;&quot; element in the response frame for the last transaction.</p> <h3>$Net::EPP::Simple::Code</h3>
<p>This variable contains the integer result code returned by the server for the last transaction. A successful transaction will always return an error code of 1999 or lower, for an unsuccessful transaction it will be 2011 or more. If there is an internal client error (due to invalid parameters being passed to a method, or a network error) then this will be set to 2400 (&quot;COMMAND_FAILED&quot;). See Net::EPP::ResponseCodes for more information about thes codes.</p> <h2>COPYRIGHT</h2>
<p>This module is (c) 2008 - 2023 CentralNic Ltd and 2024 Gavin Brown. This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
