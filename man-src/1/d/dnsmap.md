---
title: "dnsmap(1)"
name: "dnsmap"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dnsmap/"
description: "dnsmap – scan for subdomains using bruteforcing techniques"
---

<p><b>dnsmap </b>- scan for subdomains using bruteforcing techniques <b></b></p> <h2>SYNOPSIS</h2>
<pre><code>dnsmap &lt;target-domain&gt; [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>dnsmap</b> scans a domain for common subdomains using a built-in or an external wordlist (if specified with <b>-w</b> option). The internal wordlist has around 1000 words in English and Spanish as ns1, firewall, servicios and smtp. So will be possible search for smtp.example.com inside example.com automatically. Results can be saved in CSV and human-readable format for further processing. <b>dnsmap</b> does NOT require root privileges to be run, and should NOT be run with such privileges for security reasons.</p>
<p><b>dnsmap</b> was originally released back in 2006 and was inspired by the fictional story &quot;The Thief No One Saw&quot; by Paul Craig, which can be found in the book &quot;Stealing the Network - How to 0wn the Box&quot;.</p>
<p><b>dnsmap</b> is mainly meant to be used by pentesters during the information gathering/enumeration phase of infrastructure security assessments. During the enumeration stage, the security consultant would typically discover the target company's IP netblocks, domain names, phone numbers, etc.</p>
<p>Subdomain bruteforcing is another technique that should be used in the enumeration stage, as it's especially useful when other domain enumeration techniques such as zone transfers don't work (is rare to see zone transfers being publicly allowed these days by the way).</p>
<p>Fun things that can happen:</p> <dl> 
<dt>1.</dt> 
<dd>Finding interesting remote access servers (e.g.: https://extranet.example.com).</dd> 
<dt>2.</dt> 
<dd>Finding badly configured and/or unpatched servers (e.g.: test.example.com).</dd> 
<dt>3.</dt> 
<dd>Finding new domain names which will allow you to map non-obvious/hard-to-find netblocks of your target organization (registry lookups - aka whois is your friend).</dd> 
<dt>4.</dt> 
<dd>Sometimes you find that some bruteforced subdomains resolve to internal IP addresses (RFC 1918). This is great as sometimes they are real up-to-date &quot;A&quot; records which means that it *is* possible to enumerate internal servers of a target organization from the Internet by only using standard DNS resolving (as opposed to zone transfers for instance).</dd> 
<dt>5.</dt> 
<dd>Discover embedded devices configured using Dynamic DNS services (e.g.: IP Cameras). This method is an alternative to finding devices via Google hacking techniques.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b><b>-w</b> &lt;wordlist-file&gt;</b></dt> 
<dd>Use an external wordlist instead of the built-in one. You can use programs as crunch or cupp to generate personalized wordlists.</dd> 
<dt><b><b>-r</b> &lt;regular-results-file&gt;</b></dt> 
<dd>Save results to a plain text file. If a file name isn't supplied, <b>dnsmap</b> will create an unique filename which includes the current timestamp. e.g.: dnsmap_example_com_br_2019_11_15_214812.txt. So, you can provide a directory name only, as <b>-r</b> /tmp.</dd> 
<dt><b><b>-c</b> &lt;csv-results-file&gt;</b></dt> 
<dd>Save results in CSV format in a file. If a file name isn't provided, <b>dnsmap</b> will create something as dnsmap_example_com_br_2019_11_15_220114.csv. This is a similar behaviour from <b>-r</b> option.</dd> 
<dt><b><b>-d</b> &lt;delay-millisecs&gt;</b></dt> 
<dd>Limit of random delay in milliseconds between successive queries. Delay value is a maximum random value. e.g. if you enter 1000, each DNS request will be delayed a *maximum* of 1 second. By default, <b>dnsmap</b> uses a value of 10 milliseconds of maximum delay between DNS lookups. It is recommended to use the <b>-d</b> (delay in milliseconds) option in cases where <b>dnsmap</b> is interfering with your online experience. i.e.: killing your bandwidth. If used, delay must be between 1 and 300000 milliseconds (5 minutes).</dd> 
<dt><b><b>-i</b> &lt;ips-to-ignore&gt;</b></dt> 
<dd>IP addresses to ignore in the results (useful if you get obtaining false positives). Use commas without spaces to separate the IP addresses. The maximum number of IPs to filter is 5. Example: 203.0.113.10,198.51.199.65</dd>
</dl> <h2>INTERNAL WORDLIST</h2>
<p>The built-in wordlist is defined in src/dnsmap.h file. If needed, see the file to know all words.</p> <h2>EXAMPLES</h2>
<p>Subdomain bruteforcing using <b>dnsmap</b>'s built-in wordlist:</p>

<pre>    $ dnsmap example.com
</pre><p>Subdomain bruteforcing using a user-supplied wordlist:</p>
<pre>    $ dnsmap example.com -w wordlist.txt
</pre><p>Subdomain bruteforcing using the built-in wordlist and saving the results to /tmp/ :</p>
<pre>    $ dnsmap example.com -r /tmp
</pre><p>Example of subdomain bruteforcing using the built-in wordlist, saving the results to /tmp/, and waiting a random maximum of 300 milliseconds between each request:</p>
<pre>    $ dnsmap example.com -r /tmp/ -d 300
</pre><p>Subdomain bruteforcing with 0.8 seconds delay, saving results in regular and CSV format, filtering 2 user-provided IP and using a user-supplied wordlist:</p>
<pre>    $ dnsmap example.com -d 800 -r /tmp/ -c /tmp/ -i 10.55.206.154,10.55.24.100 -w ./wordlist_TLAs.txt
</pre> <h2>BUGS</h2>
<p>Currently, <b>dnsmap</b> does not yet support parallel scanning and hence take quite a long time.</p>
<p>New bugs should be reported at https://github.com/resurrecting-open-source-projects/<b>dnsmap</b>/issues</p> <h2>SEE ALSO</h2>
<p><b>crunch</b>(1), <b>cupp</b>(1), <b>dnsmap-bulk</b>(1)</p> <h2>AUTHOR</h2>
<p><b>dnsmap</b> was originally written by &quot;pagvac&quot; in 2006. Currently it is maintained by volunteers, inside <b>dnsmap</b> project, at https://github.com/resurrecting-open-source-projects/<b>dnsmap</b>/</p>
<p>This manpage was written by Joao Eriberto Mota Filho.</p>
