---
title: "Whois(3)"
name: "whois"
section: "3"
letter: "w"
url: "/docs/linux/man/3-whois/"
description: "Whois – Perl extension to make queries to the whois servers"
---

<p>Whois – Perl extension to make queries to the whois servers</p> <h2>SYNOPSIS</h2>
<pre><code>  use Whois;
 
  $whois = new Whois('Host' =&gt; 'whois.ripe.net');
 
 die("Failed to create object") unless(ref($whois));
 
 die($whois-&gt;GetError()) if($whois-&gt;GetError());
 
 if($whois-&gt;Query("BAT-RIPE")) {
    printf("Query error: %s\n", $whois-&gt;GetError());
    exit;
 }
 
 my $result = $whois-&gt;GetResult();
 
 if($result) {
    print "$result\n";
 }
 else {
   printf("No results: %s\n", $whois-&gt;GetError());
 }
 
 $whois-&gt;Close();</code></pre><h2>DESCRIPTION</h2>
<p>Stub documentation for Whois was created by h2xs. It looks like the author of the extension was negligent enough to leave the stub unedited.</p>
<p>Blah blah blah.</p> <h2>AUTHOR</h2>
<p>Timur Bakeyev &lt;timur@ripe.net&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1).</p>
