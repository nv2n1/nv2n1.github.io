---
title: "XML::Feed::Util(3)"
name: "xml-feed-util"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-feed-util/"
description: "XML::Feed::Util – Utility functions"
---

<p>XML::Feed::Util – Utility functions</p> <h2>SYNOPSIS</h2>
<pre><code>    use XML::Feed::Util qw(
        format_w3cdtf
        parse_datetime
        parse_mail_date
        parse_w3cdtf_date
    );
    use DateTime;
    
    print format_w3cdtf(DateTime-&gt;now);
    
    my $dt;
    $dt = parse_datetime('January 8, 1999');
    $dt = parse_mail_date('Fri, 23 Nov 2001 21:57:24 -0600');
    $dt = parse_w3cdtf_date('2003-02-15T13:50:05-05:00');</code></pre><h2>DESCRIPTION</h2>
<p>Common utility or helper functions.</p> <h2>USAGE</h2> <h3>format_w3cdtf($datetime)</h3>
<p>Convert DateTime object to W3CDTF format string. Uses default timezone &quot;Z&quot; for &quot;floating&quot; DateTime.</p> <h3>parse_datetime($date)</h3>
<p>Parse any date string using DateTime::Format::ISO8601, DateTime::Format::Flexible or DateTime::Format::Natural.</p>
<p>Returns DateTime object or undef.</p> <h3>parse_mail_date($date)</h3>
<p>Parse date in RFC2822/822 format using DateTime::Format::Mail. Fallback to parse_datetime() for other formats.</p>
<p>Returns DateTime object or undef.</p> <h3>parse_w3cdtf_date($date)</h3>
<p>Parse date W3CDTF format using DateTime::Format::W3CDTF. Fallback to parse_datetime() for other formats.</p>
<p>Returns DateTime object or undef.</p> <h2>AUTHOR &amp; COPYRIGHT</h2>
<p>Please see the <i>XML::Feed</i> manpage for author, copyright, and license information.</p>
