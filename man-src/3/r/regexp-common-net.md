---
title: "Regexp::Common::net(3)"
name: "regexp-common-net"
section: "3"
letter: "r"
url: "/docs/linux/man/3-regexp-common-net/"
description: "Regexp::Common::net – provide regexes for IPv4, IPv6, and MAC addresses."
---

<p>Regexp::Common::net -- provide regexes for IPv4, IPv6, and MAC addresses.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Regexp::Common qw /net/;
    while (&lt;&gt;) {
        /$RE{net}{IPv4}/       and print "Dotted decimal IP address";
        /$RE{net}{IPv4}{hex}/  and print "Dotted hexadecimal IP address";
        /$RE{net}{IPv4}{oct}{-sep =&gt; ':'}/ and
                               print "Colon separated octal IP address";
        /$RE{net}{IPv4}{bin}/  and print "Dotted binary IP address";
        /$RE{net}{MAC}/        and print "MAC address";
        /$RE{net}{MAC}{oct}{-sep =&gt; " "}/ and
                               print "Space separated octal MAC address";
    }</code></pre><h2>DESCRIPTION</h2>
<p>Please consult the manual of Regexp::Common for a general description of the works of this interface.</p>
<p>Do not use this module directly, but load it via <i>Regexp::Common</i>.</p>
<p>This modules gives you regular expressions for various style IPv4, IPv6, and MAC (or ethernet) addresses.</p> <h3>&quot;$RE{net}{IPv4}&quot;</h3>
<p>Returns a pattern that matches a valid IP address in &quot;dotted decimal&quot;. Note that while 318.99.183.11 is not a valid IP address, it does match &quot;/$RE{net}{IPv4}/&quot;, but this is because 318.99.183.11 contains a valid IP address, namely 18.99.183.11. To prevent the unwanted matching, one needs to anchor the regexp: &quot;/^$RE{net}{IPv4}$/&quot;.</p>
<p>For this pattern and the next four, under &quot;-keep&quot; (See Regexp::Common):</p>
<dl> 
<dt>$1</dt> 
<dd>captures the entire match</dd> 
<dt>$2</dt> 
<dd>captures the first component of the address</dd> 
<dt>$3</dt> 
<dd>captures the second component of the address</dd> 
<dt>$4</dt> 
<dd>captures the third component of the address</dd> 
<dt>$5</dt> 
<dd>captures the final component of the address</dd>
</dl> <h3>&quot;$RE{net}{IPv4}{dec}{-sep}&quot;</h3>
<p>Returns a pattern that matches a valid IP address in &quot;dotted decimal&quot;. Leading 0s are allowed, as long as each component does not exceed 3 digits.</p>
<p>If &quot;-sep=<i>P</i>&quot; is specified the pattern <i>P</i> is used as the separator. By default <i>P</i> is &quot;qr/[.]/&quot;.</p> <h3>&quot;$RE{net}{IPv4}{strict}{-sep}&quot;</h3>
<p>Returns a pattern that matches a valid IP address in &quot;dotted decimal&quot;, but disallow any leading 0s.</p>
<p>If &quot;-sep=<i>P</i>&quot; is specified the pattern <i>P</i> is used as the separator. By default <i>P</i> is &quot;qr/[.]/&quot;.</p> <h3>&quot;$RE{net}{IPv4}{hex}{-sep}&quot;</h3>
<p>Returns a pattern that matches a valid IP address in &quot;dotted hexadecimal&quot;, with the letters &quot;A&quot; to &quot;F&quot; capitalized.</p>
<p>If &quot;-sep=<i>P</i>&quot; is specified the pattern <i>P</i> is used as the separator. By default <i>P</i> is &quot;qr/[.]/&quot;. &quot;-sep=&quot;&quot;&quot; and &quot;-sep=&quot; &quot;&quot; are useful alternatives.</p> <h3>&quot;$RE{net}{IPv4}{oct}{-sep}&quot;</h3>
<p>Returns a pattern that matches a valid IP address in &quot;dotted octal&quot;</p>
<p>If &quot;-sep=<i>P</i>&quot; is specified the pattern <i>P</i> is used as the separator. By default <i>P</i> is &quot;qr/[.]/&quot;.</p> <h3>&quot;$RE{net}{IPv4}{bin}{-sep}&quot;</h3>
<p>Returns a pattern that matches a valid IP address in &quot;dotted binary&quot;</p>
<p>If &quot;-sep=<i>P</i>&quot; is specified the pattern <i>P</i> is used as the separator. By default <i>P</i> is &quot;qr/[.]/&quot;.</p> <h3>&quot;$RE{net}{MAC}&quot;</h3>
<p>Returns a pattern that matches a valid MAC or ethernet address as colon separated hexadecimals.</p>
<p>For this pattern, and the next four, under &quot;-keep&quot; (See Regexp::Common):</p>
<dl> 
<dt>$1</dt> 
<dd>captures the entire match</dd> 
<dt>$2</dt> 
<dd>captures the first component of the address</dd> 
<dt>$3</dt> 
<dd>captures the second component of the address</dd> 
<dt>$4</dt> 
<dd>captures the third component of the address</dd> 
<dt>$5</dt> 
<dd>captures the fourth component of the address</dd> 
<dt>$6</dt> 
<dd>captures the fifth component of the address</dd> 
<dt>$7</dt> 
<dd>captures the sixth and final component of the address</dd>
</dl>
<p>This pattern, and the next four, have a &quot;subs&quot; method as well, which will transform a matching MAC address into so called canonical format. Canonical format means that every component of the address will be exactly two hexadecimals (with a leading zero if necessary), and the components will be separated by a colon.</p> <h3>&quot;$RE{net}{MAC}{dec}{-sep}&quot;</h3>
<p>Returns a pattern that matches a valid MAC address as colon separated decimals.</p>
<p>If &quot;-sep=<i>P</i>&quot; is specified the pattern <i>P</i> is used as the separator. By default <i>P</i> is &quot;qr/:/&quot;.</p> <h3>&quot;$RE{net}{MAC}{hex}{-sep}&quot;</h3>
<p>Returns a pattern that matches a valid MAC address as colon separated hexadecimals, with the letters &quot;a&quot; to &quot;f&quot; in lower case.</p>
<p>If &quot;-sep=<i>P</i>&quot; is specified the pattern <i>P</i> is used as the separator. By default <i>P</i> is &quot;qr/:/&quot;.</p> <h3>&quot;$RE{net}{MAC}{oct}{-sep}&quot;</h3>
<p>Returns a pattern that matches a valid MAC address as colon separated octals.</p>
<p>If &quot;-sep=<i>P</i>&quot; is specified the pattern <i>P</i> is used as the separator. By default <i>P</i> is &quot;qr/:/&quot;.</p> <h3>&quot;$RE{net}{MAC}{bin}{-sep}&quot;</h3>
<p>Returns a pattern that matches a valid MAC address as colon separated binary numbers.</p>
<p>If &quot;-sep=<i>P</i>&quot; is specified the pattern <i>P</i> is used as the separator. By default <i>P</i> is &quot;qr/:/&quot;.</p> <h3>&quot;$RE{net}{IPv6}{-sep =&gt; ':'}{-style =&gt; 'HeX'}&quot;</h3>
<p>Returns a pattern matching IPv6 numbers. An IPv6 address consists of eight groups of four hexadecimal digits, separated by colons. In each group, leading zeros may be omitted. Two or more consecutive groups consisting of only zeros may be omitted (including any colons separating them), resulting into two sets of groups, separated by a double colon. (Each of the groups may be empty; &quot;::&quot; is a valid address, equal to &quot;0000:0000:0000:0000:0000:0000:0000:0000&quot;). The hex numbers may be in either case.</p>
<p>If the &quot;-sep&quot; option is used, its argument is a pattern that matches the separator that separates groups. This defaults to &quot;:&quot;. The &quot;-style&quot; option is used to denote which case the hex numbers may be. The default style, 'HeX' indicates both lower case letters 'a' to 'f' and upper case letters 'A' to 'F' will be matched. The style 'HEX' restricts matching to upper case letters, and 'hex' only matches lower case letters.</p>
<p>If &quot;{-keep}&quot; is used, $1 to $9 will be set. $1 will be set to the matched address, while $2 to $9 will be set to each matched group. If a group is omitted because it contains all zeros, its matching variable will be the empty string.</p>
<p>Example:</p>

