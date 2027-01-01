---
title: "Net::Whois::Raw(3)"
name: "net-whois-raw"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-whois-raw/"
description: "Net::Whois::Raw – Get Whois information of domains and IP addresses."
---

<p>Net::Whois::Raw – Get Whois information of domains and IP addresses.</p> <h2>VERSION</h2>
<p>version 2.99043</p> <h2>SYNOPSIS</h2>
<pre><code>    use Net::Whois::Raw;
    $dominfo = whois('perl.com');
    ($dominfo, $whois_server) = whois('funet.fi');
    $reginfo = whois('REGRU-REG-RIPN', 'whois.ripn.net');
    $arrayref = get_whois('yahoo.co.uk', undef, 'QRY_ALL');
    $text = get_whois('yahoo.co.uk', undef, 'QRY_LAST');
    ($text, $srv) = get_whois('yahoo.co.uk', undef, 'QRY_FIRST');
    $Net::Whois::Raw::OMIT_MSG = 1;
        # This will attempt to strip several known copyright
        # messages and disclaimers sorted by servers.
        # Default is to give the whole response.
    $Net::Whois::Raw::CHECK_FAIL = 1;
        # This will return undef if the response matches
        # one of the known patterns for a failed search,
        # sorted by servers.
        # Default is to give the textual response.
    $Net::Whois::Raw::CHECK_EXCEED = 0 | 1 | 2;
        # When this option is true, "die" will be called
        # if connection rate to specific whois server have been
        # exceeded.
        # If set to 2, will die in recursive queries too.
    $Net::Whois::Raw::CACHE_DIR = "/var/spool/pwhois/";
        # Whois information will be
        # cached in this directory. Default is no cache.
    $Net::Whois::Raw::CACHE_TIME = 60;
        # Cache files will be cleared after not accessed
        # for a specific number of minutes. Documents will not be
        # cleared if they keep get requested for, independent
        # of disk space.
    $Net::Whois::Raw::TIMEOUT = 10;
        # Cancel the request if connection is not made within
        # a specific number of seconds.
    @Net::Whois::Raw::SRC_IPS = (11.22.33.44);
        # List of local IP addresses to
        # use for WHOIS queries. Addresses will be used used
        # successively in the successive queries
    $Net::Whois::Raw::POSTPROCESS{whois.crsnic.net} = \&amp;my_func;
        # Call to a user-defined subroutine on whois result,
        # depending on whois-server.
        # Above is equil to:
        # ($text, $srv) = whois('example.com');
        # $text = my_func($text) if $srv eq 'whois.crsnic.net';
    $Net::Whois::Raw::QUERY_SUFFIX = '/e';
        # This will add specified suffix to whois query.
        # It may be used for english output forcing.</code></pre><h2>DESCRIPTION</h2>
<p>Net::Whois::Raw queries WHOIS servers about domains. The module supports recursive WHOIS queries. Also queries via HTTP is supported for some TLDs.</p>
<p>Setting the variables $OMIT_MSG and $CHECK_FAIL will match the results against a set of known patterns. The first flag will try to omit the copyright message/disclaimer, the second will attempt to determine if the search failed and return undef in such a case.</p>
<p><b>IMPORTANT</b>: these checks merely use pattern matching; they will work on several servers but certainly not on all of them.</p> <h2>NAME</h2>
<p>Net::Whois::Raw – Get Whois information of domains and IP addresses.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>whois( DOMAIN [, SRV [, WHICH_WHOIS]] )</dt> 
<dd>Returns Whois information for &quot;DOMAIN&quot; in punycode. Without &quot;SRV&quot; argument default Whois server for specified domain name zone will be used. Use 'www_whois' as server name to force WHOIS querying via HTTP (only few TLDs are supported in HTTP queries). Caching is supported: if $CACHE_DIR variable is set and there is cached entry for that domain - information from the cache will be used. &quot;WHICH_WHOIS&quot; argument - look get_whois docs below.</dd> 
<dt>get_whois( DOMAIN [, SRV [, WHICH_WHOIS]] )</dt> 
<dd>Lower-level function to query Whois information for &quot;DOMAIN&quot;. Caching IS NOT supported (caching is implemented only in higher-level &quot;whois&quot; function). Without &quot;SRV&quot; argument default Whois server for specified domain name zone will be used. &quot;WHICH_WHOIS&quot; argument is used to access a results if recursive queries; possible values: <p>'QRY_FIRST' - <br/> returns results of the first query. Does not make recursive queries. <br/> In scalar context returns just whois text. <br/> In list context returns two values: whois text and whois server <br/> which was used to make query).</p> <p>'QRY_LAST' - <br/> returns results of the last query. <br/> In scalar context returns just whois text. <br/> In list context returns two values: whois text and whois server <br/> which was used to make query). <br/> This is the default option.</p> <p>'QRY_ALL' - <br/> returns results of the all queries of the recursive chain. <br/> Reference to array of references to hashes is returned. <br/> Hash keys: &quot;text&quot; - result of whois query, &quot;srv&quot; - <br/> whois server which was used to make query.</p> </dd>
</dl> <h2>USER DEFINED FUNCTIONS</h2>
<dl> 
<dt>whois_query_sockparams( DOMAIN, SRV )</dt> 
<dd>You can set your own IO::Socket::INET params like this:  <pre>    *Net::Whois::Raw::whois_query_sockparams = sub {
        my $class  = shift;
        my $domain = shift;
        my $name   = shift;
        return (
            PeerAddr =&gt; $name,
            PeerPort =&gt; 43,
            # LocalHost =&gt; ,
            # LocalPort =&gt;
        );
    };
    </pre> </dd> 
