---
title: "rlm_idn(5)"
name: "rlm_idn"
section: "5"
letter: "r"
url: "/docs/linux/man/5-rlm_idn/"
description: "rlm_idn – FreeRADIUS Module"
---

<p>rlm_idn – FreeRADIUS Module</p> <h2>DESCRIPTION</h2>
<p>When instantiated, the <i>rlm_idn</i> module provides an xlat for performing IDNA encoding of internationalized domain names. Decoding and other similar encodings like plain punycode are not currently supported.</p>
<p>For example, the following unlang expression would evaluate to TRUE:</p>
<p>&quot;%{idn:fūbar.site}&quot; == &quot;xn--fbar-v7a.site&quot;</p>

<p>Each instance of rlm_idn may take the following parameters:</p>
<dl> 
<dt>use_std3_ascii_rules</dt> 
<dd>This boolean is set by default and prohibits e.g. underscores in domain names.</dd> 
<dt>allow_unassigned</dt> 
<dd>This boolean is unset by default, which prohibits use of unassigned Unicode points.</dd>
</dl> <h2>FILES</h2>
<p><i>/etc/freeradius/3.0/radiusd.conf</i></p> <h2>REFERENCES</h2>
<p>RFC 3490</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-radiusd/">radiusd</a></b>(8), <b><a href="/docs/linux/man/5-radiusd-conf/">radiusd.conf</a></b>(5) <b><a href="/docs/linux/man/3-idna_to_ascii_8z/">idna_to_ascii_8z</a></b>(3)</p> <h2>AUTHOR</h2>
<p>Brian S. Julin, bjulin@clarku.edu</p>
