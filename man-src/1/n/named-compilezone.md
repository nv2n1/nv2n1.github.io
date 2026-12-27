---
title: "named-compilezone(1)"
name: "named-compilezone"
section: "1"
letter: "n"
url: "/docs/linux/man/1-named-compilezone/"
description: "named-compilezone – zone file validity checking or converting tool"
---

<p>named-compilezone – zone file validity checking or converting tool</p> <h2>SYNOPSIS</h2>
<pre><code>named-compilezone [-d] [-h] [-j] [-q] [-v] [-c class] [-C mode] [-f format] [-F format] [-J filename] [-i mode] [-k mode] [-m mode] [-M mode] [-n mode] [-l ttl] [-L serial] [-r mode] [-s style] [-S mode] [-t directory] [-T mode] [-w directory] [-D] [-W mode] {-o filename} {zonename} {filename}</code></pre><h2>DESCRIPTION</h2>
<p><b>named-compilezone</b> checks the syntax and integrity of a zone file, and dumps the zone contents to a specified file in a specified format.</p>
<p>Unlike <b>named-checkzone</b>, zone contents are not strictly checked by default. If the output is to be used as an actual zone file to be loaded by <b>named</b>, then the check levels should be manually configured to be at least as strict as those specified in the <b>named</b> configuration file.</p>
<p>Running <b>named-checkzone</b> on the input prior to compiling will ensure that the zone compiles with the default requirements of <b>named</b>.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-d</b></dt> 
<dd>This option enables debugging.</dd>
</dl><dl> 
<dt><b>-h</b></dt> 
<dd>This option prints the usage summary and exits.</dd>
</dl><dl> 
<dt><b>-q</b></dt> 
<dd>This option sets quiet mode, which only sets an exit code to indicate successful or failed completion.</dd>
</dl><dl> 
<dt><b>-v</b></dt> 
<dd>This option prints the version of the <b>named-checkzone</b> program and exits.</dd>
</dl><dl> 
<dt><b>-j</b></dt> 
<dd>When loading a zone file, this option tells <b>named</b> to read the journal if it exists. The journal file name is assumed to be the zone file name with the string <b>.jnl</b> appended.</dd>
</dl><dl> 
<dt><b>-J filename</b></dt> 
<dd>When loading the zone file, this option tells <b>named</b> to read the journal from the given file, if it exists. This implies <b>-j</b>.</dd>
</dl><dl> 
<dt><b>-c class</b></dt> 
<dd>This option specifies the class of the zone. If not specified, <b>IN</b> is assumed.</dd>
</dl><dl> 
<dt><b>-C mode</b></dt> 
<dd>This option controls check mode on zone files when loading. Possible modes are <b>check-svcb:fail</b> and <b>check-svcb:ignore</b>. <p><b>check-svcb:fail</b> turns on additional checks on <b>_dns</b> SVCB records and <b>check-svcb:ignore</b> disables these checks. The default is <b>check-svcb:ignore</b>.</p> </dd>
</dl><dl> 
<dt><b>-i mode</b></dt> 
<dd>This option performs post-load zone integrity checks. Possible modes are <b>full</b>, <b>full-sibling</b>, <b>local</b>, <b>local-sibling</b>, and <b>none</b> (the default). <p>Mode <b>full</b> checks that MX records refer to A or AAAA records (both in-zone and out-of-zone hostnames). Mode <b>local</b> only checks MX records which refer to in-zone hostnames.</p> <p>Mode <b>full</b> checks that SRV records refer to A or AAAA records (both in-zone and out-of-zone hostnames). Mode <b>local</b> only checks SRV records which refer to in-zone hostnames.</p> <p>Mode <b>full</b> checks that delegation NS records refer to A or AAAA records (both in-zone and out-of-zone hostnames). It also checks that glue address records in the zone match those advertised by the child. Mode <b>local</b> only checks NS records which refer to in-zone hostnames or verifies that some required glue exists, i.e., when the name server is in a child zone.</p> <p>Modes <b>full-sibling</b> and <b>local-sibling</b> disable sibling glue checks, but are otherwise the same as <b>full</b> and <b>local</b>, respectively.</p> <p>Mode <b>none</b> disables the checks.</p> </dd>
</dl><dl> 
<dt><b>-f format</b></dt> 
<dd>This option specifies the format of the zone file. Possible formats are <b>text</b> (the default), and <b>raw</b>.</dd>
</dl><dl> 
<dt><b>-F format</b></dt> 
<dd>This option specifies the format of the output file specified. For <b>named-checkzone</b>, this does not have any effect unless it dumps the zone contents. <p>Possible formats are <b>text</b> (the default), which is the standard textual representation of the zone, and <b>raw</b> and <b>raw=N</b>, which store the zone in a binary format for rapid loading by <b>named</b>. <b>raw=N</b> specifies the format version of the raw zone file: if <b>N</b> is 0, the raw file can be read by any version of <b>named</b>; if N is 1, the file can only be read by release 9.9.0 or higher. The default is 1.</p> </dd>
</dl><dl> 
<dt><b>-k mode</b></dt> 
<dd>This option performs <b>check-names</b> checks with the specified failure mode. Possible modes are <b>fail</b>, <b>warn</b>, and <b>ignore</b> (the default).</dd>
</dl><dl> 
<dt><b>-l ttl</b></dt> 
<dd>This option sets a maximum permissible TTL for the input file. Any record with a TTL higher than this value causes the zone to be rejected. This is similar to using the <b>max-zone-ttl</b> option in <b>named.conf</b>.</dd>
</dl><dl> 
<dt><b>-L serial</b></dt> 
<dd>When compiling a zone to <b>raw</b> format, this option sets the &quot;source serial&quot; value in the header to the specified serial number. This is expected to be used primarily for testing purposes.</dd>
</dl><dl> 
<dt><b>-m mode</b></dt> 
<dd>This option specifies whether MX records should be checked to see if they are addresses. Possible modes are <b>fail</b>, <b>warn</b>, and <b>ignore</b> (the default).</dd>
</dl><dl> 
<dt><b>-M mode</b></dt> 
<dd>This option checks whether a MX record refers to a CNAME. Possible modes are <b>fail</b>, <b>warn</b>, and <b>ignore</b> (the default).</dd>
</dl><dl> 
<dt><b>-n mode</b></dt> 
<dd>This option specifies whether NS records should be checked to see if they are addresses. Possible modes are <b>fail</b>, <b>warn</b>, and <b>ignore</b> (the default).</dd>
</dl><dl> 
<dt><b>-o filename</b></dt> 
<dd>This option writes the zone output to <b>filename</b>. If <b>filename</b> is <b>-</b>, then the zone output is written to standard output. This is mandatory for <b>named-compilezone</b>.</dd>
</dl><dl> 
<dt><b>-r mode</b></dt> 
<dd>This option checks for records that are treated as different by DNSSEC but are semantically equal in plain DNS. Possible modes are <b>fail</b>, <b>warn</b>, and <b>ignore</b> (the default).</dd>
</dl><dl> 
<dt><b>-s style</b></dt> 
<dd>This option specifies the style of the dumped zone file. Possible styles are <b>full</b> (the default) and <b>relative</b>. The <b>full</b> format is most suitable for processing automatically by a separate script. The relative format is more human-readable and is thus suitable for editing by hand.</dd>
</dl><dl> 
<dt><b>-S mode</b></dt> 
<dd>This option checks whether an SRV record refers to a CNAME. Possible modes are <b>fail</b>, <b>warn</b>, and <b>ignore</b> (the default).</dd>
</dl><dl> 
<dt><b>-t directory</b></dt> 
<dd>This option tells <b>named</b> to chroot to <b>directory</b>, so that <b>include</b> directives in the configuration file are processed as if run by a similarly chrooted <b>named</b>.</dd>
</dl><dl> 
<dt><b>-T mode</b></dt> 
<dd>This option checks whether Sender Policy Framework (SPF) records exist and issues a warning if an SPF-formatted TXT record is not also present. Possible modes are <b>warn</b> and <b>ignore</b> (the default).</dd>
</dl><dl> 
<dt><b>-w directory</b></dt> 
<dd>This option instructs <b>named</b> to chdir to <b>directory</b>, so that relative filenames in master file <b>$INCLUDE</b> directives work. This is similar to the directory clause in <b>named.conf</b>.</dd>
</dl><dl> 
<dt><b>-D</b></dt> 
<dd>This option dumps the zone file in canonical format. This is always enabled for <b>named-compilezone</b>.</dd>
</dl><dl> 
<dt><b>-W mode</b></dt> 
<dd>This option specifies whether to check for non-terminal wildcards. Non-terminal wildcards are almost always the result of a failure to understand the wildcard matching algorithm (<b>RFC 4592</b> &lt;https://datatracker.ietf.org/doc/html/rfc4592.html&gt;). Possible modes are <b>warn</b> and <b>ignore</b> (the default).</dd>
</dl><dl> 
<dt><b>zonename</b></dt> 
<dd>This indicates the domain name of the zone being checked.</dd>
</dl><dl> 
<dt><b>filename</b></dt> 
<dd>This is the name of the zone file.</dd>
</dl><h2>RETURN VALUES</h2>
<p><b>named-compilezone</b> returns an exit status of 1 if errors were detected and 0 otherwise.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-named/">named</a>(8)</b>, <b><a href="/docs/linux/man/8-named-checkconf/">named-checkconf</a>(8)</b>, <b><a href="/docs/linux/man/8-named-checkzone/">named-checkzone</a>(8)</b>, <b>RFC 1035</b> &lt;https://datatracker.ietf.org/doc/html/rfc1035.html&gt;, BIND 9 Administrator Reference Manual.</p> <h2>Author</h2>
<p>Internet Systems Consortium</p> <h2>Copyright</h2>
<p>2026, Internet Systems Consortium</p>
