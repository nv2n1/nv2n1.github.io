---
title: "opendkim-genkey(8)"
name: "opendkim-genkey"
section: "8"
letter: "o"
url: "/docs/linux/man/8-opendkim-genkey/"
description: "opendkim-genkey – DKIM filter key generation tool"
---

<p><b>opendkim-genkey</b> - DKIM filter key generation tool</p> <h2>SYNOPSIS</h2>
<pre><code>opendkim-genkey [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>opendkim-genkey</b> generates (1) a private key for signing messages using <i>opendkim(8)</i> and (2) a DNS TXT record suitable for inclusion in a zone file which publishes the matching public key for use by remote DKIM verifiers.</p>
<p>The filenames of these are based on the selector (see below); the private key will have a suffix of &quot;.private&quot; and the TXT record will have a suffix of &quot;.txt&quot;.</p>
<p>Both long and short names are supported for most options.</p> <h2>OPTIONS</h2>
<dl> 
<dt><i>-a</i></dt> 
<dd>(--append-domain) Appends the domain name (see -d below) to the label in the generated TXT record, followed by a trailing period. By default it is assumed the domain name is implicit from the context of the zone file, and is therefore not included in the output.  </dd> 
<dt><i>-b bits</i></dt> 
<dd>(--bits=n) Specifies the size of the key, in <i>bits,</i> to be generated. The upstream default is 1024 which is the value recommended by the DKIM specification, but in Debian the default is 2048 based on more current recommendations such as those from NIST 800-177.  </dd> 
<dt><i>-d domain</i></dt> 
<dd>(--domain=string) Names the <i>domain</i> which will use this key for signing. Currently only used in a comment in the TXT record file. The default is &quot;localhost&quot;.  </dd> 
<dt><i>-D directory</i></dt> 
<dd>(--directory=path) Instructs the tool to change to the named <i>directory</i> prior to creating files. By default the current directory is used.  </dd> 
<dt><i>-h algorithms</i></dt> 
<dd>(--hash-algorithms=name[:name[...]]) Specifies a list of hash <i>algorithms</i> which can be used with this key. Upstream, by default all hash algorithms are allowed, but in Debian this is restricted to sha256 based on NIST 800-177.  </dd> 
<dt><i>--help</i></dt> 
<dd>Print a help message and exit.  </dd> 
<dt><i>-n note</i></dt> 
<dd>(--note=string) Includes arbitrary <i>note</i> text in the key record. By default, no such text is included.  </dd> 
<dt><i>-r</i></dt> 
<dd>(--restrict) Restricts the key for use in e-mail signing only. The default is to allow the key to be used for any service.  </dd> 
<dt><i>-s selector</i></dt> 
<dd>(--selector=name) Specifies the <i>selector,</i> or name, of the key pair generated. The default is &quot;default&quot;.  </dd> 
<dt><i>-S</i></dt> 
<dd>(--[no]subdomains) Disallows subdomain signing by this key. By default the key record will be generated such that verifiers are told subdomain signing is permitted. Note that for backward compatibility reasons, <i>-S</i> means the same as <i>--nosubdomains.</i>  </dd> 
<dt><i>-t</i></dt> 
<dd>(--[no]testmode) Indicates the generated key record should be tagged such that verifiers are aware DKIM is in test at the signing domain.  </dd> 
<dt><i>-v</i></dt> 
<dd>(--verbose) Increase verbose output.  </dd> 
<dt><i>-V</i></dt> 
<dd>(--version) Print version number and exit.</dd>
</dl> <h2>NOTES</h2>
<p>Requires that the <i>openssl(8)</i> binary be installed and in the executing shell's search path.</p> <h2>VERSION</h2>
<p>This man page covers the version of <i>opendkim-genkey</i> that shipped with version 2.11.0 of <i>OpenDKIM.</i></p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2007, 2008 Sendmail, Inc. and its suppliers. All rights reserved.</p>
<p>Copyright (c) 2009, 2011-2013, The Trusted Domain Project. All rights reserved.</p> <h2>SEE ALSO</h2>
<p><i>opendkim(8),</i> <i>openssl(8)</i></p>
<p>RFC6376 - DomainKeys Identified Mail</p>
