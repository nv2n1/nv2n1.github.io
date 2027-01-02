---
title: "NetSDS::Kannel(3)"
name: "netsds-kannel"
section: "3"
letter: "n"
url: "/docs/linux/man/3-netsds-kannel/"
description: "NetSDS::Kannel – Kannel SMS gateway API"
---

<p>NetSDS::Kannel – Kannel SMS gateway API</p> <h2>SYNOPSIS</h2>
<pre><code>        #!/usr/bin/env perl
        
        use 5.8.0;
        use warnings;
        use strict;
        use NetSDS::Kannel;
        my $kannel = NetSDS::Kannel-&gt;new(
                sendsms_url    =&gt; 'http://localhost:1234/sendsms',
                sendsms_user   =&gt; 'sender',
                sendsms_passwd =&gt; 'secret',
                default_smsc   =&gt; 'esme-megafon',
        );
        $res = $kannel-&gt;send(
                from     =&gt; '1234',
                to       =&gt; '380672222111',
                text     =&gt; 'Hallo there!',
                smsc     =&gt; 'emse-mts',
                priority =&gt; 3,
        );
        1;</code></pre><h2>DESCRIPTION</h2>
<p>&quot;NetSDS::Kannel&quot; module provides API to Kannel SMS gateway.</p>
<p>To decrease innecessary problems we use a lot of predefined parameters while sending and receiving messages via Kannel HTTP API. It's not so flexible as direct HTTP processing but less expensive in development time ;-)</p>
<p>This modules uses LWP to send messages and CGI.pm to process messages from Kannel.</p> <h2>CLASS API</h2>
<dl> 
<dt><b>new(%params)</b> - class constructor</dt> 
<dd>Constructor creates Kannel API handler and set it's configuration. Most of these parameters may be overriden while object method calls. <p><b>Admin API parameters:</b></p> <p>* admin_url - Kannel admin API URL</p> <p>* admin_passwd - password to admin API</p> <p><b>Sending SMS API parameters:</b></p> <p>* sendsms_url - URL of Kannel sendsms HTTP API</p> <p>* sendsms_user - user name for sending SMS</p> <p>* sendsms_passwd - password for sending SMS</p> <p>* dlr_url - base URL for DLR retrieving</p> <p>* default_smsc - default SMSC identifier for sending SMS</p> <p>* default_timeout - default sending TCP timeout</p> </dd>
</dl> <h2>OBJECT METHODS</h2>
<dl> 
<dt><b>send(%parameters)</b> - send MT SM message to Kannel</dt> 
<dd>This method allows to send SMS message via Kannel SMS gateway. <p>Parameters (mostly the same as in Kannel sendsms API):</p> <p>* from - source address (overrides message)</p> <p>* to - destination address (overrides message)</p> <p>* text - message text (byte string)</p> <p>* udh - user data header (byte string)</p> <p>* charset - charset of text</p> <p>* coding - 0 for GSM 03.38, 1 for binary, 2 for UCS2</p> <p>* smsc - target SMSC (overrides default one)</p> <p>* mclass - message class if necessary (0 for flash sms)</p> <p>* validity - TTL for MO SM in minutes</p> <p>* deferred - timeout for delayed delivery</p> <p>Example:</p>  <pre>        use NetSDS::Kannel;
        use NetSDS::Util::Misc;
        my $kannel = NetSDS::Kannel-&gt;new(...);
        $kannel-&gt;send_sms(
                from =&gt; '1234',
                to =&gt; '380672206770',
                text =&gt; 'Wake up!!!',
                smsc =&gt; 'nokia_modem',
                msgid =&gt; make_uuid,
        );
    </pre> </dd> 
<dt><b>receive($cgi)</b> - receive MO or DLR from CGI object</dt> 
<dd>This method provides import message structure from CGI request . This method is just wrapper around receive_mo() and receive_dlr() methods. <p>Message type (MO or DLR) recognized by &quot;type&quot; CGI parameter that may be &quot;mo&quot; or &quot;dlr&quot;.</p>  <pre>        my $cgi = CGI::Fast-&gt;new();
        my %ret = $kannel-&gt;receive($cgi);
    </pre> </dd> 