<dt>whois_query_socket( DOMAIN, SRV )</dt> 
<dd>You can set your own IO::Socket::INET like this:  <pre>    *Net::Whois::Raw::whois_query_socket = sub {
        my $class  = shift;
        my $domain = shift;
        my $name   = shift;
        $name .= ':43';
        return IO::Socket::INET-&gt;new();
    };
    </pre> </dd> 
<dt>whois_query_ua( DOMAIN, SRV )</dt> 
<dd>You can set your own LWP::UserAgent like this:  <pre>    *Net::Whois::Raw::whois_query_ua = sub {
        my $class  = shift;
        my $domain = shift;
        return LWP::UserAgent-&gt;new();
    };
    </pre> </dd> 
<dt>set_ips_for_server('whois.ripn.net', ['127.0.0.1']);</dt> 
<dd>You can specify IPs list which will be used for queries to desired whois server. It can be useful if you have few interfaces, but you need to access whois server from specified ips.</dd>
</dl> <h2>AUTHOR</h2>
<p>Original author Ariel Brosh <b>schop@cpan.org</b>, Inspired by jwhois.pl available on the net.</p>
<p>Since Ariel has passed away in September 2002:</p>
<p>Past maintainers Gabor Szabo <b>gabor@perl.org.il</b>, Corris Randall <b>corris@cpan.org</b>, Walery Studennikov <b>despair@cpan.org</b></p>
<p>Current Maintainer: Alexander Nalobin <b>nalobin@cpan.org</b></p> <h2>CREDITS</h2>
<p>See file &quot;Changes&quot; in the distribution for the complete list of contributors.</p> <h2>CHANGES</h2>
<p>See file &quot;Changes&quot; in the distribution</p> <h2>NOTE</h2>
<p>Some users complained that the <b>die</b> statements in the module make their CGI scripts crash. Please consult the entries on <b>eval</b> and <b>die</b> on perlfunc about exception handling in Perl.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000--2002 Ariel Brosh. Copyright 2003--2003 Gabor Szabo. Copyright 2003--2003 Corris Randall. Copyright 2003--<b>now()</b> Walery Studennikov</p>
<p>This package is free software. You may redistribute it or modify it under the same terms as Perl itself.</p>
<p>I apologize for any misunderstandings caused by the lack of a clear licence in previous versions.</p> <h2>COMMERCIAL SUPPORT</h2>
<p>Not available anymore.</p> <h2>LEGAL</h2>
<p>Notice that registrars forbid querying their whois servers as a part of a search engine, or querying for a lot of domains by script. Also, omitting the copyright information (that was requested by users of this module) is forbidden by the registrars.</p> <h2>SEE ALSO</h2>
<p>pwhois, whois.</p> <h2>AUTHOR</h2>
<p>Alexander Nalobin &lt;alexander@nalobin.ru&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2002-2026 by Alexander Nalobin.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
