---
title: "digest_file_auth(8)"
name: "digest_file_auth"
section: "8"
letter: "d"
url: "/docs/linux/man/8-digest_file_auth/"
description: "digest_file_auth – File based digest authentication helper for Squid."
---

<p>digest_file_auth – File based digest authentication helper for Squid.</p>
<p>Version 1.1</p> <h2>SYNOPSIS</h2>
<pre><code>digest_file_auth [-c] file</code></pre><h2>DESCRIPTION</h2>
<p><b>digest_file_auth</b> is an installed binary authentication program for Squid. It handles digest authentication protocol and authenticates against a text file backend. This program will automatically detect the existence of a concurrency channel-ID and adjust appropriately. It may be used with any value 0 or above for the auth_param children concurrency= parameter.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b></dt> 
<dd>Accept digest hashed passwords rather than plaintext in the password file</dd>
</dl> <h2>CONFIGURATION</h2>
<p>Username database file format:</p>
<dl> 
<dt>- comment lines are possible and should start with a '#';</dt> 
 
<dt>- empty or blank lines are possible;</dt> 
 
<dt>- plaintext entry format is username:password</dt> 
 
<dt>- HA1 entry format is username:realm:HA1</dt> 

</dl>
<p>To build a directory integrated backend, you need to be able to calculate the HA1 returned to squid. To avoid storing a plaintext password you can calculate <b>MD5(username:realm:password)</b> when the user changes their password, and store the tuple <b>username:realm:HA1.</b> then find the matching <b>username:realm</b> when squid asks for the HA1.</p>
<p>This implementation could be improved by using such a triple for the file format. However storing such a triple does little to improve security: If compromised the <b>username:realm:HA1</b> combination is &quot;plaintext equivalent&quot; - for the purposes of digest authentication they allow the user access. Password synchronization is not tackled by digest - just preventing on the wire compromise.</p> <h2>AUTHOR</h2>
<p>This program was written by <i>Robert Collins &lt;robertc@squid-cache.org&gt;</i></p>
<p>Based on prior work by <i>Arjan de Vet &lt;Arjan.deVet@adv.iae.nl&gt;</i></p>

<p>This manual was written by <i>Robert Collins &lt;robertc@squid-cache.org&gt;</i> <i>Amos Jeffries &lt;amosjeffries@squid-cache.org&gt;</i></p> <h2>COPYRIGHT</h2><p> * Copyright (C) 1996-2026 The Squid Software Foundation and contributors <br/> * <br/> * Squid software is distributed under GPLv2+ license and includes <br/> * contributions from numerous individuals and organizations. <br/> * Please see the COPYING and CONTRIBUTORS files for details.</p>
<p>This program and documentation is copyright to the authors named above.</p>
<p>Distributed under the GNU General Public License (GNU GPL) version 2 or later (GPLv2+).</p> <h2>QUESTIONS</h2>
<p>Questions on the usage of this program can be sent to the <i>Squid Users mailing list</i> &lt;squid-users@lists.squid-cache.org&gt;</p> <h2>REPORTING BUGS</h2>
<p>Bug reports need to be made in English. See https://wiki.squid-cache.org/SquidFaq/BugReporting for details of what you need to include with your bug report.</p>
<p>Report bugs or bug fixes using https://bugs.squid-cache.org/</p>
<p>Report serious security bugs to <i>Squid Bugs &lt;squid-bugs@lists.squid-cache.org&gt;</i></p>
<p>Report ideas for new improvements to the <i>Squid Developers mailing list</i> &lt;squid-dev@lists.squid-cache.org&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-squid/">squid</a></b>(8), <b><a href="/docs/linux/man/7-gpl/">GPL</a></b>(7), <br/> The Squid FAQ wiki https://wiki.squid-cache.org/SquidFaq <br/> The Squid Configuration Manual http://www.squid-cache.org/Doc/config/</p>
