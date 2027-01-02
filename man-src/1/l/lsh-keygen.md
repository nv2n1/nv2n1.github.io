---
title: "lsh-keygen(1)"
name: "lsh-keygen"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lsh-keygen/"
description: "lsh-keygen – Generates a keypair and write it on stdout."
---

<p>lsh-keygen – Generates a keypair and write it on stdout.</p> <h2>SYNOPSIS</h2>
<pre><code>lsh-keygen [OPTION...]</code></pre><h2>DESCRIPTION</h2>
<p><b>CAUTION! The information in this manpage may be invalid or outdated. For authorative</b> <b>information on lsh, please see it's Texinfo manual (see the</b> <i>SEE ALSO</i> <b>section).</b></p>
<p>Generates a new private key for the desired algorithm and security level and write it on stdout.</p>
<p>You will usually want to pipe the new key into a program like <b>lsh-writekey,</b> to split it into its private and public parts, and optionally encrypt the private information.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b>, <b>--algorithm</b>=<i>Algorithm</i></dt> 
<dd>DSA or RSA. Default is to generate RSA keys</dd> 
<dt><b>-l</b>, <b>--nist-level</b>=<i>Security</i> level</dt> 
<dd>For DSA keys, this is the NIST security level: Level 0 uses 512-bit primes, level 8 uses 1024 bit primes, and the default is 8. For RSA keys, it's the bit length of the modulus, and the default is 2048 bits.</dd> 
<dt><b>--server</b></dt> 
<dd>Use the server's seed-file</dd> 
<dt><b>--debug</b></dt> 
<dd>Print huge amounts of debug information</dd> 
<dt><b>--log-file</b>=<i>File</i> name</dt> 
<dd>Append messages to this file.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Suppress all warnings and diagnostic messages</dd> 
<dt><b>--trace</b></dt> 
<dd>Detailed trace</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Verbose diagnostic messages</dd> 
<dt>-?, <b>--help</b></dt> 
<dd>Give this help list</dd> 
<dt><b>--usage</b></dt> 
<dd>Give a short usage message  </dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print program version</dd>
</dl>
<p>Mandatory or optional arguments to long options are also mandatory or optional for any corresponding short options.</p> <h2>DIAGNOSTICS</h2>
<p>See the <b>--log-file</b> , <b>--verbose</b> , <b>--trace</b> and <b>--debug</b> options.</p>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-lsh@gnu.org&gt;.</p>

 <h2>ENVIRONMENT</h2>
<p><b>LSH_YARROW_SEED_FILE</b> may be used to specify the random seed file.</p>

 <h2>COPYING</h2>
<p>The lsh suite of programs is distributed under the GNU General Public License; see the COPYING and AUTHORS files in the source distribution for details.</p> <h2>AUTHOR</h2>
<p>The lsh program suite is written mainly by Niels Möller &lt;nisse@lysator.liu.se&gt;.</p>
<p>This man-page was written for lsh 2.0 by Pontus Freyhult &lt;pont_lsh@soua.net&gt;, it is based on a template written by J.H.M. Dassen (Ray) &lt;jdassen@wi.LeidenUniv.nl&gt;.</p>
 <h2>SEE ALSO</h2>
<p><b>DSA</b>(5), <b>lsh</b>(1), <b>lsh-authorize</b>(1), <b>lsh-decode-key</b>(1), <b>lsh-decrypt-key</b>(1), <b>lsh-export-key</b>(1), <b>lsh-make-seed</b>(1), <b>lsh-upgrade</b>(1), <b>lsh-upgrade-key</b>(1), <b>lsh-writekey</b>(1), <b>lshd</b>(8), <b>secsh</b>(5), <b>SHA</b>(5), <b>SPKI</b>(5), <b>ssh-conv</b>(1)</p>
<p>The full documentation for <b>lsh</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>lsh</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info lsh</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
