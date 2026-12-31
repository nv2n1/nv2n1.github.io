---

title: "gssapi(3)"
name: "gssapi"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gssapi/"
description: "GSSAPI – Perl extension providing access to the GSSAPIv2 library"
---

<p>GSSAPI – Perl extension providing access to the GSSAPIv2 library</p> <h2>SYNOPSIS</h2>
<pre><code>  use GSSAPI;
  my $targethostname = 'HTTP@moerbsen.grolmsnet.lan';
  my $status;
   TRY: {
       my ($target, $tname, $ttl );
       $status = GSSAPI::Name-&gt;import( $target,
                                       $server,
                                       GSSAPI::OID::gss_nt_hostbased_service)
               or last;
       $status = $target-&gt;display($tname) or last;
       print "\n using Name $tname";
       my $ctx = GSSAPI::Context-&gt;new();
       my $imech = GSSAPI::OID::gss_mech_krb5;
       my $iflags = 0 ;
       my $bindings = GSS_C_NO_CHANNEL_BINDINGS;
       my $creds = GSS_C_NO_CREDENTIAL;
       my $itime = 0;
       my $itoken = q{};
       my $otoken;
       $status = $ctx-&gt;init($creds,$target,
                            $imech,$iflags,$itime,$bindings,$itoken,
                            undef, $otoken,undef,undef) or last;
       $status = $ctx-&gt;valid_time_left($ttl) or last;
       print "\n Security context's time to live $ttl secs";
   }
   unless ($status-&gt;major == GSS_S_COMPLETE  ) {
      print "\nErrors: ", $status;
   } else {
      print "\n seems everything is fine, type klist to see the ticket\n";</code></pre><h2>DESCRIPTION</h2>
<p>This module gives access to the routines of the GSSAPI library, as described in rfc2743 and rfc2744 and implemented by the Kerberos-1.2 distribution from MIT.</p>
<p>Since 0.14 it also compiles and works with Heimdal. Lacks of Heimdal support are <b>gss_release_oid()</b>, <b>gss_str_to_oid()</b> and fail of some tests. Have a look at the tests in t/ directory too see what tests fail on Heimdal ( the *.t tests are just skipping them at the moment)</p>
<p>The API presented by this module is a mildly object oriented reinterpretation of the C API, where opaque C structures are Perl objects, but the style of function call has been left mostly untouched. As a result, most routines modify one or more of the parameters passed to them, reflecting the C call-by-reference (or call-by-value-return) semantics.</p>
<p>All users of this module are therefore strongly advised to localize all usage of these routines to minimize pain if and when the API changes.</p> <h2>USAGE</h2>
<p>This module wraps the GSSAPI C-Bindings. If you are new to GSSAPI it is a good idea to read RFC2743 and RFC2744, the documentation requires you to be familiar with the concept and the wordings of GSSAPI programming.</p>
<p>the examples directory holds some working examples of usage:</p>
<dl> 
<dt>getcred_hostbased.pl</dt> 
<dd>gets a GSSAPI Token for a service specified on commandline. (like kgetcred on Heimdal or kvno on MIT)</dd> 
<dt>gss-client.pl</dt> 
<dd>a simple GSSAPI TCP client.</dd> 
<dt>gss-server.pl</dt> 
<dd>a simple GSSAPI TCP server. Use both as templates if you need quickhacking GSSAPI enabeled GSSAPI TCP services.</dd>
</dl> <h3>GSSAPI::Name</h3>
<p>GSSAPI internal representation of principalname</p>
<p><i>Methods</i></p>
<dl> 
<dt>import( $gssapinameobj, $servicename, $mechnism_oid );</dt> 
<dd>converts stringrepresentation $servicename of service into a GSSAPI internal format and stores it in $gssapiservicename.</dd>
</dl> <dl> 
<dt>input</dt> 

</dl> <dl> 
<dt>servicename</dt> 
<dd>Scalar value, like 'HTTP@moerbsen.grolmsnet.lan'.</dd> 
<dt>mechnism_oid</dt> 
<dd>Chose one of the predefines mechanism OIDs from GSSAPI::OID</dd>
</dl> 
<dl> 
<dt>output</dt> 

</dl> <dl> 
<dt>$gssapinameobj</dt> 
<dd>GSSAPI internal representation of servicename</dd>
</dl> 
<dl> 
<dt>return value</dt> 
<dd>returns GSSAPI::Status Object</dd> 
<dt>Example:</dt> 
<dd> <pre>     $status = GSSAPI::Name-&gt;import( $gssapinameobj,
                                     'HTTP@moerbsen.grolmsnet.lan',
                                     GSSAPI::OID::gss_nt_hostbased_service);
    </pre> </dd>
</dl> 
<dl> 
<dt>display($tname);</dt> 
<dd>converts the GSSAPI internal format into a humanreadable string and stores it into $tname.</dd>
</dl> <dl> 
<dt>output</dt> 
<dd>humanreadable string will be stored into $tname.</dd> 
<dt>return value</dt> 
<dd>returns GSSAPI::Status Object</dd> 
<dt>Example:</dt> 
<dd> <pre>     my $tname;
     $status = $gssapinameobj-&gt;display($tname);
     die 'hmm, error...' if($status-&gt;major != GSS_S_COMPLETE );
     print &quot;\n  Name is $tname&quot;;
    </pre> </dd>
</dl> 
<dl> 
<dt>compare( nameobj, ret)</dt> 
<dd>Wraps <b>gss_compare_name()</b>.</dd>
</dl> <dl> 
<dt>Input</dt> 

</dl> <dl> 
<dt>nameobj</dt> 
<dd>the 2nd GSSAPI::Name to be compared to</dd>
</dl> 
<dl> 
<dt>output</dt> 

</dl> <dl> 
<dt>ret</dt> 

</dl> <dl> 
<dt>value is non-zero</dt> 
<dd>names refer to same entity</dd> 
<dt>value is zero</dt> 
<dd>names refer to different entities.</dd>
</dl>  
<dl> 
<dt>return value</dt> 
<dd>returns GSSAPI::Status Object</dd>
</dl>  <h3>EXPORT</h3>
<pre>  GSS_C_ACCEPT
  GSS_C_AF_APPLETALK
  GSS_C_AF_BSC
  GSS_C_AF_CCITT
  GSS_C_AF_CHAOS
  GSS_C_AF_DATAKIT
  GSS_C_AF_DECnet
  GSS_C_AF_DLI
  GSS_C_AF_DSS
  GSS_C_AF_ECMA
  GSS_C_AF_HYLINK
  GSS_C_AF_IMPLINK
  GSS_C_AF_INET
  GSS_C_AF_LAT
  GSS_C_AF_LOCAL
  GSS_C_AF_NBS
  GSS_C_AF_NS
  GSS_C_AF_NULLADDR
  GSS_C_AF_OSI
  GSS_C_AF_PUP
  GSS_C_AF_SNA
  GSS_C_AF_UNSPEC
  GSS_C_AF_X25
  GSS_C_ANON_FLAG
  GSS_C_BOTH
  GSS_C_CALLING_ERROR_MASK
  GSS_C_CALLING_ERROR_OFFSET
  GSS_C_CONF_FLAG
  GSS_C_DELEG_FLAG
  GSS_C_EMPTY_BUFFER
  GSS_C_GSS_CODE
  GSS_C_INDEFINITE
  GSS_C_INITIATE
  GSS_C_INTEG_FLAG
  GSS_C_MECH_CODE
  GSS_C_MUTUAL_FLAG
  GSS_C_NO_BUFFER
  GSS_C_NO_CHANNEL_BINDINGS
  GSS_C_NO_CONTEXT
  GSS_C_NO_CREDENTIAL
  GSS_C_NO_NAME
  GSS_C_NO_OID
  GSS_C_NO_OID_SET
  GSS_C_PROT_READY_FLAG
  GSS_C_QOP_DEFAULT
  GSS_C_REPLAY_FLAG
  GSS_C_ROUTINE_ERROR_MASK
  GSS_C_ROUTINE_ERROR_OFFSET
  GSS_C_SEQUENCE_FLAG
  GSS_C_SUPPLEMENTARY_MASK
  GSS_C_SUPPLEMENTARY_OFFSET
  GSS_C_TRANS_FLAG
  GSS_S_BAD_BINDINGS
  GSS_S_BAD_MECH
  GSS_S_BAD_NAME
  GSS_S_BAD_NAMETYPE
  GSS_S_BAD_QOP
  GSS_S_BAD_SIG
  GSS_S_BAD_STATUS
  GSS_S_CALL_BAD_STRUCTURE
  GSS_S_CALL_INACCESSIBLE_READ
  GSS_S_CALL_INACCESSIBLE_WRITE
  GSS_S_COMPLETE
  GSS_S_CONTEXT_EXPIRED
  GSS_S_CONTINUE_NEEDED
  GSS_S_CREDENTIALS_EXPIRED
  GSS_S_CRED_UNAVAIL
  GSS_S_DEFECTIVE_CREDENTIAL
  GSS_S_DEFECTIVE_TOKEN
  GSS_S_DUPLICATE_ELEMENT
  GSS_S_DUPLICATE_TOKEN
  GSS_S_FAILURE
  GSS_S_GAP_TOKEN
  GSS_S_NAME_NOT_MN
  GSS_S_NO_CONTEXT
  GSS_S_NO_CRED
  GSS_S_OLD_TOKEN
  GSS_S_UNAUTHORIZED
  GSS_S_UNAVAILABLE
  GSS_S_UNSEQ_TOKEN
</pre> <h3>Exportable functions</h3>
<pre>    $status = indicate_mechs($oidset)
</pre>
<p>Example</p>

<pre>   use GSSAPI qw(:all);
   my $oidset;
   my $isin = 0;
   my $status = indicate_mechs( $oidset );
   $status-&gt;major == GSS_S_COMPLETE || die 'error';
   $status = $oidset-&gt;contains( gss_mech_krb5_old, $isin );
   $status-&gt;major == GSS_S_COMPLETE || die 'error';
   if ( $isin ) {
     print 'Support of Kerberos 5 old mechtype';
   } else {
     print 'No Support of Kerberos 5 old mechtype';
   }
</pre>
<p><i>Constant OIDs provided:</i></p>

<pre>    # Constant OIDs provided:
    $oid = gss_nt_user_name;
    $oid = gss_nt_machine_uid_name;
    $oid = gss_nt_string_uid_name;
    $oid = gss_nt_service_name;
    $oid = gss_nt_exported_name;
    $oid = gss_nt_service_name_v2;
    $oid = gss_nt_krb5_name;
    $oid = gss_nt_krb5_principal;
    $oid = gss_mech_krb5;
    $oid = gss_mech_krb5_old;
    $oid = gss_mech_spnego;
</pre>
<p>All other functions are class or instance methods.</p> <h2>SEE ALSO</h2>
<p><b>GSSAPI::Status</b>(3p) <b>GSSAPI::OID</b>(3p) <b>GSSAPI::OID::Set</b>(3p)</p>
<dl> 
<dt>RFC2743</dt> 
<dd>Generic Security Service API Version 2 : C-bindings</dd> 
<dt>RFC2744</dt> 
<dd>Generic Security Service Application Program Interface</dd> 
<dt>LWP::Authen::Negotiate</dt> 
<dd>GSSAPI based Authentication plugin for LWP</dd> 
<dt>Authen::SASL::Perl::GSSAPI</dt> 
<dd>A SASL adapter, implementing the Authen::SASL interface, using GSSAPI.pm</dd> 
<dt>http://perlgssapi.sourceforge.net/</dt> 
<dd>Holds an actual list of GSSAPI.pm authentication using modules</dd>
</dl>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1)</p> <h2>BUGS</h2>
<p>More documentation how to use the module has to be added.</p> <h2>SUPPORT</h2>
<p>See our project home at &lt;http://perlgssapi.sourceforge.net/&gt;</p>
<p>Mailinglist perlgssapi-users@lists.sourceforge.net</p> <h2>AUTHOR</h2>
<p>The module ist maintained by Achim Grolms &lt;perl@grolmsnet.de&gt;</p>
<p>originally written by Philip Guenther &lt;pguen@cpan.org&gt;</p> <h2>THANKS TO</h2>
<dl> 
<dt>Philip Guenther</dt> 
 
<dt>Leif Johansson</dt> 
 
<dt>Merijn Broeren</dt> 
 
<dt>Harald Joerg</dt> 
 
<dt>Christopher Odenbach</dt> 
 
<dt>Dax Kelson</dt> 
 
<dt>Marc Lehmann</dt> 
 
<dt>David Leonard</dt> 
 
<dt>Florian Ragwitz</dt> 
<dd>maintainer of Debian package</dd> 
<dt>Markus Moeller</dt> 
<dd>Solaris 10 / OpenSolaris support</dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2006,2008 Achim Grolms. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>Copyright (c) 2000,2001,2005 Philip Guenther. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
