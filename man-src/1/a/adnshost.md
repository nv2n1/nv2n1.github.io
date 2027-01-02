---
title: "adnshost(1)"
name: "adnshost"
section: "1"
letter: "a"
url: "/docs/linux/man/1-adnshost/"
description: "adnshost – Asynchronous-capable DNS client utilities"
---

<p>adnshost – Asynchronous-capable DNS client utilities</p> <h2>DESCRIPTION</h2>
<p>usage: adnshost [global-opts] [query-opts] query-domain</p>
<dl> 
 
<dd>[[query-opts] query-domain ...]</dd> 
 
<dd>adnshost [global-opts] [query-opts] <b>-f</b>|--pipe</dd>
</dl> <h3>global binary options:</h3>
<dl> 
<dt>+e <b>--no-env</b></dt> 
<dd>Do not look at environment variables at all</dd> 
<dt><b>-f</b> <b>--pipe</b></dt> 
<dd>Read queries on stdin instead of using args</dd> 
<dt><b>-a</b> <b>--asynch</b></dt> 
<dd>Allow answers to be reordered</dd>
</dl> <h3>answer/error output format and destination (see below):</h3>
<dl> 
<dt><b>-Fs</b> <b>--fmt-simple</b></dt> 
<dd>Answers to stdout, errors as messages to stderr (default)</dd> 
<dt><b>-Fi</b> <b>--fmt-inline</b></dt> 
<dd>Answers and errors both to stdout in parseable format</dd> 
<dt><b>-Fa</b> <b>--fmt-asynch</b></dt> 
<dd>Fully-parseable output format (default for <b>--asynch</b>)</dd>
</dl> <h3>global verbosity level:</h3>
<dl> 
<dt><b>-Vq</b> <b>--quiet</b></dt> 
<dd>Do not print anything to stderr</dd> 
<dt><b>-Vn</b> <b>--no-quiet</b></dt> 
<dd>Report unexpected kinds of problem only (default)</dd> 
<dt><b>-Vd</b> <b>--debug</b></dt> 
<dd>Debugging mode</dd> 
<dt><b>--no-checkc</b></dt> 
<dd>Do not do for-developer consistency checks</dd> 
<dt><b>--checkc</b></dt> 
<dd>Do for-developer consistency checks</dd> 
<dt><b>--checkc-freq</b></dt> 
<dd>Do for-developer consistency checks very often</dd>
</dl> <h3>other global options:</h3>
<dl> 
<dt><b>--config</b> &lt;&lt;config-text&gt;&gt;</dt> 
<dd>Configuration to use instead of <i>/etc/resolv.conf</i></dd> 
<dt><b>--version</b></dt> 
<dd>Print version number</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage information</dd>
</dl> <h3>per-query options:</h3>
<dl> 
<dt><b>-t</b>&lt;type&gt; / <b>--type</b> &lt;type&gt;</dt> 
<dd>Query type (see below)</dd> 
<dt><b>-i</b>&lt;addr&gt; / <b>--ptr</b> &lt;addr&gt;</dt> 
<dd>Do reverse query (address -&gt; name lookup)</dd> 
<dt><b>--reverse</b> &lt;addr&gt; &lt;zone&gt;</dt> 
<dd>Lookup in in-addr-like `zone' (eg MAPS RBL)</dd>
</dl> <h3>per-query binary options:</h3>
<dl> 
<dt><b>-s</b> <b>--search</b></dt> 
<dd>Use the search list</dd> 
<dt><b>-Qq</b> <b>--qc-query</b></dt> 
<dd>Let query domains contain quote-requiring chars</dd> 
<dt><b>-Qa</b> <b>--qc-anshost</b></dt> 
<dd>Let hostnames in answers contain ...</dd> 
<dt>+Qc <b>--no-qc-cname</b></dt> 
<dd>Prevent CNAME target domains from containing ...</dd> 
<dt><b>-u</b> <b>--tcp</b></dt> 
<dd>Force use of a virtual circuit</dd> 
<dt>+Do <b>--no-show-owner</b></dt> 
<dd>Do not display owner name in output</dd> 
<dt>+Dt <b>--no-show-type</b></dt> 
<dd>Do not display RR type in output</dd> 
<dt>+Dc <b>--no-show-cname</b></dt> 
<dd>Do not display CNAME target in output</dd>
</dl> <h3>per-query TTL mode (NB TTL is minimum across all info in reply):</h3>
<dl> 
<dt><b>-Tt</b> <b>--ttl-ttl</b></dt> 
<dd>Show the TTL as a TTL</dd> 
<dt><b>-Ta</b> <b>--ttl-abs</b></dt> 
<dd>Show the TTL as a time_t when the data might expire</dd> 
<dt><b>-Tn</b> <b>--no-ttl</b></dt> 
<dd>Do not show the TTL (default)</dd>
</dl> <h3>per-query address family options (for `addr' etc.):</h3>
<dl> 
<dt><b>-A4</b> <b>----addr-ipv4-only</b></dt> 
<dd>Only return IPv4 addresses</dd> 
<dt><b>-A6</b> <b>----addr-ipv6-only</b></dt> 
<dd>Only return IPv6 addresses</dd> 
<dt><b>-Aa</b> <b>----addr-all</b></dt> 
<dd>Return all available addresses (default)</dd> 
<dt><b>-Am</b> <b>----addr-ipv6-mapped</b></dt> 
<dd>Return IPv4 addresses as IPv6-mapped</dd>
</dl> <h3>per-query CNAME handling mode:</h3>
<dl> 
<dt><b>-Cf</b> <b>--cname-reject</b></dt> 
<dd>Call it an error if a CNAME is found</dd> 
<dt><b>-Cl</b> <b>--cname-loose</b></dt> 
<dd>Allow references to CNAMEs in other RRs</dd> 
<dt><b>-Cs</b> <b>--cname-ok</b></dt> 
<dd>CNAME ok for query domain, but not in RRs (default)</dd>
</dl> <h3>asynchronous/pipe mode options:</h3>
<dl> 
<dt><b>--asynch-id</b> &lt;id&gt;</dt> 
<dd>Set &lt;id&gt;, default is decimal sequence starting 0</dd> 
<dt><b>--cancel-id</b> &lt;id&gt;</dt> 
<dd>Cancel the query with id &lt;id&gt; (no error if not found)</dd>
</dl> <h3>Escaping domains which might start with `-':</h3>
<dl> 
<dt>- &lt;domain&gt;</dt> 
<dd>Next argument is a domain, but more options may follow</dd>
</dl>
<p>Query domains should always be quoted according to master file format.</p>
<p>For binary options, <b>--FOO</b> and <b>--no-FOO</b> are opposites, as are <b>-X</b> and +X. In each case the default is the one not listed. Per query options stay set a particular way until they are reset, whether they appear on the command line or on stdin. All global options must preceed the first query domain.</p>
<p>With <b>-f</b>, the input should be lines with either an option, possibly with a value argument (separated from the option by a space if it's a long option), or a domain (possibly preceded by a hyphen and a space to distinguish it from an option).</p> <h3>Output format is master file format without class or TTL by default:</h3>
<dl> 
 
<dd>[&lt;owner&gt;] [&lt;ttl&gt;] [&lt;type&gt;] &lt;data&gt;</dd>
</dl>
<p>or if the &lt;owner&gt; domain refers to a CNAME and <b>--show-cname</b> is on</p>
<dl> 
 
<dd>[&lt;owner&gt;] [&lt;ttl&gt;] CNAME &lt;cname&gt; [&lt;cname&gt;] [&lt;ttl&gt;] &lt;type&gt; &lt;data&gt;</dd>
</dl>
<p>When a query fails you get an error message to stderr (with <b>--fmt-simple</b>). Specify <b>--fmt-inline</b> for lines like this (broken here for readability):</p>
<dl> 
 
<dd>; failed &lt;statustype&gt; &lt;statusnum&gt; &lt;statusabbrev&gt; \</dd> 
 
<dd>[&lt;owner&gt;] [&lt;ttl&gt;] [&lt;cname&gt;] &quot;&lt;status string&gt;&quot;</dd>
</dl>
<p>If you use <b>--fmt-asynch</b>, which is the default for <b>--asynch</b>, each answer (success or failure) is preceded by a line</p>
<dl> 
 
<dd>&lt;id&gt; &lt;nrrs&gt; &lt;statustype&gt; &lt;statusnum&gt; &lt;statusabbrev&gt; \</dd> 
 
<dd>[&lt;owner&gt;] [&lt;ttl&gt;] [&lt;cname&gt;] &quot;&lt;status string&gt;&quot;</dd>
</dl>
<p>where &lt;nrrs&gt; is the number of RRs that follow and &lt;cname&gt; will be `$' or the CNAME target; the CNAME indirection and error formats above are not used.</p> <h3>Exit status:</h3>
<dl> 
<dt>0</dt> 
<dd>all went well</dd> 
<dt>1-6</dt> 
<dd>at least one query failed with statustype:</dd> 
<dt>1</dt> 
<dd>localfail )</dd> 
<dt>2</dt> 
<dd>remotefail ) temporary errors</dd> 
<dt>3</dt> 
<dd>tempfail __)_________________</dd> 
<dt>4</dt> 
<dd>misconfig )</dd> 
<dt>5</dt> 
<dd>misquery ) permanent errors</dd> 
<dt>6</dt> 
<dd>permfail )</dd> 
<dt>10</dt> 
<dd>system trouble</dd> 
<dt>11</dt> 
<dd>usage problems</dd>
</dl> <h3>Query types (see adns.h; default is addr):</h3>
<dl> 
<dt>ns</dt> 
<dd>soa ptr mx rp srv addr - enhanced versions</dd> 
<dt>cname</dt> 
<dd>hinfo txt - types with only one version</dd> 
<dt>a</dt> 
<dd>aaaa ns- soa- ptr- mx- rp- srv- - _raw versions</dd> 
<dt>type&lt;number&gt;</dt> 
<dd>- `unknown' type, RFC3597</dd>
</dl>
<p>Default is addr, or ptr for <b>-i</b>/--ptr queries</p> <h2>COPYRIGHT</h2>
<p>Copyright Ian Jackson and contributors <br/> This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
