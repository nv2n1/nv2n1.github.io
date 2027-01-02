---
title: "dkim-rotate(5)"
name: "dkim-rotate"
section: "5"
letter: "d"
url: "/docs/linux/man/5-dkim-rotate/"
description: "/etc/dkim-rotate/instance.zone – dkim-rotate configuration file"
---

<p>/etc/dkim-rotate/<i>instance</i>.zone - dkim-rotate configuration file</p> <h2>INTRODUCTION</h2>
<p>The config file for each instance is /etc/dkim-rotate/<i>instance</i>.zone for any <i>instance</i>. (When scanning for instances, only ones matching [a-z][-_0-9a-z]* are considered.)</p>
<p>Conventionally, the usual default instance is /etc/dkim-rotate/dkim.conf.</p>
<p>Each configuration file is, broadly speaking, in DNS zonefile syntax.</p>
<p>The config file should contain a SOA, suitable NS records, and any other records thought desirable.</p>
<p>The string ;!SERIAL must appear, immediately after some digits. It should appear once, in the SOA. dkim-rotate will replace the digits with a suitable serial number. The config file value is also used as the starting point for a new instance.</p>
<p>dkim-rotate will make a DNS zone out of this file, adding an DKIM TXT RR for each selector. (Directly in the zone, i.e., the generated zonefile will contain for example f TXT ...).</p>
<p>The zonefile’s prevailing TTL applies to the generated RRS, and can therefore be adjusted using the nameserver’s $TTL feature.</p>
<p>The config file should <i>not</i> normally contain MX records, because the dkim-rotate-managed zonefile should usually be a different zone to your principal mail domain zone(s). (See the Principles of Operation in dkim-rotate(7).)</p>
<p>$ORIGIN may be used to cause the dkim-rotate-generated RRs to appear as sub-labels of a sub-domain.</p>
<p>The config file also contains some special directives, on lines starting with !, which contain the configuration for dkim-rotate. These will be stripped out so that they don’t appear in the output zonefile gneerated by dkim-rotate.</p>
<p>The parameters for an existing instance may safely be adjusted. (Although, reducing max_selector does not take full effect immediately.)</p> <h2>IMPORTANT DIRECTIVES</h2>
<dl> 
<dt>! pub_url <i>url-string</i></dt> 
<dd>URL at which our published private keys are available. This should be a public URL at which the directory <i>instance_var_dir</i>/pub/ is accessible.</dd>
</dl> <p>This is used:</p>
<dl> 
<dt>•</dt> 
<dd>For a n= field in the generated DKIM TXT RRs.</dd> 
<dt>•</dt> 
<dd>For the header_note and various url outputs in the MTA config.</dd> 
<dt>•</dt> 
<dd>To check that a key we are trying to reveal is actually revealed.</dd>
</dl>
<p>A warning will be generated if a supposedly-revealed key is found not to be accessible.</p>
<p>- can be used to indicate “none”. This will also suppress the corresponding note in the generated TXT RRs, and the informational outputs in the MTA configuration.</p> <p>! mta_group <i>identifier</i></p>
<dl> 
 
<dd> <pre>Group that ought to be able to access DKIM private keys
This should be a group which the MTA will have
when it wishes to make a signature.
For an Exim installation on Debian, `Debian-exim` is correct.
This is used for the group ownership of
 `/var/lib/dkim-rotate/INSTANCE/priv`.
