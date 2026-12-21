---
title: "IO::Socket::SSL::PublicSuffix(3)"
name: "io-socket-ssl-publicsuffix"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io-socket-ssl-publicsuffix/"
description: "IO::Socket::SSL::PublicSuffix – provide access to Mozilla's list of effective TLD names"
---

<p>IO::Socket::SSL::PublicSuffix – provide access to Mozilla's list of effective TLD names</p> <h2>SYNOPSIS</h2>
<pre><code>    # use builtin default
    use IO::Socket::SSL::PublicSuffix;
    $ps = IO::Socket::SSL::PublicSuffix-&gt;default;
    # load from string
    $ps = IO::Socket::SSL::PublicSuffix-&gt;from_string("*.uk\n*");
    # load from file or file handle
    $ps = IO::Socket::SSL::PublicSuffix-&gt;from_file($filename);
    $ps = IO::Socket::SSL::PublicSuffix-&gt;from_file(\*STDIN);
    # --- string in -&gt; string out
    # $rest -&gt; whatever.host
    # $tld  -&gt; co.uk
    my ($rest,$tld) = $ps-&gt;public_suffix('whatever.host.co.uk');
    my $tld = $ps-&gt;public_suffix('whatever.host.co.uk');
    # $root_domain -&gt; host.co.uk
    my $root_domain = $ps-&gt;public_suffix('whatever.host.co.uk', 1);
    # --- array in -&gt; array out
    # $rest -&gt; [qw(whatever host)]
    # $tld  -&gt; [qw(co uk)]
    my ($rest,$tld) = $ps-&gt;public_suffix([qw(whatever host co uk)]);
 ----
    # To update this file with the current list:
    perl -MIO::Socket::SSL::PublicSuffix -e 'IO::Socket::SSL::PublicSuffix::update_self_from_url()'</code></pre><h2>DESCRIPTION</h2>
<p>This module uses the list of effective top level domain names from the mozilla project to determine the public top level domain for a given hostname.</p> <h3>Method</h3>
<dl> 
<dt>class-&gt;default(%args)</dt> 
<dd>Returns object with builtin default. &quot;min_suffix&quot; can be given in %args to specify the minimal suffix, default is 1.</dd> 
<dt>class-&gt;from_string(string,%args)</dt> 
<dd>Returns object with configuration from string. See method &quot;default&quot; for %args.</dd> 
<dt>class-&gt;from_file( file name| file handle, %args )</dt> 
<dd>Returns object with configuration from file or file handle. See method &quot;default&quot; for %args.</dd> 
<dt>$self-&gt;public_suffix( $host|\@host, [ $add ] )</dt> 
<dd>In array context the function returns the non-tld part and the tld part of the given hostname, in scalar context only the tld part. It adds $add parts of the non-tld part to the tld, e.g. with &quot;$add=1&quot; it will return the root domain. <p>If there were no explicit matches against the public suffix configuration it will fall back to a suffix of length 1.</p> <p>The function accepts a string or an array-ref (e.g. host split by &quot;.&quot;). In the first case it will return string(s), in the latter case array-ref(s).</p> <p>International hostnames or labels can be in ASCII (IDNA form starting with &quot;xn--&quot;) or unicode. In the latter case an IDNA handling library needs to be available. URI is preferred, but Net::IDN:::Encode, Net::LibIDN are still supported.</p> </dd> 
<dt>($self|class)-&gt;can_idn</dt> 
<dd>Returns true if IDN support is available.</dd>
</dl> <h2>FILES</h2>
<p>http://publicsuffix.org/list/effective_tld_names.dat</p> <h2>SEE ALSO</h2>
<p>Domain::PublicSuffix, Mozilla::PublicSuffix</p> <h2>BUGS</h2>
<pre> Q: Why yet another module, we already have L&lt;Domain::PublicSuffix&gt; and
    L&lt;Mozilla::PublicSuffix&gt;.
 A: Because the public suffix data change more often than these modules do,
    IO::Socket::SSL needs this list and it is more easy this way to keep it
    up-to-date.
</pre> <h2>AUTHOR</h2>
<p>Steffen Ullrich</p>
