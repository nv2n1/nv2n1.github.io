---

title: "aggregate(1)"
name: "aggregate"
section: "1"
letter: "a"
url: "/docs/linux/man/1-aggregate/"
description: "aggregate – optimise a list of route prefixes to help make nice short filters"
---

<p><b>aggregate</b> - optimise a list of route prefixes to help make nice short filters</p>
 <h2>SYNOPSIS</h2>
<pre><code>aggregate [-m max-length] [-o max-opt-length] [-p default-length] [-q] [-t] [-v]</code></pre><h2>DESCRIPTION</h2>
<p>Takes a list of prefixes in conventional format on stdin, and performs two optimisations to attempt to reduce the length of the prefix list.</p>
<p>The first optimisation is to remove any supplied prefixes which are superfluous because they are already included in another supplied prefix. For example, 203.97.2.0/24 would be removed if 203.97.0.0/17 was also supplied.</p>
<p>The second optimisation identifies adjacent prefixes that can be combined under a single, shorter-length prefix. For example, 203.97.2.0/24 and 203.97.3.0/24 can be combined into the single prefix 203.97.2.0/23.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-m max-length</b></dt> 
<dd>Sets the maximum prefix length for entries read from stdin <i>max_length</i> bits. The default is 32. Prefixes with longer lengths will be discarded prior to processing.  </dd> 
<dt><b>-o max-opt-length</b></dt> 
<dd>Sets the maximum prefix length for optimisation to <i>max-opt-length</i> bits. The default is 32. Prefixes with longer lengths will not be subject to optimisation.  </dd> 
<dt><b>-p default-length</b></dt> 
<dd>Sets the default prefix length. There is no default; without this option a prefix without a mask length is treated as invalid. Use <b>-p 32 -m 32 -o 32</b> to aggregate a list of host routes specified as bare addresses, for example.  </dd> 
<dt><b>-q</b></dt> 
<dd>Sets quiet mode -- instructs <b>aggregate</b> never to generate warning messages or other output on stderr.  </dd> 
<dt><b>-t</b></dt> 
<dd>Silently truncate prefixes that seem to have an inconsistent prefix: e.g. an input prefix 203.97.2.226/24 would be truncated to 203.97.2.0/24. Without this option an input prefix 203.97.2.226/24 would not be accepted, and a warning about the inconsistent mask would be generated.  </dd> 
<dt><b>-v</b></dt> 
<dd>Sets verbose mode. This changes the output format to display the source line number that the prefix was obtained from, together with a preceding &quot;-&quot; to indicate a route that can be suppressed, or a &quot;+&quot; to indicate a shorter-prefix aggregate that was added by <b>aggregate</b> as an adjacency optimisation. Note that verbose output continues even if -q is selected.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<p><b>Aggregate</b> exits 0 on success, and &gt;0 if an error occurs.</p>
 <h2>EXAMPLES</h2>
<p>The following list of prefixes:</p>
<p> <br/> <b> 193.58.204.0/22</b> <br/> <b> 193.58.208.0/22</b> <br/> <b> 193.193.160.0/22</b> <br/> <b> 193.193.168.0/22</b> <br/> <b> 193.243.164.0/22</b> <br/> <b> 194.126.128.0/22</b> <br/> <b> 194.126.132.0/22</b> <br/> <b> 194.126.134.0/23</b> <br/> <b> 194.151.128.0/19</b> <br/> <b> 195.42.240.0/21</b> <br/> <b> 195.240.0.0/16</b> <br/> <b> 195.241.0.0/16</b></p>
<p>is optimised as followed by <b>aggregate</b> (output shown using the <i>-v</i> flag):</p>
<p> <br/> <b> aggregate: maximum prefix length permitted will be 24</b> <br/> <b> [ 0] + 193.58.204.0/21</b> <br/> <b> [ 1] - 193.58.204.0/22</b> <br/> <b> [ 2] - 193.58.208.0/22</b> <br/> <b> [ 3] 193.193.160.0/22</b> <br/> <b> [ 4] 193.193.168.0/22</b> <br/> <b> [ 5] 193.243.164.0/22</b> <br/> <b> [ 0] + 194.126.128.0/21</b> <br/> <b> [ 6] - 194.126.128.0/22</b> <br/> <b> [ 7] - 194.126.132.0/22</b> <br/> <b> [ 8] - 194.126.134.0/23</b> <br/> <b> [ 9] 194.151.128.0/19</b> <br/> <b> [ 10] 195.42.240.0/21</b> <br/> <b> [ 0] + 195.240.0.0/15</b> <br/> <b> [ 11] - 195.240.0.0/16</b> <br/> <b> [ 12] - 195.241.0.0/16</b></p>
<p>Note that 193.58.204.0/22 and 193.58.208.0/22 were combined under the single prefix 193.58.204.0/21, and 194.126.134.0/23 was suppressed because it was included in 194.126.132.0/22. The number in square brackets at the beginning of each line indicates the original line number, or zero for new prefixes that were introduced by <b>aggregate.</b></p>
<p>The output without the <i>-v</i> flag is as follows:</p>
<p> <br/> <b> 193.58.204.0/21</b> <br/> <b> 193.193.160.0/22</b> <br/> <b> 193.193.168.0/22</b> <br/> <b> 193.243.164.0/22</b> <br/> <b> 194.126.128.0/21</b> <br/> <b> 194.151.128.0/19</b> <br/> <b> 195.42.240.0/21</b> <br/> <b> 195.240.0.0/15</b></p>
 <h2>NOTES</h2>
<p><b>Aggregate</b> also understands the <i>a8</i><b>.</b><i>b8</i><b>.</b><i>c16</i> and <i>a8</i><b>.</b><i>b24</i> formats: the address <b>10.1.2.3</b> is equivalent to <b>10.1.515</b> and <b>10.66051</b>.</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-aggregate-ios/">aggregate-ios</a>(1)</p>
 <h2>HISTORY</h2>
<p><b>Aggregate</b> was written by Joe Abley &lt;jabley@mfnx.net&gt;, and has been reasonably well tested. It is suitable for reducing customer prefix filters for production use without extensive hand-proving of results.</p>

<p>Autoconf bits were donated by Michael Shields &lt;michael.shields@mfn.com&gt;. The <b>-t</b> option was suggested by Robin Johnson &lt;robbat2@fermi.orbis-terrarum.net&gt;, and the treatment of leading zeros on octet parsing was changed following comments from Arnold Nipper &lt;arnold@nipper.de&gt;.</p>

<p>An early version of <b>aggregate</b> would attempt to combine adjacent prefixes regardless of whether the first prefix lay on an appropriate bit boundary or not (pointed out with great restraint by Robert Noland &lt;rnoland@2hip.net&gt;).</p>
 <h2>BUGS</h2>
<p>Common unix parsing of IPv4 addresses understands the representation of individual octets in octal or hexadecimal, following a &quot;0&quot; or &quot;0x&quot; prefix, respectively. That convention has been deliberately disabled here, since resources such as the IRR do not follow the convention, and confusion can result.</p>

<p>For extremely sensitive applications, judicious use of the <i>-v</i> option together with a pencil and paper is probably advisable.</p>