The permissions `0750` will be used
if dkim-rotate needs to create the directory.
(Otherwise dkim-rotate will just check that the directory
doesn't have global execute.)
If `mta_group` is set to `-`,
dkim-rotate will skip the chgrp,
and (if it is creating the directory) create as `0700`.
(Within the `priv/` directory,
the files have a world-readable mode,
so it is the directory permission which controls access.)
    </pre> </dd>
</dl> <h2>TUNING DIRECTIVES</h2>
<dl> 
<dt>! max_selector <i>selector</i></dt> 
<dd>Indicates number of CNAMEs (selectors) to use. <i>selector</i> should be a lowercase letter (indicating that a to <i>selector</i> inclusive can be used) or a positive integer (incidating that that many should be used). (If this number is revised downwards after deployment, it may take a little while for the extra names to stop being used.)</dd>
</dl> <p>Default is 12 (or, equivalently, l).</p>
<p>If the configuration for an existing instance is changed, to reduce max_selector, it will take a little while for dkim-rotate to stop using of the to-be-abolished selectors:</p>
<p>While the number of selectors in use is more than configured, dkim-rotate will print warnings. dkim-rotate --status can be used to verify whether old selectors are no longer in use, and therefore whether it is OK to remove associated DNS aliases etc.</p> <dl> 
<dt>! dns_lag <i>duration</i></dt> 
<dd>Time after successful installation of new zonefile, and nameserver reload, after which the new DNS entries are expected to be visible to all clients.</dd>
</dl> <p><i>duration</i> is a number (possibly with decimal fraction) followed by one of the units s m h d w.</p>
<p>Default is 4h.</p> <dl> 
<dt>! email_lag <i>duration</i></dt> 
<dd>Time after successful installation of new MTA configuration, and config reload, after which we will assume that all messages signed with the key indicated by the previous configuration have been delivered, or bounced.</dd>
</dl> <p>Default is 88h.</p> <dl> 
<dt>! instance_var_dir <i>directory</i></dt> 
<dd>Where to store statefiles, MTA configuration, zone files, etc. Default is /var/lib/dkim-rotate/<i>instance</i>.</dd>
</dl> <p>If <i>instance</i> specified on the command line as a pathname, there is no default for instance_var_dir: it must then be specified in the config file.</p> <p>! dkim_txt <i>tag list</i></p>
<dl> 
 
<dd> <pre>The values for the `TXT` RR, in domainkeys tag-list format,
not including the `p=`.
(see [RFC6376](https://datatracker.ietf.org/doc/html/rfc6376#section-3.6.1)).
dkim-rotate will append `; n=...; p=...` to this.
Default is `v=DKIM1; h=sha256; s=email`.
    </pre> </dd>
</dl>
<p>! rsa_bits <i>integer</i></p>
<dl> 
 
<dd> <pre>Number of bits in generated RSA keys.
(Currently, only RSA is supported.)
Defaults to 2048.
    </pre> </dd>
</dl>
<p>! dns_reload <i>shell command</i></p>
<dl> 
 
<dd> <pre>Command to run to reload the nameserver,
after the zonefile has been updated.
Default: `rndc reload &gt;/dev/null`.
    </pre> </dd>
</dl>
<p>! mta_reload <i>shell command</i></p>
<dl> 
 
<dd> <pre>Command to run to reload the MTA,
after the DKIM signing configuration has been updated.
Default: `true` (meaning, nothing needs to be done).
    </pre> </dd>
</dl> <h2>AUTHOR</h2>
<p>Copyright 2022 Ian Jackson and contributors to dkim-rotate.</p>
<p>There is NO WARRANTY.</p>
<p>SPDX-License-Identifier: GPL-3.0-or-later</p> <h2>SEE ALSO</h2>
<dl> 
<dt>/usr/share/doc/dkim-rotate/examples/example.zone</dt> 
<dd>Very minimal example configuration.</dd> 
<dt>/usr/share/doc/dkim-rotate/examples/crontab</dt> 
<dd>Example configuration for cron.</dd> 
<dt>dkim-rotate(7)</dt> 
<dd>Principles of Operation</dd> 
<dt>dkim-rotate(1)</dt> 
<dd>Command line reference</dd> 
<dt>RFC6376</dt> 
<dd>DKIM Signatures</dd> 
<dt>BIND9 Zone File format</dt> 
<dd>https://downloads.isc.org/isc/bind9/9.18.5/doc/arm/html/chapter3.html#soa-rr</dd>
</dl>
