---

title: "pwhois(1)"
name: "pwhois"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pwhois/"
description: "pwhois – Perl written whois client"
---

<p> pwhois &#8211; Perl written whois client </p>
<h2>SYNOPSIS</h2>
<pre>
        pwhois perl.com
        pwhois gnu.org
        pwhois -s police.co.il
        pwhois -c there.is.no.tld.called.foobar
        pwhois yahoo.com whois.networksolutions.com
        pwhois -T 10 funet.fi
</pre>
<p> etc etc&#8230;..</p>
<h2>DESCRIPTION</h2>
<p> Just invoke with a domain name, optionally with a whois server name. Switches:<br/>
&nbsp;<code>-s</code>&nbsp;attempt to strip the copyright message or disclaimer.<br/>
&nbsp;<code>-c</code>&nbsp;attempts to return an empty answer for failed searches.<br/>
&nbsp;<code>-e</code>&nbsp;forces die if connection rate to server have been exceeded.<br/>
&nbsp;<code>-T</code>&nbsp;set timeout for connection attempts<br/>
&nbsp;<code>-t</code>&nbsp;enables caching.<br/>
&nbsp;<code>-a</code>&nbsp;specify an ip address that should be used as source address<br/>
&nbsp;<code>-d</code>&nbsp;enables debugging messages.<br/>
&nbsp;<code>-F</code>&nbsp;returns results of the first query of recursive whois requests<br/>
&nbsp;<code>-L</code>&nbsp;returns results of the last query of recursive whois requests&nbsp;(the default)<br/>
&nbsp;<code>-A</code>&nbsp;returns results of the all queries of recursive whois requests</p>
<h2>AUTHORS</h2>
<p> Ariel Brosh <code>schop [at] cpan.org</code> </p>
<p> Current Maintainer: Walery Studennikov <code>despair [at] cpan.org</code></p>
<h2>SEE ALSO</h2>
<p> Net::Whois::Raw. </p>
