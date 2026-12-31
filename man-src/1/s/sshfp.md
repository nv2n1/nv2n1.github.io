---

title: "sshfp(1)"
name: "sshfp"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sshfp/"
description: "sshfp – Generate SSHFP DNS records from knownhosts files or ssh-keyscan"
---

<p>sshfp – Generate SSHFP DNS records from knownhosts files or ssh-keyscan</p> <h2>SYNTAX</h2>
<p>sshfp [<b>-k</b> &lt;<i>knownhosts_file</i>&gt;] [<b>-d</b>] [<b>-a</b>] [<b>-t</b> &lt;algo&gt;] [<b>--digest</b> &lt;digest&gt;] [&lt;<i>host1</i>&gt; [<i>host2 ...]</i>]</p>
<p>sshfp <b>-s</b> [<b>-p</b> &lt;<i>port</i>&gt;] [<b>-d</b>] [<b>-a</b>] [<b>-t</b> &lt;algo&gt;] [<b>--digest</b> &lt;digest&gt;] [<b>-n</b> &lt;<i>nameserver</i>&gt;] &lt;<i>domain1</i>&gt; [<i>domain2</i>] &lt;<i>host1</i>&gt; [<i>host2 ...</i>]</p> <h2>DESCRIPTION</h2>
<p>sshfp generates RFC-4255 SSHFP DNS records based on the public keys stored in a known_hosts file, which implies the user has previously trusted this key, or public keys can be obtained by using ssh-keyscan (1). Using ssh-keyscan (1) implies a secure path to connect to the hosts being scanned. It also implies a trust in the DNS to obtain the IP address of the hostname to be scanned. If the nameserver of the domain allows zone transfers (AXFR), an entire domain can be processed for all its A records.</p> <h2>OPTIONS</h2>
<p><b>-s / --scan</b> &lt;<i>hostname1</i>&gt; [hostname2 ...]</p>
<p>Scan hosts or domain for public SSH keys using ssh-keyscan.</p>
<p><b>-k / --knownhosts &lt;</b><i>knownhosts_file</i><i>&gt; &lt;</i><i>hostname1</i><i>&gt; [hostname2 ...]</i></p>
<p>Obtain public SSH keys from a known_hosts file. Defaults to using ~/.ssh/known_hosts.</p>
<p><b>-a / --all</b></p>
<p>Scan all hosts in the known_hosts file when used with -k. When used with -s, it will attempt a zone transfer (AXFR) to obtain all A records in the domain specified.</p>
<p><b>-d / --trailing-dot</b></p>
<p>Add a trailing dot to the hostname in the SSHFP records. It is not possible to determine whether a known_hosts or dns query is for a FQDN (eg www.redhat.com) or not (eg www) or not (unless -d domainname -a is used, in which case a trailing dot is always appended). Non-FQDN get their domainname appended through /etc/resolv.conf These non-FQDN will happen when using a non-FQDN (eg sshfp -k www) or known_hosts entries obtained by running ssh www.sub where .domain.com is implied. When -d is used, all hostnames not ending with a dot, that at least contain two parts in their hostname (eg www.sub but not www get a trailing dot. Note that the output of sshfp can also just be manually edited for trailing dots.</p>
<p><b>--digest</b> &lt;<i>digest</i>&gt;</p>
<p>Fingerprint hash function (may be specified more than once, default sha1,sha256).</p>
<p><b>-n / --nameserver</b> &lt;<i>nameserver</i>&gt;</p>
<p>Nameserver to use for AXFR (only valid with -s -a).</p>
<p><b>-o / --output</b> &lt;<i>filename</i>&gt;</p>
<p>Write to filename instead of stdout.</p>
<p><b>-p / --port</b> &lt;<i>portnumber</i>&gt;</p>
<p>Use portnumber for scanning. Note that portnumbers do NOT appear in SSHFP records.</p>
<p><b>-h / --help</b></p>
<p>Output help information and exit.</p>
<p><b>-T / --timeout</b> &lt;<i>seconds</i>&gt;</p>
<p>Scanning timeout, in seconds (default 5).</p>
<p><b>-t / --type</b> &lt;<i>algo</i>&gt;</p>
<p>Key type to fetch (may be specified more than once, default rsa,ecdsa,ed25519,dsa,xmss).</p>
<p><b>-v / --version</b></p>
<p>Output version information and exit.</p>
<p><b>-q / --quiet</b></p>
<p>Output less miscellany to stderr.</p> <h2>FILES</h2>
<p>~/.ssh/known_hosts</p> <h2>REQUIREMENTS</h2>
<p>sshfp requires python-dns (<b>http://www.pythondns.org</b>)</p>
<p>Fedora: yum install python-dns</p>
<p>Debian: apt-get install python-dnspython</p> <h2>BUGS</h2>
<p>if a domain contains non-working glue A records, then ssh-keyscan aborts instead of skipping the single broken entry.</p>
<p>This program can look up hashed hostnames in a known_hosts file if a recent-enough ssh-keygen is present</p> <h2>EXAMPLES</h2>
<p>typical usage:</p>
<p>sshfp (implies -k -a)</p>
<p>sshfp -a -d (implies -k)</p>
<p>sshfp -k bofh.nohats.ca (from known_hosts)</p>
<p>sshfp -s bofh.nohats.ca (from a scan to the host)</p>
<p>sshfp -k ~paul/.ssh/known_hosts bofh.nohats.ca www.openswan.org -o /tmp/mysshfp.txt</p>
<p>sshfp -a -d -d nohats.ca -n ns0.nohats.ca &gt;&gt; /var/named/primary/nohats.ca</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ssh-keyscan/">ssh-keyscan</a></b>(1) <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1) <b><a href="/docs/linux/man/1-tlsa/">tlsa</a></b>(1) and RFC-4255</p> <h2>AUTHORS</h2>
<p>Paul Wouters &lt;pwouters@redhat.com&gt;, Jacob Appelbaum &lt;jacob@appelbaum.net&gt;, James Brown &lt;jbrown@yelp.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2006-2010 Xelerance Corporation</p>
<p>Copyright 2012 Paul Wouters</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version. See &lt;<b>http://www.fsf.org/copyleft/gpl.txt</b>&gt;.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License (file COPYING in the distribution) for more details.</p>
