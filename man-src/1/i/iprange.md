---
title: "iprange(1)"
name: "iprange"
section: "1"
letter: "i"
url: "/docs/linux/man/1-iprange/"
description: "iprange – manage IP ranges"
---

<p>iprange – manage IP ranges</p> <h2>SYNOPSIS</h2>
<pre><code>iprange [options] file1 file2 file3 ...</code></pre><h2>DESCRIPTION</h2>
<p>iprange manages IP ranges</p> <h2>OPTIONS</h2>
<p>multiple options are aliases</p> <h3>CIDR output modes:</h3>
<p><b>--optimize</b></p>
<p><b>--combine</b></p>
<p><b>--merge</b></p>
<p><b>--union</b></p>
<p><b>-J</b></p>
<dl> 
 
<dd>&gt; MERGE mode (the default)</dd> 
 
<dd>Returns all IPs found on all files. The resulting set is sorted.</dd>
</dl>
<p><b>--common</b></p>
<p><b>--intersect</b></p>
<dl> 
 
<dd>&gt; COMMON mode</dd> 
 
<dd>Intersect all files to find their common IPs. The resulting set is sorted.</dd>
</dl>
<p><b>--except</b></p>
<p><b>--exclude-next</b></p>
<dl> 
 
<dd>&gt; EXCEPT mode</dd> 
 
<dd>Here is how it works: (1) merge all files before this parameter (ipset A); (2) remove all IPs found in the files after this parameter, from ipset A and print what remains. The resulting set is sorted.</dd>
</dl>
<p><b>--diff</b></p>
<p><b>--diff-next</b></p>
<dl> 
 
<dd>&gt; DIFF mode</dd> 
 
<dd>Here is how it works: (1) merge all files before this parameter (ipset A); (2) merge all files after this parameter (ipset B); (3) print all differences between A and B, i.e IPs found is either A or B, but not both. The resulting set is sorted. When there are differences between A and B, iprange exits with 1, with 0 otherwise.</dd>
</dl>
<p><b>--ipset-reduce</b> PERCENT</p>
<p><b>--reduce-factor</b> PERCENT</p>
<dl> 
 
<dd>&gt; IPSET REDUCE mode</dd> 
 
<dd>Merge all files and print the merged set, but try to reduce the number of prefixes (subnets) found, while allowing some increase in entries. The PERCENT is how much percent to allow increase on the number of entries in order to reduce the prefixes (subnets) (the internal default PERCENT is 20). Use <b>-v</b> to see exactly what it does. The resulting set is sorted.</dd>
</dl>
<p><b>--ipset-reduce-entries</b> ENTRIES</p>
<p><b>--reduce-entries</b> ENTRIES</p>
<dl> 
 
<dd>&gt; IPSET REDUCE mode</dd> 
 
<dd>Allow increasing the entries above PERCENT, if they are below ENTRIES (the internal default ENTRIES is 16384).</dd>
</dl> <h3>CSV output modes:</h3>
<p><b>--compare</b></p>
<dl> 
 
<dd>&gt; COMPARE ALL mode</dd> 
 
<dd>Compare all files with all other files. Add <b>--header</b> to get the CSV header too.</dd>
</dl>
<p><b>--compare-first</b></p>
<dl> 
 
<dd>&gt; COMPARE FIRST mode</dd> 
 
<dd>Compare the first file with all other files. Add <b>--header</b> to get the CSV header too.</dd>
</dl>
<p><b>--compare-next</b></p>
<dl> 
 
<dd>&gt; COMPARE NEXT mode</dd> 
 
<dd>Compare all the files that appear before this parameter, to all files that appear after this parameter. Add <b>--header</b> to get the CSV header too.</dd>
</dl>
<p><b>--count-unique</b></p>
<p><b>-C</b></p>
<dl> 
 
<dd>&gt; COUNT UNIQUE mode</dd> 
 
<dd>Merge all files and print its counts. Add <b>--header</b> to get the CSV header too.</dd>
</dl>
<p><b>--count-unique-all</b></p>
<dl> 
 
<dd>&gt; COUNT UNIQUE ALL mode</dd> 
 
<dd>Print counts for each file. Add <b>--header</b> to get the CSV header too.</dd>
</dl> <h3>Controlling input:</h3>
<p><b>--dont-fix-network</b></p>
<dl> 
 
<dd>By default, the network address of all CIDRs is used (i.e., 1.1.1.17/24 is read as 1.1.1.0/24): this option disables this feature (i.e., 1.1.1.17/24 is read as 1.1.1.17-1.1.1.255).</dd>
</dl>
<p><b>--default-prefix</b> PREFIX</p>
<p><b>-p</b> PREFIX</p>
<dl> 
 
<dd>Set the default prefix for all IPs without mask (the default is 32).</dd>
</dl> <h3>Controlling CIDR output:</h3>
<p><b>--min-prefix</b> N</p>
<dl> 
 
<dd>Do not generate prefixes larger than N, i.e., if N is 24 then <i>/24</i> to <i>/32</i> entries will be generated (a <i>/16</i> network will be generated using multiple <i>/24</i> networks). This is useful to optimize netfilter/iptables ipsets where each different prefix increases the lookup time for each packet whereas the number of entries in the ipset do not affect its performance. With this setting more entries will be produced to accomplish the same match. WARNING: misuse of this parameter can create a large number of entries in the generated set.</dd>
</dl>
<p><b>--prefixes</b> N,N,N, ...</p>
<dl> 
 
