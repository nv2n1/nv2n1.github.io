---
title: "rblcheck(1)"
name: "rblcheck"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rblcheck/"
description: "rblckeck – DNSBL lookup utility"
---

<p>rblckeck – DNSBL lookup utility</p>
 <h2>SYNOPSYS</h2>
<p><b>rblcheck</b> [<b>-s</b> <i>zone</i>] [<b>-S</b> <i>zone-file</i>] [<b>-c</b>] [<b>-tmvq</b>] [<b>-n</b> <i>nsaddr</i>] <i>address</i>...</p>
 <h2>DESCRIPTION</h2>
<p><b>rblcheck</b> is a simple command-line to perform DNSBL (DNS-based blocklists) lookups. For every IP address (or a name, in which case it will be resolved to an address first), the utility verifies whenever it is listed in a (list of) DNS blocklists specified with <b>-s</b> or <b>-S</b> options, optionally obtains text associated with the listing (usually it is either some description about the reason of the listing or an URL referring to such a description), and displays results on standard output.</p>
<p>The program is implemented on top of <b><a href="/docs/linux/man/3-udns/">udns</a></b>(3) library.</p>
 <h2>OPTIONS</h2>
<p>The following options are recognized by <b>rblcheck</b>:</p>

<dl> 
<dt><b>-s <i>zone</i></b></dt> 
<dd>add the given <i>zone</i> DNSBL name to the list of active zones.</dd> 
<dt><b>-S <i>zone-file</i></b></dt> 
<dd>add list of zones from the named <i>zone-file</i> to the list of active zones (the file specifies one zone as the first word on a line, empty lines and lines starting with `#' character are ignored).</dd> 
<dt><b>-c</b></dt> 
<dd>reset active zone list.</dd> 
<dt><b>-v</b></dt> 
<dd>be more verbose, produce more detailed output.</dd> 
<dt><b>-q</b></dt> 
<dd>the opposite for <b>-v</b> -- produce less detailed output.</dd> 
<dt><b>-t</b></dt> 
<dd>obtain text for listed addresses.</dd> 
<dt><b>-n <i>nsaddr</i></b></dt> 
<dd>Use the given nameserver (given as IPv4 or IPv6 address) instead of the default. The same effect may be achieved by setting $NSCACHEIP environment variable.</dd> 
<dt><b>-m</b></dt> 
<dd>stop after first hit, ie after the first address which is found to be listed.  </dd> 
<dt><b>-h</b></dt> 
<dd>print short help and exit.  </dd>
</dl>
<p>If no <b>-s</b>, <b>-S</b> and <b>-c</b> options are given, <b>rblcheck</b> will try to obtain list of zones using $RBLCHECK_ZONES environment variable, or ~/.rblcheckrc, or /etc/rblckechrc files, in that order. If no zones are found, it will exit unsuccessefully.</p>
 <h2>RETURN VALUE</h2>
<p>When no addresses given are listed and no errors occurred, <b>rblcheck</b> exits with code 0. If at least one address is listed, <b>rblcheck</b> returns 100. In case of DNS errors, <b>rblcheck</b> returns 2.</p>
 <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>$RBLCHECK_ZONES</b></dt> 
<dd>if no <b>-s</b>, <b>-S</b> or <b>-c</b> option is given, <b>rblcheck</b> tries this variable to obtain list of DNSBL zones to check against.  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>$HOME/.rblcheckrc and /etc/rblcheckrc</dt> 
<dd>if no <b>-s</b>, <b>-S</b> or <b>-c</b> option is given, and no $RBLCHECK_ZONES environment variable is set, <b>rblcheck</b> will try the two files (the first one that exists) to obtain list of DNSBL zones to check against. Each line specifies one zone (only first word in each line is used). Empty lines and lines starting with `#' character are ignored.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dnsget/">dnsget</a></b>(1) <b><a href="/docs/linux/man/5-resolv-conf/">resolv.conf</a></b>(5) <b><a href="/docs/linux/man/3-udns/">udns</a></b>(3).</p>
 <h2>AUTHOR</h2>
<p>This program and manual pages are written by Michael Tokarev.</p>
