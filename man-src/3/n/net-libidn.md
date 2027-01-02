---
title: "Net::LibIDN(3)"
name: "net-libidn"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-libidn/"
description: "Net::LibIDN – Perl bindings for GNU Libidn"
---

<p>Net::LibIDN – Perl bindings for GNU Libidn</p> <h2>SYNOPSIS</h2>
<pre><code>  use Net::LibIDN ':all';
  idn_to_ascii("Räksmörgås.Josefßon.ORG") eq
    idn_to_ascii(idn_to_unicode("xn--rksmrgs-5wao1o.josefsson.org"));
  idn_prep_name("LibÜDN") eq "libüdn";
  idn_punycode_encode("kistenmöhre") eq
    idn_punycode_encode(idn_punycode_decode("kistenmhre-kcb"));
  my $errpos;
  tld_check("mèrle.se", $errpos) eq undef;
    $errpos == 1;
  tld_get("mainbase.mars") eq "mars";
  my $hashref = Net::LibIDN::tld_get_table("de");
  print "$hashref-&gt;{version}\n";
  foreach (@{$hashref-&gt;{valid}})
  {
    print "Unicode range from ".$_-&gt;{start}." to ".$_-&gt;{end}."\n";
  }</code></pre><h2>DESCRIPTION</h2>
<p>Provides bindings for GNU Libidn, a C library for handling Internationalized Domain Names according to IDNA (RFC 3490), in a way very much inspired by Turbo Fredriksson's PHP-IDN.</p> <h3>Functions</h3>
<dl> 
<dt><b>Net::LibIDN::idn_to_ascii</b>(<i>$clear_hostname</i><i></i>, [<i></i><i>$charset</i><i></i>, [<i></i><i>$flags</i><i></i>]]);</dt> 
<dd>Converts <i>$clear_hostname</i><i></i> which might contain characters outside the range allowed in DNS names, to IDNA ACE. If <i></i><i>$charset</i><i></i> is specified, treats string as being encoded in it, otherwise assumes it is ISO-8859-1 encoded. If flag <b>IDNA_ALLOW_UNASSIGNED</b> is set in <i></i><i>$flags</i><i></i>, accepts also unassigned Unicode characters, if <b>IDNA_USE_STD3_ASCII_RULES</b> is set, accepts only ASCII LDH characters (letter-digit-hyphen). Flags can be combined with ||. Returns result of conversion or <b>undef</b> on error.</dd> 
<dt><b>Net::LibIDN::idn_to_unicode</b>(<i>$idn_hostname</i><i></i>, [<i></i><i>$charset</i><i></i>, [<i></i><i>$flags</i><i></i>]]);</dt> 
<dd>Converts ASCII <i>$idn_hostname</i><i></i>, which might be IDNA ACE encoded, into the decoded form in <i></i><i>$charset</i><i></i> or ISO-8859-1. Flags are interpreted as above. Returns result of conversion or <b>undef</b> on error.</dd> 
<dt><b>Net::LibIDN::idn_punycode_encode</b>(<i>$string</i><i></i>, [<i></i><i>$charset</i><i></i>]);</dt> 
<dd>Encodes <i>$string</i><i></i> into &quot;punycode&quot; (RFC 3492). If <i></i><i>$charset</i><i></i> is present, treats <i></i><i>$string</i><i></i> as being in <i></i><i>$charset</i><i></i>, otherwise uses ISO-8859-1. Returns result of conversion or <b>undef</b> on error.</dd> 
<dt><b>Net::LibIDN::idn_punycode_decode</b>(<i>$string</i><i></i>, [<i></i><i>$charset</i><i></i>]);</dt> 
<dd>Decodes <i>$string</i><i></i> from &quot;punycode&quot; (RFC 3492). If <i></i><i>$charset</i><i></i> is present, result is converted to <i></i><i>$charset</i><i></i>, otherwise it is converted to ISO-8859-1. Returns result of conversion or <b>undef</b> on error.</dd> 
<dt><b>Net::LibIDN::idn_prep_name</b>(<i>$string</i><i></i>, [<i></i><i>$charset</i><i></i>]);</dt> 
 
<dt><b>Net::LibIDN::idn_prep_kerberos5</b>(<i>$string</i><i></i>, [<i></i><i>$charset</i><i></i>]);</dt> 
 
