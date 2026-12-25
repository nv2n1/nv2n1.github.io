---
title: "captype(1)"
name: "captype"
section: "1"
letter: "c"
url: "/docs/linux/man/1-captype/"
description: "captype – Prints the types of capture files"
---

<p>captype – Prints the types of capture files</p> <h2>SYNOPSIS</h2>
<p>captype &lt;infile&gt; ...</p><p>captype -h|--help</p><p>captype -v|--version</p><h2>DESCRIPTION</h2>
<p><b>Captype</b> is a program that opens one or more capture files and prints the capture file type of each &lt;<i>infile</i>&gt;.</p>
<p><b>Captype</b> is able to detect and read the same capture files that are supported by <b>Wireshark</b>. The input files don’t need a specific filename extension; the file format and an optional gzip, zstd or lz4 compression will be automatically detected. Near the beginning of the DESCRIPTION section of <a href="/docs/linux/man/1-wireshark/">wireshark</a>(1) or <i></i> &lt;https://www.wireshark.org/docs/man-pages/wireshark.html&gt; is a detailed description of the way <b>Wireshark</b> handles this, which is the same way <b>Captype</b> handles this.</p> <h2>OPTIONS</h2>
<p>-h|--help</p>
<p>Print the version number and options and exit.</p>
<p>-v|--version</p>
<p>Print the full version information and exit.</p> <h2>DIAGNOSTIC OPTIONS</h2>
<p>--log-level &lt;level&gt;</p>
<p>Set the active log level. Supported levels in lowest to highest order are &quot;noisy&quot;, &quot;debug&quot;, &quot;info&quot;, &quot;message&quot;, &quot;warning&quot;, &quot;critical&quot;, and &quot;error&quot;. Messages at each level and higher will be printed, for example &quot;warning&quot; prints &quot;warning&quot;, &quot;critical&quot;, and &quot;error&quot; messages and &quot;noisy&quot; prints all messages. Levels are case insensitive.</p>
<p>--log-fatal &lt;level&gt;</p>
<p>Abort the program if any messages are logged at the specified level or higher. For example, &quot;warning&quot; aborts on any &quot;warning&quot;, &quot;critical&quot;, or &quot;error&quot; messages.</p>
<p>--log-domains &lt;list&gt;</p>
<p>Only print messages for the specified log domains, e.g. &quot;GUI,Epan,sshdump&quot;. List of domains must be comma-separated. Can be negated with &quot;!&quot; as the first character (inverts the match).</p>
<p>--log-debug &lt;list&gt;</p>
<p>Force the specified domains to log at the &quot;debug&quot; level. List of domains must be comma-separated. Can be negated with &quot;!&quot; as the first character (inverts the match).</p>
<p>--log-noisy &lt;list&gt;</p>
<p>Force the specified domains to log at the &quot;noisy&quot; level. List of domains must be comma-separated. Can be negated with &quot;!&quot; as the first character (inverts the match).</p>
<p>--log-fatal-domains &lt;list&gt;</p>
<p>Abort the program if any messages are logged for the specified log domains. List of domains must be comma-separated.</p>
<p>--log-file &lt;path&gt;</p>
<p>Write log messages and stderr output to the specified file.</p> <h2>SEE ALSO</h2>
<p>pcap(3), <a href="/docs/linux/man/1-wireshark/">wireshark</a>(1), <a href="/docs/linux/man/1-mergecap/">mergecap</a>(1), <a href="/docs/linux/man/1-editcap/">editcap</a>(1), <a href="/docs/linux/man/1-tshark/">tshark</a>(1), <a href="/docs/linux/man/1-dumpcap/">dumpcap</a>(1), <a href="/docs/linux/man/1-capinfos/">capinfos</a>(1), <a href="/docs/linux/man/7-pcap-filter/">pcap-filter</a>(7) or <a href="/docs/linux/man/8-tcpdump/">tcpdump</a>(8)</p> <h2>NOTES</h2>
<p><b>Captype</b> is part of the <b>Wireshark</b> distribution. The latest version of <b>Wireshark</b> can be found at <i></i> &lt;https://www.wireshark.org&gt;.</p>
<p>HTML versions of the Wireshark project man pages are available at <i></i> &lt;https://www.wireshark.org/docs/man-pages&gt;.</p> <h2>AUTHORS</h2>
<p><b>Original Author</b> <br/> Ian Schorr &lt;ian[AT]ianschorr.com&gt;</p>
<p><b>Contributors</b> <br/> Gerald Combs &lt;gerald[AT]wireshark.org&gt; <br/> Jim Young &lt;jyoung[AT]gsu.edu&gt;</p>
