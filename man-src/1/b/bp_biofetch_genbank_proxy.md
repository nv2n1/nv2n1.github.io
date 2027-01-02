---
title: "bp_biofetch_genbank_proxy(1)"
name: "bp_biofetch_genbank_proxy"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bp_biofetch_genbank_proxy/"
description: "bp_biofetch_genbank_proxy.pl – Caching BioFetch-compatible web proxy for GenBank"
---

<p>bp_biofetch_genbank_proxy.pl – Caching BioFetch-compatible web proxy for GenBank</p> <h2>SYNOPSIS</h2>
<pre><code>  Install in cgi-bin directory of a Web server.  Stand back.</code></pre><h2>DESCRIPTION</h2>
<p>This CGI script acts as the server side of the BioFetch protocol as described in http://obda.open-bio.org/Specs/. It provides two database access services, one for data source &quot;genbank&quot; (nucleotide entries) and the other for data source &quot;genpep&quot; (protein entries).</p>
<p>This script works by forwarding its requests to NCBI's eutils script, which lives at https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi. It then reformats the output according to the BioFetch format so the sequences can be processed and returned by the Bio::DB::BioFetch module. Returned entries are temporarily cached on the Web server's file system, allowing frequently-accessed entries to be retrieved without another round trip to NCBI.</p> <h3>INSTALLATION</h3>
<p>You must have the following installed in order to run this script:</p>

<pre>   1) perl
   2) the perl modules LWP and Cache::FileCache
   3) a web server (Apache recommended)
</pre>
<p>To install this script, copy it into the web server's cgi-bin directory. You might want to shorten its name; &quot;dbfetch&quot; is recommended.</p>
<p>There are several constants located at the top of the script that you may want to adjust. These are:</p>
<p>CACHE_LOCATION</p>
<p>This is the location on the filesystem where the cached files will be located. The default is /usr/tmp/dbfetch_cache.</p>
<p>MAX_SIZE</p>
<p>This is the maximum size that the cache can grow to. When the cache exceeds this size older entries will be deleted automatically. The default setting is 100,000,000 bytes (100 MB).</p>
<p>EXPIRATION</p>
<p>Entries that haven't been accessed in this length of time will be removed from the cache. The default is 1 week.</p>
<p>PURGE</p>
<p>This constant specifies how often the cache will be purged for older entries. The default is 1 hour.</p> <h2>TESTING</h2>
<p>To see if this script is performing as expected, you may test it with this script:</p>

<pre> use Bio::DB::BioFetch;
 my $db = Bio::DB::BioFetch-&gt;new(-baseaddress=&gt;'http://localhost/cgi-bin/dbfetch',
                                 -format     =&gt;'genbank',
                                 -db         =&gt;'genbank');
 my $seq = $db-&gt;get_Seq_by_id('DDU63596');
 print $seq-&gt;seq,&quot;\n&quot;;
</pre>
<p>This should print out a DNA sequence.</p> <h2>SEE ALSO</h2>
<p>Bio::DB::BioFetch, Bio::DB::Registry</p> <h2>AUTHOR</h2>
<p>Lincoln Stein, &lt;lstein-at-cshl.org&gt;</p>
<p>Copyright (c) 2003 Cold Spring Harbor Laboratory</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See DISCLAIMER.txt for disclaimers of warranty.</p>
