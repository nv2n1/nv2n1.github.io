---
title: "Net::CIDR::Set(3)"
name: "net-cidr-set"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-cidr-set/"
description: "Net::CIDR::Set – Manipulate sets of IP addresses"
---

<p>Net::CIDR::Set – Manipulate sets of IP addresses</p> <h2>VERSION</h2>
<p>version 0.23</p> <h2>SYNOPSIS</h2>
<pre><code>  use Net::CIDR::Set;
  my $priv = Net::CIDR::Set-&gt;new( '10.0.0.0/8', '172.16.0.0/12',
    '192.168.0.0/16' );
  for my $ip ( @addr ) {
    if ( $priv-&gt;contains( $ip ) ) {
      print "$ip is private\n";
    }
  }</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Net::CIDR::Set&quot; represents sets of IP addresses and allows standard set operations (union, intersection, membership test etc) to be performed on them.</p>
<p>In spite of the name it can work with sets consisting of arbitrary ranges of IP addresses - not just CIDR blocks.</p>
<p>Both IPv4 and IPv6 addresses are handled - but they may not be mixed in the same set. You may explicitly set the personality of a set:</p>

<pre>  my $ip4set = Net::CIDR::Set-&gt;new({ type =&gt; 'ipv4 }, '10.0.0.0/8');
</pre>
<p>Normally this isn't necessary - the set will guess its personality from the first data that is added to it.</p> <h2>ATTRIBUTES</h2> <h3>type</h3>
<p>Either &quot;ipv4&quot;, &quot;ipv6&quot; or the name of a coder class.</p>
<p>See Net::CIDR::Set::IPv4 and Net::CIDR::Set::IPv6 for examples of coder classes.</p> <h2>METHODS</h2> <h3>new</h3>
<p>Create a new Net::CIDR::Set. All arguments are optional. May be passed a list of list of IP addresses or ranges which, if present, will be passed to &quot;add&quot;.</p>
<p>The first argument may be a hash reference which will be inspected for named options. Currently the only option that may be passed is &quot;type&quot;.</p> <h3>invert</h3>
<p>Invert (negate, complement) a set in-place.</p>

<pre>  my $set = Net::CIDR::Set-&gt;new;
  $set-&gt;invert;
</pre> <h3>copy</h3>
<p>Make a deep copy of a set.</p>

<pre>  my $set2 = $set-&gt;copy;
</pre> <h3>add</h3>
<p>Add a number of addresses or ranges to a set.</p>

<pre>  $set-&gt;add(
    '10.0.0.0/8',
    '192.168.0.32-192.168.0.63',
    '127.0.0.1'
  );
</pre>
<p>It is legal to add ranges that overlap with each other and/or with the ranges already in the set. Overlapping ranges are merged.</p> <h3>remove</h3>
<p>Remove a number of addresses or ranges from a set.</p>

<pre>  $set-&gt;remove(
    '8.8.0.0/16',
    '158.152.1.58'
  );
</pre>
<p>There is no requirement that the addresses being removed be members of the set.</p> <h3>merge</h3>
<p>Merge the contents of other sets into this set.</p>

<pre>  $set = Net::CIDR::Set-&gt;new;
  $set-&gt;merge($s1, $s2);
</pre> <h3>contains</h3>
<p>A synonym for &quot;contains_all&quot;.</p> <h3>contains_all</h3>
<p>Return true if the set contains all of the supplied addresses. Given this set:</p>

<pre>  my $set = Net::CIDR::Set-&gt;new('244.188.12.0/12');
</pre>
<p>this condition is true:</p>

<pre>  if ( $set-&gt;contains_all('244.188.12.128/32') ) {
    # ...
  }
</pre>
<p>while this condition is false:</p>

<pre>  if ( $set-&gt;contains_all('244.188.12.0/8') ) {
    # ...
  }
</pre> <h3>contains_any</h3>
<p>Return true if there is any overlap between the supplied addresses/ranges and the contents of the set.</p> <h3>complement</h3>
<p>Return a new set that is the complement of this set.</p>

<pre>  my $inv = $set-&gt;complement;
</pre> <h3>union</h3>
<p>Return a new set that is the union of a number of sets. This is equivalent to a logical OR between sets.</p>

<pre>  my $everything = $east-&gt;union($west);
</pre> <h3>intersection</h3>
<p>Return a new set that is the intersection of a number of sets. This is equivalent to a logical AND between sets.</p>

<pre>  my $overlap = $north-&gt;intersection($south);
</pre> <h3>xor</h3>
<p>Return a new set that is the exclusive-or of existing sets.</p>

<pre>  my $xset = $this-&gt;xor($that);
</pre>
<p>The resulting set will contain all addresses that are members of one set but not the other.</p> <h3>diff</h3>
<p>Return a new set containing all the addresses that are present in this set but not another.</p>

<pre>  my $diff = $this-&gt;diff($that);
</pre> <h3>is_empty</h3>
<p>Return a true value if the set is empty.</p>

<pre>  if ( $set-&gt;is_empty ) {
    print &quot;Nothing there!\n&quot;;
  }
</pre> <h3>superset</h3>
<p>Return true if this set is a superset of the supplied set.</p> <h3>subset</h3>
<p>Return true if this set is a subset of the supplied set.</p> <h3>equals</h3>
<p>Return true if this set is identical to another set.</p>

<pre>  if ( $set-&gt;equals($foo) ) {
    print &quot;We have the same addresses.\n&quot;;
  }
</pre> <h3>iterate_addresses</h3>
<p>Return an iterator (a closure) that will return each of the addresses in the set in ascending order. This code</p>

<pre>  my $set = Net::CIDR::Set-&gt;new('192.168.37.0/24');
  my $iter = $set-&gt;iterate_addresses;
  while ( my $ip = $iter-&gt;() ) {
    print &quot;Got $ip\n&quot;;
  }
</pre>
<p>outputs 256 distinct addresses from 192.168.37.0 to 192.168.27.255.</p> <h3>iterate_cidr</h3>
<p>Return an iterator (a closure) that will return each of the CIDR blocks in the set in ascending order. This code</p>

<pre>  my $set = Net::CIDR::Set-&gt;new('192.168.37.9-192.168.37.134');
  my $iter = $set-&gt;iterate_cidr;
  while ( my $cidr = $iter-&gt;() ) {
    print &quot;Got $cidr\n&quot;;
  }
</pre>
<p>outputs</p>

<pre>  Got 192.168.37.9
  Got 192.168.37.10/31
  Got 192.168.37.12/30
  Got 192.168.37.16/28
  Got 192.168.37.32/27
  Got 192.168.37.64/26
  Got 192.168.37.128/30
  Got 192.168.37.132/31
  Got 192.168.37.134
</pre>
<p>This is the most compact CIDR representation of the set because its limits don't fall on convenient CIDR boundaries.</p> <h3>iterate_ranges</h3>
<p>Return an iterator (a closure) that will return each of the ranges in the set in ascending order. This code</p>

<pre>  my $set = Net::CIDR::Set-&gt;new(
    '192.168.37.9-192.168.37.134',
    '127.0.0.1',
    '10.0.0.0/8'
  );
  my $iter = $set-&gt;iterate_ranges;
  while ( my $range = $iter-&gt;() ) {
    print &quot;Got $range\n&quot;;
  }
</pre>
<p>outputs</p>

<pre>  Got 10.0.0.0/8
  Got 127.0.0.1
  Got 192.168.37.9-192.168.37.134
</pre> <h3>as_array</h3>
<p>Convenience method that gathers all of the output from one of the iterators above into an array.</p>

<pre>  my @ranges = $set-&gt;as_array( $set-&gt;iterate_ranges );
</pre>
<p>Normally you will use one of &quot;as_address_array&quot;, &quot;as_cidr_array&quot; or &quot;as_range_array&quot; instead.</p> <h3>as_address_array</h3>
<p>Return an array containing all of the distinct addresses in a set. Note that this may very easily create a very large array. At the time of writing it is, for example, unlikely that you have enough memory for an array containing all of the possible IPv6 addresses...</p> <h3>as_cidr_array</h3>
<p>Return an array containing all of the distinct CIDR blocks in a set.</p> <h3>as_range_array</h3>
<p>Return an array containing all of the ranges in a set.</p> <h3>as_string</h3>
<p>Return a compact string representation of a set.</p> <h2>Retrieving Set Contents</h2>
<p>The following methods allow the contents of a set to be retrieved in various representations. Each of the following methods accepts an optional numeric argument that controls the formatting of the returned addresses. It may take one of the following values:</p>
<dl> 
<dt>0</dt> 
<dd>Format each range of addresses as compactly as possible. If the range contains only a single address format it as such. If it can be represented as a single CIDR block use CIDR representation (&lt;ip&gt;/&lt;mask&gt;) otherwise format it as an arbitrary range (&lt;start&gt;-&lt;end&gt;).</dd> 
<dt>1</dt> 
<dd>Always format as either a CIDR block or an arbitrary range even if the range is just a single address.</dd> 
<dt>2</dt> 
<dd>Always use arbitrary range format (&lt;start&gt;-&lt;end&gt;) even if the range is a single address or a legal CIDR block.</dd>
</dl>
<p>Here's an example of the different formatting options:</p>

<pre>  my $set = Net::CIDR::Set-&gt;new( '127.0.0.1', '192.168.37.0/24',
    '10.0.0.11-10.0.0.17' );
  for my $fmt ( 0 .. 2 ) {
    print &quot;Using format $fmt:\n&quot;;
    print &quot;  $_\n&quot; for $set-&gt;as_range_array( $fmt );
  }
</pre>
<p>And here's the output from that code:</p>

<pre>  Using format 0:
    10.0.0.11-10.0.0.17
    127.0.0.1
    192.168.37.0/24
  Using format 1:
    10.0.0.11-10.0.0.17
    127.0.0.1/32
    192.168.37.0/24
  Using format 2:
    10.0.0.11-10.0.0.17
    127.0.0.1-127.0.0.1
    192.168.37.0-192.168.37.255
</pre>
<p>Note that this option never affects the addresses that are returned; only how they are formatted.</p>
<p>For most purposes the formatting argument can be omitted; it's default value is 0 which provides the most general formatting.</p> <h2>SOURCE</h2>
<p>The development version is on github at &lt;https://github.com/robrwo/perl-Net-CIDR-Set&gt; and may be cloned from &lt;https://github.com/robrwo/perl-Net-CIDR-Set.git&gt;</p> <h2>SUPPORT</h2>
<p>Only the latest version of this module will be supported.</p>
<p>This module requires Perl v5.14 or later. Future releases may only support Perl versions released in the last ten (10) years.</p>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Net-CIDR-Set&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h3>Reporting Security Vulnerabilities</h3>
<p>If the bug you are reporting has security implications which make it inappropriate to send to a public issue tracker, then see <i>SECURITY.md</i> for instructions how to report security vulnerabilities.</p> <h2>AUTHOR</h2>
<p>Andy Armstrong &lt;andy@hexten.net&gt;</p>
<p>The current maintainer is Robert Rothenberg &lt;perl@rhizomnic.com&gt;.</p>
<p>The encode and decode routines were stolen en masse from Douglas Wilson's Net::CIDR::Lite.</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Thomas Eckardt &lt;Thomas.Eckardt@thockar.com&gt;</li> <li>Brian Gottreu &lt;gottreu@cpan.org&gt;</li> <li>Robert Rothenberg &lt;perl@rhizomnic.com&gt;</li> <li>Stig Palmquist &lt;stigtsp@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2009, 2014, 2025-2026 by Message Systems, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
