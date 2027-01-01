---
title: "Net::LDAP::Util(3)"
name: "net-ldap-util"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-ldap-util/"
description: "Net::LDAP::Util – Utility functions"
---

<p>Net::LDAP::Util – Utility functions</p> <h2>SYNOPSIS</h2>
<pre><code>  use Net::LDAP::Util qw(ldap_error_text
                         ldap_error_name
                         ldap_error_desc
                        );
  $mesg = $ldap-&gt;search( .... );
  die "Error ",ldap_error_name($mesg)  if $mesg-&gt;code;</code></pre><h2>DESCRIPTION</h2>
<p><b>Net::LDAP::Util</b> is a collection of utility functions for use with the Net::LDAP modules.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>ldap_error_name ( ERR )</dt> 
<dd>Returns the name corresponding with ERR. ERR can either be an LDAP error number, or a &quot;Net::LDAP::Message&quot; object containing an error code. If the error is not known the a string in the form &quot;LDAP error code %d(0x%02X)&quot; is returned.</dd> 
<dt>ldap_error_text ( ERR )</dt> 
<dd>Returns the text from the POD description for the given error. ERR can either be an LDAP error code, or a &quot;Net::LDAP::Message&quot; object containing an LDAP error code. If the error code given is unknown then &quot;undef&quot; is returned.</dd> 
<dt>ldap_error_desc ( ERR )</dt> 
<dd>Returns a short text description of the error. ERR can either be an LDAP error code or a &quot;Net::LDAP::Message&quot; object containing an LDAP error code.</dd> 
<dt>canonical_dn ( DN [ , OPTIONS ] )</dt> 
<dd>Returns the given <b>DN</b> in a canonical form. Returns undef if <b>DN</b> is not a valid Distinguished Name. (Note: The empty string &quot;&quot; is a valid DN.) <b>DN</b> can either be a string or reference to an array of hashes as returned by ldap_explode_dn, which is useful when constructing a DN. <p>It performs the following operations on the given <b>DN</b>:</p> </dd>
</dl> <ul> <li>Removes the leading 'OID.' characters if the type is an OID instead of a name.</li> <li>Escapes all RFC 4514 special characters (&quot;,&quot;, &quot;+&quot;, &quot;&quot;&quot;, &quot;\&quot;, &quot;&lt;&quot;, &quot;&gt;&quot;, &quot;;&quot;, &quot;#&quot;, &quot;=&quot;, &quot; &quot;), slashes (&quot;/&quot;), and any other character where the ASCII code is &lt; 32 as \hexpair.</li> <li>Converts all leading and trailing spaces in values to be \20.</li> <li>If an RDN contains multiple parts, the parts are re-ordered so that the attribute type names are in alphabetical order.</li>
</ul> <p><b>OPTIONS</b> is a list of name/value pairs, valid options are:</p>
<dl> 
<dt>casefold</dt> 
<dd>Controls case folding of attribute type names. Attribute values are not affected by this option. The default is to uppercase. Valid values are:</dd>
</dl> <dl> 
<dt>lower</dt> 
<dd>Lowercase attribute type names.</dd> 
<dt>upper</dt> 
<dd>Uppercase attribute type names. This is the default.</dd> 
<dt>none</dt> 
<dd>Do not change attribute type names.</dd>
</dl> 
<dl> 
<dt>mbcescape</dt> 
<dd>If TRUE, characters that are encoded as a multi-octet UTF-8 sequence will be escaped as \(hexpair){2,*}.</dd> 
<dt>reverse</dt> 
<dd>If TRUE, the RDN sequence is reversed.</dd> 
<dt>separator</dt> 
<dd>Separator to use between RDNs. Defaults to comma (',').</dd>
</dl> 
<dl> 
<dt>ldap_explode_dn ( DN [ , OPTIONS ] )</dt> 
<dd>Explodes the given <b>DN</b> into an array of hashes and returns a reference to this array. Returns undef if <b>DN</b> is not a valid Distinguished Name. <p>A Distinguished Name is a sequence of Relative Distinguished Names (RDNs), which themselves are sets of Attributes. For each RDN a hash is constructed with the attribute type names as keys and the attribute values as corresponding values. These hashes are then stored in an array in the order in which they appear in the DN.</p> <p>For example, the DN 'OU=Sales+CN=J. Smith,DC=example,DC=net' is exploded to: <br/> [ <br/> { <br/> 'OU' =&gt; 'Sales', <br/> 'CN' =&gt; 'J. Smith' <br/> }, <br/> { <br/> 'DC' =&gt; 'example' <br/> }, <br/> { <br/> 'DC' =&gt; 'net' <br/> } <br/> ]</p> <p>(RFC4514 string) DNs might also contain values, which are the bytes of the BER encoding of the X.500 AttributeValue rather than some LDAP string syntax. These values are hex-encoded and prefixed with a #. To distinguish such BER values, ldap_explode_dn uses references to the actual values, e.g. '1.3.6.1.4.1.1466.0=#04024869,DC=example,DC=com' is exploded to: <br/> [ <br/> { <br/> '1.3.6.1.4.1.1466.0' =&gt; &quot;\004\002Hi&quot; <br/> }, <br/> { <br/> 'DC' =&gt; 'example' <br/> }, <br/> { <br/> 'DC' =&gt; 'com' <br/> } <br/> ];</p> <p>It also performs the following operations on the given DN:</p> </dd>
</dl> <ul> <li>Unescape &quot;\&quot; followed by &quot;,&quot;, &quot;+&quot;, &quot;&quot;&quot;, &quot;\&quot;, &quot;&lt;&quot;, &quot;&gt;&quot;, &quot;;&quot;, &quot;#&quot;, &quot;=&quot;, &quot; &quot;, or a hexpair and strings beginning with &quot;#&quot;.</li> <li>Removes the leading 'OID.' characters if the type is an OID instead of a name.</li>
</ul> <p><b>OPTIONS</b> is a list of name/value pairs, valid options are:</p>
<dl> 
<dt>casefold</dt> 
<dd>Controls case folding of attribute types names. Attribute values are not affected by this option. The default is to uppercase. Valid values are:</dd>
</dl> <dl> 
<dt>lower</dt> 
<dd>Lowercase attribute types names.</dd> 
<dt>upper</dt> 
<dd>Uppercase attribute type names. This is the default.</dd> 
<dt>none</dt> 
<dd>Do not change attribute type names.</dd>
</dl> 
<dl> 
<dt>reverse</dt> 
<dd>If TRUE, the RDN sequence is reversed.</dd>
</dl> 
<dl> 
<dt>escape_filter_value ( VALUES )</dt> 
<dd>Escapes the given <b>VALUES</b> according to RFC 4515 so that they can be safely used in LDAP filters. <p>Any control characters with an ASCII code &lt; 32 as well as the characters with special meaning in LDAP filters &quot;*&quot;, &quot;(&quot;, &quot;)&quot;, and &quot;\&quot; the backslash are converted into the representation of a backslash followed by two hex digits representing the hexadecimal value of the character.</p> <p>Returns the converted list in list mode and the first element in scalar mode.</p> </dd> 
<dt>unescape_filter_value ( VALUES )</dt> 
<dd>Undoes the conversion done by <b></b><b>escape_filter_value()</b><b></b>. <p>Converts any sequences of a backslash followed by two hex digits into the corresponding character.</p> <p>Returns the converted list in list mode and the first element in scalar mode.</p> </dd> 
<dt>escape_dn_value ( VALUES )</dt> 
<dd>Escapes the given <b>VALUES</b> according to RFC 4514 so that they can be safely used in LDAP DNs. <p>The characters &quot;,&quot;, &quot;+&quot;, &quot;&quot;&quot;, &quot;\&quot;, &quot;&lt;&quot;, &quot;&gt;&quot;, &quot;;&quot;, &quot;#&quot;, &quot;=&quot; with a special meaning in section 2.4 of RFC 4514 are preceded by a backslash. Control characters with an ASCII code &lt; 32 are represented as \hexpair. Finally all leading and trailing spaces are converted to sequences of \20.</p> <p>Returns the converted list in list mode and the first element in scalar mode.</p> </dd> 
<dt>unescape_dn_value ( VALUES )</dt> 
<dd>Undoes the conversion done by <b></b><b>escape_dn_value()</b><b></b>. <p>Any escape sequence starting with a backslash - hexpair or special character - will be transformed back to the corresponding character.</p> <p>Returns the converted list in list mode and the first element in scalar mode.</p> </dd> 
<dt>ldap_url_parse ( LDAP-URL [, OPTIONS ] )</dt> 
<dd>Parse an <b>LDAP-URL</b> conforming to RFC 4516 into a hash containing its elements. <p>For easy cooperation with LDAP queries, the hash keys for the elements used in LDAP search operations are named after the parameters to &quot;search&quot; in Net::LDAP.</p> <p>In extension to RFC 4516, the socket path for URLs with the scheme &quot;ldapi&quot; will be stored in the hash key named &quot;path&quot;.</p> <p>If any element is omitted, the result depends on the setting of the option &quot;defaults&quot;.</p> <p><b>OPTIONS</b> is a list of key/value pairs with the following keys recognized:</p> </dd>
</dl> <dl> 
<dt>defaults</dt> 
<dd>A Boolean option that determines whether default values according to RFC 4516 shall be returned for missing URL elements. <p>If set to TRUE, default values are returned, with &quot;ldap_url_parse&quot; using the following defaults in extension to RFC 4516.</p> </dd>
</dl> <ul> <li>The default port for &quot;ldaps&quot; URLs is 636.</li> <li>The default path for &quot;ldapi&quot; URLs is the contents of the environment variable &quot;LDAPI_SOCK&quot;. If that is not defined or empty, then &quot;/var/run/ldapi&quot; is used. <p>This is consistent with the behaviour of &quot;new&quot; in Net::LDAP.</p> </li> <li>The default &quot;host&quot; name for &quot;ldap&quot; and &quot;ldaps&quot; URLs is &quot;localhost&quot;.</li>
</ul> <p>When set to FALSE, no default values are used.</p>
<p>This leaves all keys in the resulting hash undefined where the corresponding URL element is empty.</p>
<p>To distinguish between an empty base DN and an undefined base DN, &quot;ldap_url_parse&quot; uses the slash between the host:port resp. path part of the URL and the base DN part of the URL. With the slash present, the hash key &quot;base&quot; is set to the empty string, without it, it is left undefined.</p>
<p>Leaving away the &quot;defaults&quot; option entirely is equivalent to setting it to TRUE.</p> <p>Returns the hash in list mode, or the reference to the hash in scalar mode.</p> <dl> 
<dt>generalizedTime_to_time ( GENERALIZEDTIME )</dt> 
<dd>Convert the generalizedTime string <b>GENERALIZEDTIME</b>, which is expected to match the template &quot;YYYYmmddHH[MM[SS]][(./,)d...](Z|(+/-)HH[MM])&quot; to a floating point number compatible with UNIX time (i.e. the integral part of the number is a UNIX time). <p>Returns an extended UNIX time or &quot;undef&quot; on error.</p> <p>Times in years smaller than 1000 will lead to &quot;undef&quot; being returned. This restriction is a direct effect of the year value interpretation rules in Time::Local.</p> <p><b>Note:</b> this function depends on Perl's implementation of time and Time::Local. See &quot;Limits of time_t&quot; in Time::Local, &quot;Negative Epoch Values&quot; in Time::Local, and &quot;gmtime&quot; in perlport for restrictions in older versions of Perl.</p> </dd> 
<dt>time_to_generalizedTime ( TIME [, OPTIONS ] )</dt> 
<dd>Convert the UNIX time <b>TIME</b> to a generalizedTime string. <p>In extension to UNIX times, <b>TIME</b> may be a floating point number, the decimal part will be used for the resulting generalizedTime.</p> <p><b>OPTIONS</b> is a list of key/value pairs. The following keys are recognized:</p> </dd>
</dl> <dl> 
<dt>AD</dt> 
<dd>Take care of an ActiveDirectory peculiarity to always require decimals.</dd>
</dl> <p>Returns the generalizedTime string, or &quot;undef&quot; on error.</p>
<p>Times before BC or after year 9999 result in &quot;undef&quot; as they cannot be represented in the generalizedTime format.</p>
<p><b>Note:</b> this function depends on Perl's implementation of gmtime. See &quot;Limits of time_t&quot; in Time::Local, &quot;Negative Epoch Values&quot; in Time::Local, and &quot;gmtime&quot; in perlport for restrictions in older versions of Perl.</p> <h2>AUTHOR</h2>
<p>Graham Barr &lt;gbarr@pobox.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1999-2004 Graham Barr. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>ldap_explode_dn and canonical_dn also</p>
<p>(c) 2002 Norbert Klasen, norbert.klasen@daasi.de, All Rights Reserved.</p>