<dt><b>Net::LibIDN::idn_prep_node</b>(<i>$string</i><i></i>, [<i></i><i>$charset</i><i></i>]);</dt> 
 
<dt><b>Net::LibIDN::idn_prep_resource</b>(<i>$string</i><i></i>, [<i></i><i>$charset</i><i></i>]);</dt> 
 
<dt><b>Net::LibIDN::idn_prep_plain</b>(<i>$string</i><i></i>, [<i></i><i>$charset</i><i></i>]);</dt> 
 
<dt><b>Net::LibIDN::idn_prep_trace</b>(<i>$string</i><i></i>, [<i></i><i>$charset</i><i></i>]);</dt> 
 
<dt><b>Net::LibIDN::idn_prep_sasl</b>(<i>$string</i><i></i>, [<i></i><i>$charset</i><i></i>]);</dt> 
 
<dt><b>Net::LibIDN::idn_prep_iscsi</b>(<i>$string</i><i></i>, [<i></i><i>$charset</i><i></i>]);</dt> 
<dd>Performs &quot;stringprep&quot; (RFC 3454) on $string according to the named profile (e.g. *_name -&gt; &quot;nameprep&quot; (RFC 3491)). If <i>$charset</i><i></i> is present, converts from and to this charset before and after the operation respectively. Returns result string, or <b>undef</b> on error.</dd> 
<dt><b>Net::LibIDN::tdl_check</b>(<i>$string</i><i></i>, <i></i><i>$errpos</i><i></i>, [<i></i><i>$charset</i><i></i>, [<i></i><i>$tld</i><i></i>]]);</dt> 
<dd>Checks whether or not <i>$string</i><i></i> conforms to the restrictions on the sets of valid characters defined by TLD authorities around the World. Treats <i></i><i>$string</i><i></i> as a hostname if <i></i><i>$tld</i><i></i> is not present, determining the TLD from the hostname. If <i></i><i>$tld</i><i></i> is present, uses the restrictions defined by the parties responsible for TLD <i></i><i>$tld</i><i></i>. <i></i><i>$charset</i><i></i> may be used to specify the character set the <i></i><i>$string</i><i></i> is in. Should an invalid character be detected, returns 0 and the 0-based position of the offending character in <i></i><i>$errpos</i><i></i>. In case of other failure conditions, <i></i><i>$errpos</i><i></i> is not touched, and <b>undef</b> is returned. Should <i></i><i>$string</i><i></i> conform to the TLD restrictions, 1 is returned.</dd> 
<dt><b>Net::LibIDN::tld_get</b>(<i>$hostname</i><i></i>);</dt> 
<dd>Returns top level domain of <i>$hostname</i><i></i>, or <b>undef</b> if an error occurs or if no top level domain was found.</dd> 
<dt><b>Net::LibIDN::tld_get_table</b>(<i>$tld</i><i></i>);</dt> 
<dd>Retrieves a hash reference with the TLD restriction info of given TLD <i>$tld</i><i></i>, or <b>undef</b> if <i></i><i>$tld</i><i></i> is not found. The hash ref contains the following fields:</dd>
</dl> <ul> <li><i>$h</i><i>-</i>&gt;<i>{name}</i> ... name of TLD</li> <li><i>$h</i><i>-</i>&gt;<i>{version}</i> ... version string of this restriction table</li> <li><i>$h</i><i>-</i>&gt;<i>{nvalid}</i> ... number of Unicode intervals</li> <li><i>$h</i><i>-</i>&gt;<i>{valid}</i> ... [ {<i>start</i> =&gt; number, <i>end</i> =&gt; number}, ...] ... Unicode intervals</li>
</ul>  <h3>Limitations</h3>
<p>There is currently no support for Perl's unicode capabilities (man perlunicode). All input strings are assumed to be octet strings, all output strings are generated as octet strings. Thus, if you require Perl's unicode features, you will have to convert your strings manually. For example:</p>

<p>use Encode;</p><p>use Data::Dumper;</p>
<p>print Dumper(Net::LibIDN::idn_to_unicode('xn--uro-j50a.com', 'utf-8'));</p>
<p>print Dumper(decode('utf-8', Net::LibIDN::idn_to_unicode('xn--uro-j50a.com', 'utf-8')));</p> <h2>AUTHOR</h2>
<p>Thomas Jacob, http://internet24.de</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), RFC 3454, RFC 3490-3492, http://www.gnu.org/software/libidn.</p>
