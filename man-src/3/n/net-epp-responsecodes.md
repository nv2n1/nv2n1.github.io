---
title: "Net::EPP::ResponseCodes(3)"
name: "net-epp-responsecodes"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-epp-responsecodes/"
description: "Net::EPP::ResponseCodes – a module to export some constants that correspond to EPP response codes."
---

<p>Net::EPP::ResponseCodes – a module to export some constants that correspond to EPP response codes.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Net::EPP::ResponseCodes;
    use Net::EPP::Simple;
    use strict;
    my $epp = Net::EPP::Simple-&gt;new(
        host    =&gt; 'epp.nic.tld',
        user    =&gt; 'my-id',
        pass    =&gt; 'my-password',
    );
    my $result = $epp-&gt;domain_transfer_request('example.tld', 'foobar', 1);
    if ($result) {
        print "Transfer initiated OK\n";
    } else {
        if ($Net::EPP::Simple::Code == OBJECT_PENDING_TRANSFER) {
            print "Error: domain is already pending transfer\n";
        } elsif ($Net::EPP::Simple::Code == INVALID_AUTH_INFO) {
            print "Error: invalid authcode provided\n";
        } elsif ($Net::EPP::Simple::Code == OBJECT_DOES_NOT_EXIST) {
            print "Error: domain not found\n";
        } elsif ($Net::EPP::Simple::Code == STATUS_PROHIBITS_OP) {
            print "Error: domain cannot be transferred\n";
        } else {
            print "Error code $Net::EPP::Simple::Code\n";
        }
    }</code></pre><h2>DESCRIPTION</h2>
<p>Every response sent to the client by an EPP server contains at least one &quot;&lt;result&gt;&quot; element that has a &quot;code&quot; attribute. This is a four-digit numeric code that describes the result of the request. This module exports a set of constants that provide handy mnemonics for each of the defined codes.</p> <h2>EXPORTS</h2>
<p>&quot;Net::EPP::ResponseCodes&quot; exports the following constants. The number in brackets is the integer value associated with the constant.</p> <h3>Successful command completion responses (1nnn)</h3>
<dl> 
<dt>OK (1000)</dt> 
 
<dt>OK_PENDING (1001)</dt> 
 
<dt>OK_NO_MESSAGES (1300)</dt> 
 
<dt>OK_MESSAGES (1301)</dt> 
 
<dt>OK_BYE (1500)</dt> 

</dl> <h3>Command error responses (2nnn)</h3>
<p><i>Protocol Syntax</i></p>
<dl> 
<dt>UNKNOWN_COMMAND (2000)</dt> 
 
<dt>SYNTAX_ERROR (2001)</dt> 
 
<dt>USE_ERROR (2002)</dt> 
 
<dt>MISSING_PARAM (2003)</dt> 
 
<dt>PARAM_RANGE_ERROR (2004)</dt> 
 
<dt>PARAM_SYNTAX_ERROR (2005)</dt> 

</dl>
<p><i>Implementation-specific Rules</i></p>
<dl> 
<dt>UNIMPLEMENTED_VERSION (2100)</dt> 
 
<dt>UNIMPLEMENTED_COMMAND (2101)</dt> 
 
<dt>UNIMPLEMENTED_OPTION (2102)</dt> 
 
<dt>UNIMPLEMENTED_EXTENSION (2103)</dt> 
 
<dt>BILLING_FAILURE (2104)</dt> 
 
<dt>NOT_RENEWABLE (2105)</dt> 
 
<dt>NOT_TRANSFERRABLE (2106)</dt> 

</dl>
<p><i>Security (22nn)</i></p>
<dl> 
<dt>AUTHENTICATION_ERROR (2200)</dt> 
 
<dt>AUTHORISATION_ERROR (2201)</dt> 
 
<dt>AUTHORIZATION_ERROR (2201)</dt> 
 
<dt>INVALID_AUTH_INFO (2202)</dt> 

</dl>
<p><i>Data Management (23nn)</i></p>
<dl> 
<dt>OBJECT_PENDING_TRANSFER (2300)</dt> 
 
<dt>OBJECT_NOT_PENDING_TRANSFER (2301)</dt> 
 
<dt>OBJECT_EXISTS (2302)</dt> 
 
<dt>OBJECT_DOES_NOT_EXIST (2303)</dt> 
 
<dt>STATUS_PROHIBITS_OP (2304)</dt> 
 
<dt>ASSOC_PROHIBITS_OP (2305)</dt> 
 
<dt>PARAM_POLICY_ERROR (2306)</dt> 
 
<dt>UNIMPLEMENTED_OBJECT_SERVICE (2307)</dt> 
 
<dt>DATA_MGMT_POLICY_VIOLATION (2308)</dt> 

</dl>
<p><i>Server System (24nn)</i></p>
<dl> 
<dt>COMMAND_FAILED (2400)</dt> 

</dl>
<p><i>Connection Management (25nn)</i></p>
<dl> 
<dt>COMMAND_FAILED_BYE (2500)</dt> 
 
<dt>AUTH_FAILED_BYE (2501)</dt> 
 
<dt>SESSION_LIMIT_EXCEEDED_BYE (2502)</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>This module is (c) 2008 - 2023 CentralNic Ltd and 2024 Gavin Brown. This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
