---
title: "nsd-checkzone(8)"
name: "nsd-checkzone"
section: "8"
letter: "n"
url: "/docs/linux/man/8-nsd-checkzone/"
description: "nsd-checkzone – NSD zone file syntax checker."
---

<p><b>nsd-checkzone</b> - NSD zone file syntax checker.</p> <h2>SYNOPSIS</h2>
<pre><code>nsd-checkzone [-h] zonename zonefile</code></pre><h2>DESCRIPTION</h2>
<p><b>nsd-checkzone</b> reads a DNS zone file and checks it for errors. It prints errors to stderr. On failure it exits with nonzero exit status.</p>
<p>This is used to check files before feeding them to the <a href="/docs/linux/man/8-nsd/">nsd</a>(8) daemon.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Print usage help information and exit.</dd> 
<dt><i>zonename</i></dt> 
<dd>The name of the zone to check, eg. &quot;example.com&quot;.</dd> 
<dt><i>zonefile</i></dt> 
<dd>The file to read, eg. &quot;zones/example.com.zone.signed&quot;. Use &quot;-&quot; to read from stdin.</dd> 
<dt><b>-p</b></dt> 
<dd>Print the zone contents to stdout if the zone is ok. This prints the contents as it has been parsed, not literally a copy of the input, but as printed by the formatting routines in NSD, much like the nsd-control command write does.</dd> 
<dt><b>-i <i>&lt;oldzonefile&gt;</i></b></dt> 
<dd>Create an IXFR from the differences between the old zone file and the new zone file. The argument to the -i option is the old zone file, the other zonefile argument passed is the new zonefile. <p>The difference is computed between the two zonefiles by keeping one version of the zone in memory, and another version in a temporary file. The temporary file is located at the zonefile directory. This is also where the result is written, to a file with the zonefile name, ending with '.ixfr'. This is also where NSD reads it when IXFRs are configured for the zone.</p> <p>The other existing ixfr files are renamed to become older IXFR contents for the zone, if any such files exist. If the output file already exists with the correct contents, no new file is created. The contents of the header of the output file are checked for that, if it already exists.</p> </dd> 
<dt><b>-n <i>&lt;ixfr number&gt;</i></b></dt> 
<dd>The number of IXFR versions to store, at most. Default 5. This is the number of files that is created with ixfr contents for the zone. Older stored IXFR versions are deleted when the number is exceeded.</dd> 
<dt><b>-s <i>&lt;ixfr size&gt;</i></b></dt> 
<dd>The number of bytes of storage to use for IXFRs. Default is 1048576. If an IXFR is bigger it is not created, and if the sum of IXFR storage exceeds it, older IXFRs versions are deleted.</dd>
</dl> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/8-nsd/">nsd</a></i>(8), <i><a href="/docs/linux/man/8-nsd-checkconf/">nsd-checkconf</a></i>(8)</p> <h2>AUTHORS</h2>
<p><b>NSD</b> was written by NLnet Labs and RIPE NCC joint team. Please see CREDITS file in the distribution for further details.</p>
