---

title: "ldns-zsplit(1)"
name: "ldns-zsplit"
section: "1"
letter: "l"
url: "/docs/linux/man/1-ldns-zsplit/"
description: "ldns-zsplit – split up a zone file"
---

<p>ldns-zsplit – split up a zone file</p> <h2>SYNOPSIS</h2>
<pre><code>ldns-zsplit [ OPTIONS ] zonefile</code></pre> <h2>OPTIONS</h2>
<dl> 
<dt><b>-n NUMBER</b></dt> 
<dd>Split after NUMBER RRs, <b>ldns-zsplit</b> will not split in the middle of an RRs.</dd>
</dl>
<p>Each part is saved with a numerical suffix, starting with .000. The largest suffix is thus .999.</p>

<dl> 
<dt><b>-o ORIGIN</b></dt> 
<dd>use ORIGIN as origin when reading the zonefile.  </dd> 
<dt><b>-z</b></dt> 
<dd>Sort the zone before splitting.  </dd> 
<dt><b>-v</b></dt> 
<dd>Show version number and exit.  </dd>
</dl> <h2>AUTHOR</h2>
<p>Written by the ldns team as an example for ldns usage.</p>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;dns-team@nlnetlabs.nl&gt;.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 2005, 2006 NLnet Labs. This is free software. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
