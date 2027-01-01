---
title: "gpgsigs(1)"
name: "gpgsigs"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gpgsigs/"
description: "gpgsigs – annotate list of GnuPG keys with already done signatures"
---

<p>gpgsigs – annotate list of GnuPG keys with already done signatures</p> <h2>SYNOPSIS</h2>
<pre><code>gpgsigs [options] keyid[,keyid[,...]] keytxt [outfile]</code></pre><h2>DESCRIPTION</h2>
<p><b>gpgsigs</b> was written to assist the user in signing keys during a keysigning party. It takes as input a file containing keys in &quot;gpg --list-keys&quot; format and prepends every line with a tag indicating if the user has already signed that uid. When the file contains &quot;ALGO Checksum:&quot; lines and placeholders (&quot;__ __&quot;), the checksum is inserted. ALGO can be set to the following algorithms: MD5 SHA1 SHA256 or RIPEMD160.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-r</b></dt> 
<dd>Call <i>gpg --recv-keys</i> before creating the output.</dd> 
<dt><b>-f</b> <i>charset</i></dt> 
<dd>Convert <i>keytxt</i> from <i>charset</i>. The default is ISO-8859-1.</dd> 
<dt><b>-t</b> <i>charset</i></dt> 
<dd>Convert UIDs to <i>charset</i>. The default is derived from LC_ALL, LC_CTYPE, and LANG, and if all these are unset, the default is ISO-8859-1.</dd> 
<dt><b>--refresh</b></dt> 
<dd>Refresh the UID lists per key from gpg. Useful when UIDs were added or revoked since the input text was generated.</dd> 
<dt><b>--latex</b></dt> 
<dd>Generate LaTeX output, including photo IDs. Implies <b>--refresh</b>. <b>Note:</b> This writes jpg files to the current directory.</dd> 
<dt><i>keyid</i></dt> 
<dd>Use this keyid (8 or 16 bytes, or full fingerprint) for annotation. Multiple keyids can be separated by a comma (<b>,</b>).</dd> 
<dt><i>keytxt</i></dt> 
<dd>Read input from <i>keytxt</i>.</dd> 
<dt><i>outfile</i></dt> 
<dd>Write output to <i>outfile</i>. Default is stdout.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><i>HOME</i></dt> 
<dd>The default home directory.</dd> 
<dt><i>GNUPGBIN</i></dt> 
<dd>The gpg binary. Default: &quot;gpg&quot;.</dd> 
<dt><i>GNUPGHOME</i></dt> 
<dd>The default working directory for gpg. Default: &quot;$HOME/.gnupg&quot;.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following key signing parties are using <b>gpgsigs</b>:</p>
<p>http://www.palfrader.org/ksp-lt2k4.html</p>
<p>http://www.palfrader.org/ksp-lt2k5.html</p> <h2>BUGS</h2>
<p><b>GnuPG</b> is known to change its output format quite often. This version has been tested with gpg 1.4.18 and gpg 2.0.26. YMMV.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gpg/">gpg</a></b>(1), <b>caff</b>(1).</p> <h2>AUTHORS AND COPYRIGHT</h2>
<p>(c) 2004 Uli Martens &lt;uli@youam.net&gt;</p>
<p>(c) 2004, 2005 Peter Palfrader &lt;peter@palfrader.org&gt;</p>
<p>(c) 2004, 2005, 2006, 2007 Christoph Berg &lt;cb@df7cb.de&gt;</p>
<p>(c) 2014, 2015 Guilhem Moulin &lt;guilhem@debian.org&gt;</p> <h2>LICENSE</h2>
<p>All rights reserved.</p>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<p>1. Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</p>
<p>2. Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</p>
<p>3. The name of the author may not be used to endorse or promote products derived from this software without specific prior written permission.</p>
<p>THIS SOFTWARE IS PROVIDED BY THE AUTHOR ``AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL THE AUTHOR BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
