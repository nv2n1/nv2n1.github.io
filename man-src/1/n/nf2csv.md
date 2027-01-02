---
title: "nf2csv(1)"
name: "nf2csv"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nf2csv/"
description: "nf2csv – iptables to CSV data"
---

<p><b>nf2csv</b> - iptables to CSV data</p> <h2>SYNOPSIS</h2>
<pre><code>nf2csv [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>nf2csv</b> Parses iptables log messages and generates comma-separate value formatted data. This is useful to provide input to the <b>AfterGlow</b> project (see http://afterglow.sourceforge.net) so iptables logs can be visualized graphically. An interesting application of <b>nf2csv</b> and <b>AfterGlow</b> is to parse and visualize the iptables logfiles made available by the Honeynet project in their Scan of the Month challenges. The Scan30 and Scan34 challenges (see http://www.honeynet.org/scans/scan30/ and http://www.honeynet.org/scans/scan34/) contain extensive iptables logfiles, and some graphical representations of these can be viewed here: http://www.cipherdyne.org/psad/honeynet/. The <b>psad</b> program also has the ability to generate CSV data from iptables logs with its <i>--CSV</i> mode.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b>, <b>--fields &lt;tokens&gt;</b></dt> 
<dd>Specify the set of fields that should be printed from iptables log messages. The most common usage of this argument is <b>SRC DST DPT</b> to print the source and destination IP addresses, followed by the destination port number. Available fields to print include: SRC, SPT, DST, DPT, PROTO, LEN, IN, TOS, TTL, SEQ, ID, TYPE, CODE (and these can also be referred to as src, dst, sp, dp, proto, ip_len, intf, tos, and ttl). There are several additional fields that are not given specific tags within iptables log messages, and these can be included by specifying one of the following: flags, top_opts, ip_opts, chain, log_prefix, frag_bit, src_mac, dst_mac, and udp_len. Each of these fields accepts a search criteria in the form of a numeric comparison, string match, or IP match. See the EXAMPLES section below for more information.</dd> 
<dt><b>-u</b>, <b>--unique-lines</b></dt> 
<dd>Only print unique output lines. This can drastically reduce the output of <b>nf2csv</b> depending on the characteristics of the iptables logfile that is being parsed.</dd> 
<dt><b>-m</b>, <b>--max-lines &lt;num&gt;</b></dt> 
<dd>Specify the maximum number of output lines <b>nf2csv</b> will generate. This is useful for providing a limited set of data to AfterGlow in order to make visualizations more clear and less cluttered.</dd> 
<dt><b>-r</b>, <b>--regex &lt;regex&gt;</b></dt> 
<dd>Specify a regular expression that must match against the entire iptables log message in order for it to be included within the CSV output. This allows log messages to be included from the output with all of the flexibility of regular expressions. See the EXAMPLES section below for more information.</dd> 
<dt><b>-n</b>, <b>--neg-regex &lt;regex&gt;</b></dt> 
<dd>Specify a regular expression that must not match against the iptables log message in order for it to be included within the CSV output. This allows log messages to be excluded from the output with all of the flexibility of regular expressions. See the EXAMPLES section below for more information.</dd> 
<dt><b>-s</b>, <b>--start-line &lt;line&gt;</b></dt> 
<dd>Specify the starting line where <b>nf2csv</b> begins to process iptables log data. If you are processing a huge file with thousands of iptables log messages this option can be useful to parse a specific chunk of this data. Also see the <i>--end-line</i> option below.</dd> 
<dt><b>-e</b>, <b>--end-line &lt;line&gt;</b></dt> 
<dd>Specify the last line of iptables log data that <b>nf2csv</b> will parse.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following examples illustrate the command line arguments that could be supplied to <b>nf2csv</b> in a few situations:</p>
<p>Print source and destination IP addresses and the destination port number:</p>
<p><b>$ nfcsv -f src dst dp</b></p>
<p>Same as above, but now require that the source IP come from the 11.11.11.0/24 subnet:</p>
<p><b>$ nfcsv -f src:11.11.11.0/24 dst dp</b></p>
<p>Display instances of the MyDoom worm:</p>
<p><b>$ nfcsv -f src dst dp:3127</b></p>
<p>Display packets that have low TTL values:</p>
<p><b>$ nfcsv -f src dst ttl:&lt;10</b></p>
<p>Display all traffic to or from the host 11.11.11.67 (this sets up an OR condition between the src and dst fields):</p>
<p><b>$ nfcsv -f src dst dp -r 11.11.11.67</b></p>
<p>Display likely instances of Window Messenger popup spam attempts (note the use of the --regex argument to require minimal lengths on the UDP length field and source port, but the output contains the destination port of 1026):</p>
<p><b>$ nfcsv -f src dst dp -r SPT={4}.*LEN=[4-9]{2}</b></p> <h2>SEE ALSO</h2>
<p><b>psad</b>(8)</p> <h2>AUTHOR</h2>
<p>Michael Rash &lt;mbr@cipherdyne.org&gt;</p> <h2>BUGS</h2>
<p>Send bug reports to mbr@cipherdyne.org. Suggestions and/or comments are always welcome as well.</p> <h2>DISTRIBUTION</h2>
<p><b>nf2csv</b> is distributed with the psad project (http://www.cipherdyne.org/psad/) under the GNU General Public License (GPL), and the latest version may be downloaded from <b>http://www.cipherdyne.org/</b></p>