<pre>  &quot;2001:db8:85a3::8a2e:370:7334&quot; =~ /$RE{net}{IPv6}{-keep}/;
  print $2;    # '2001'
  print $4;    # '85a3'
  print $6;    # Empty string
  print $8;    # '370'
</pre>
<p>Perl 5.10 (or later) is required for this pattern.</p> <h3>&quot;$RE{net}{domain}&quot;</h3>
<p>Returns a pattern to match domains (and hosts) as defined in RFC 1035. Under I{-keep} only the entire domain name is returned.</p>
<p>RFC 1035 says that a single space can be a domainname too. So, the pattern returned by &quot;$RE{net}{domain}&quot; recognizes a single space as well. This is not always what people want. If you want to recognize domainnames, but not a space, you can do one of two things, either use</p>

<pre>    /(?! )$RE{net}{domain}/
</pre>
<p>or use the &quot;{-nospace}&quot; option (without an argument).</p>
<p>RFC 1035 does <b>not</b> allow host or domain names to start with a digits; however, this restriction is relaxed in RFC 1101; this RFC allows host and domain names to start with a digit, as long as the first part of a domain does not look like an IP address. If the &quot;{-rfc1101}&quot; option is given (as in &quot;$RE {net} {domain} {-rfc1101}&quot;), we will match using the relaxed rules.</p> <h2>REFERENCES</h2>
<dl> 
<dt><b>RFC 1035</b></dt> 
<dd>Mockapetris, P.: <i>DOMAIN NAMES - IMPLEMENTATION AND SPECIFICATION</i>. November 1987.</dd> 
<dt><b>RFC 1101</b></dt> 
<dd>Mockapetris, P.: <i>DNS Encoding of Network Names and Other Types</i>. April 1987.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Regexp::Common for a general description of how to use this interface.</p> <h2>AUTHOR</h2>
<p>Damian Conway <i>damian@conway.org</i>.</p> <h2>MAINTENANCE</h2>
<p>This package is maintained by Abigail (<i>regexp-common@abigail.freedom.nl</i>).</p> <h2>BUGS AND IRRITATIONS</h2>
<p>Bound to be plenty.</p>
<p>For a start, there are many common regexes missing. Send them in to <i>regexp-common@abigail.freedom.nl</i>.</p> <h2>LICENSE and COPYRIGHT</h2>
<p>This software is Copyright (c) 2001 - 2024, Damian Conway and Abigail.</p>
<p>This module is free software, and maybe used under any of the following licenses:</p>

<pre> 1) The Perl Artistic License.     See the file COPYRIGHT.AL.
 2) The Perl Artistic License 2.0. See the file COPYRIGHT.AL2.
 3) The BSD License.               See the file COPYRIGHT.BSD.
 4) The MIT License.               See the file COPYRIGHT.MIT.
</pre>