<dd>Enable only the given prefixes to express all CIDRs; prefix 32 is always enabled. WARNING: misuse of this parameter can create a large number of entries in the generated set.</dd>
</dl>
<p><b>--print-ranges</b></p>
<p><b>-j</b></p>
<dl> 
 
<dd>Print IP ranges (A.A.A.A-B.B.B.B) (the default is to print CIDRs (A.A.A.A/B)). It only applies when the output is not CSV.</dd>
</dl>
<p><b>--print-single-ips</b></p>
<p><b>-1</b></p>
<dl> 
 
<dd>Print single IPs; this can produce large output (the default is to print CIDRs (A.A.A.A/B)). It only applies when the output is not CSV.</dd>
</dl>
<p><b>--print-binary</b></p>
<dl> 
 
<dd>Print binary data: this is the fastest way to print a large ipset. The result can be read by iprange on the same architecture (no conversion of endianness).</dd>
</dl>
<p><b>--print-prefix</b> STRING</p>
<dl> 
 
<dd>Print STRING before each IP, range or CIDR. This sets both <b>--print-prefix-ips</b> and <b>--print-prefix-nets</b> .</dd>
</dl>
<p><b>--print-prefix-ips</b> STRING</p>
<dl> 
 
<dd>Print STRING before each single IP: useful for entering single IPs to a different ipset than the networks.</dd>
</dl>
<p><b>--print-prefix-nets</b> STRING</p>
<dl> 
 
<dd>Print STRING before each range or CIDR: useful for entering sunbets to a different ipset than single IPs.</dd>
</dl>
<p><b>--print-suffix</b> STRING</p>
<dl> 
 
<dd>Print STRING after each IP, range or CIDR. This sets both <b>--print-suffix-ips</b> and <b>--print-suffix-nets</b> .</dd>
</dl>
<p><b>--print-suffix-ips</b> STRING</p>
<dl> 
 
<dd>Print STRING after each single IP: useful for giving single IPs different ipset options.</dd>
</dl>
<p><b>--print-suffix-nets</b> STRING</p>
<dl> 
 
<dd>Print STRING after each range or CIDR: useful for giving subnets different ipset options.</dd>
</dl>
<p><b>--quiet</b></p>
<dl> 
 
<dd>Do not print the actual ipset. Can only be used in DIFF mode.</dd>
</dl> <h3>Controlling CSV output:</h3>
<p><b>--header</b></p>
<dl> 
 
<dd>When the output is CSV, print the header line (the default is to not print the header line).</dd>
</dl> <h3>Controlling DNS resolution:</h3>
<p><b>--dns-threads</b> NUMBER</p>
<dl> 
 
<dd>The number of parallel DNS queries to execute when the input files contain hostnames (the default is 5).</dd>
</dl>
<p><b>--dns-silent</b></p>
<dl> 
 
<dd>Do not print DNS resolution errors (the default is to print all DNS related errors).</dd>
</dl>
<p><b>--dns-progress</b></p>
<dl> 
 
<dd>Print DNS resolution progress bar.</dd>
</dl> <h3>Other options:</h3>
<p><b>--has-compare</b></p>
<p><b>--has-reduce</b></p>
<dl> 
 
<dd>Exits with 0, other versions of iprange will exit with 1. Use this option in scripts to find if this version of iprange is present in a system.</dd>
</dl>
<p><b>-v</b></p>
<dl> 
 
<dd>Be verbose on stderr.</dd>
</dl> <h3>Getting help:</h3>
<p><b>--version</b></p>
<dl> 
 
<dd>Print version and exit.</dd>
</dl>
<p><b>--help</b></p>
<p><b>-h</b></p>
<dl> 
 
<dd>Print this message and exit.</dd>
</dl> <h2>FILES</h2> <h3>Input files:</h3>
<dl> 
 
<dd>&gt; fileN</dd> 
 
<dd>A filename or - for stdin. Each filename can be followed by [as NAME] to change its name in the CSV output. If no filename is given, stdin is assumed.</dd> 
 
<dd>Files may contain any or all of the following: (1) comments starting with hashes (#) or semicolons (;); (2) one IP per line (without mask); (3) a CIDR per line (A.A.A.A/B); (4) an IP range per line (A.A.A.A - B.B.B.B); (5) a CIDR range per line (A.A.A.A/B - C.C.C.C/D); the range is calculated as the network address of A.A.A.A/B to the broadcast address of C.C.C.C/D (this is affected by <b>--dont-fix-network</b>); (6) CIDRs can be given in either prefix or netmask format in all cases (including ranges); (7) one hostname per line, to be resolved with DNS (if the IP resolves to multiple IPs, all of them will be added to the ipset) hostnames cannot be given as ranges; (8) spaces and empty lines are ignored.</dd> 
 
<dd>Any number of files can be given.</dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright © 2015-2017 Costa Tsaousis for FireHOL (Refactored and extended) <br/> Copyright © 2004 Paul Townsend (Adapted) <br/> Copyright © 2003 Gabriel L. Somlo (Original)</p>
<p>License: GPLv2+: GNU GPL version 2 or later &lt;http://gnu.org/licenses/gpl2.html&gt;. This program comes with ABSOLUTELY NO WARRANTY; This is free software, and you are welcome to redistribute it under certain conditions; See COPYING distributed in the source for details.</p>