<dt><b>receive_mo($cgi)</b> - import MO message from CGI object</dt> 
<dd>This method provides import message structure from CGI request . <p>Imported MO message parameters returned as hash with the following keys:</p> <p>* smsc - Kannel's SMSC Id</p> <p>* smsid - SMSC message ID</p> <p>* from - subscriber's MSISDN</p> <p>* to - service address (short code)</p> <p>* time - SMS receive time</p> <p>* unixtime SMS receive time as UNIX timestamp</p> <p>* text - MO SM text</p> <p>* bin - MO SM as binary string</p> <p>* udh - SMS UDH (User Data Headers)</p> <p>* coding - SMS encoding (0 - 7 bit GSM 03.38; 2 - UCS2-BE)</p> <p>* charset - charset of MO SM text while receiving from Kannel</p> <p>* binfo - SMPP &quot;service_type&quot; parameter for billing puroses</p> </dd> 
<dt><b>receive_dlr($cgi)</b> - import message from CGI object</dt> 
<dd>This method provides import message structure from CGI request . <p>&quot;receive_dlr&quot; method returns hash with the following keys:</p> <p>* smsc - kannel SMSC id</p> <p>* msgid - original MT SM message id for DLR identification</p> <p>* smsid - SMSC message ID</p> <p>* from - subscriber's MSISDN (phone number)</p> <p>* to - service address (short code)</p> <p>* time - delivery time</p> <p>* unixtime - delivery time as UNIX timestamp</p> <p>* dlr - DLR state</p> <p>* dlrmsg - DLR message from SMSC</p> <p>Example:</p>  <pre>        my $cgi = CGI-&gt;new();
        my %dlr = $kannel-&gt;receive_dlr($cgi);
        print &quot;DLR received for MSISDN: &quot; . $dlr{from};
    </pre> </dd> 
<dt><b>make_dlr_url(%params)</b> - prepare DLR URL</dt> 
<dd>This method creates URI escaped string with URL template for DLR notification. <p>Paramters: hash (dlr_url, msgid)</p> <p>Returns: URI escaped DLR URL</p> </dd> 
<dt><b>make_meta(%params)</b> - prepare SMPP optional TLV</dt> 
<dd>This method creates URI escaped string with optional SMPP tag-lenght-value (TLV) parameters to send them in &quot;meta-data&quot; CGI paramter of Kannel's &quot;sendsms&quot; HTTP API. <p>Format of &quot;meta-data&quot; parameter value:</p>  <pre>        ?smpp?tag1=value1&amp;tag2=value2&amp;...tagN=valueN
    </pre> <p>Paramters: hash of TLV pairs</p> <p>Returns: URI escaped string</p> <p>Example:</p>  <pre>        my $meta = $self-&gt;make_meta(
                charging_id =&gt; '0',
        );
    </pre> <p>This will return: %3Fsmpp%3Fcharging_id%3D0</p> </dd> 
<dt><b>status()</b> - retrieve Kannel status</dt> 
 
<dt><b>store_status()</b> - retrieve message queue status</dt> 
<dd>Not implemented yet.</dd> 
<dt><b>shutdown()</b> - bring down Kannel</dt> 
 
<dt><b>suspend()</b> - switch Kannel to 'suspended' state</dt> 
 
<dt><b>isolate()</b> - switch Kannel to 'isolated' state</dt> 
 
<dt><b>resume()</b> - resume Kannel to 'online' state</dt> 
 
<dt><b>restart()</b> - whole bearerbox restart</dt> 
 
<dt><b>flush_dlr()</b> - flush queued DLR if Kannel in 'suspended' state</dt> 
 
<dt><b>reload_lists()</b> - reload black/white lists</dt> 
 
<dt><b>log_level($level)</b> - change Kannel log-level</dt> 
 
<dt><b>start_smsc($smsc)</b> - switch on SMSC connection</dt> 
 
<dt><b>stop_smsc($smsc)</b> - switch off SMSC connection</dt> 
 
<dt><b>add_smsc($smsc)</b> - add new SMSC connection</dt> 
 
<dt><b>remove_smsc($smsc)</b> - remove SMSC connection</dt> 

</dl> <h2>EXAMPLES</h2>
<p>See Nibelite kannel API</p> <h2>SEE ALSO</h2>
<ul> <li>NetSDS::Class::Abstract - base NetSDS class</li> <li>&lt;http://www.kannel.org/download/1.4.3/userguide-1.4.3/userguide.html&gt; - Kannel User Guide</li>
</ul> <h2>TODO</h2>
<p>1. Add PPG support.</p>
<p>2. Add OTA support.</p> <h2>AUTHOR</h2>
<p>Michael Bochkaryov &lt;misha@rattler.kiev.ua&gt;</p> <h2>LICENSE</h2>
<p>Copyright (C) 2008-2009 Net Style Ltd.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 59 Temple Place, Suite 330, Boston, MA 02111-1307 USA</p>
