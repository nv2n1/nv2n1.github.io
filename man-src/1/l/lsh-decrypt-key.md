---
title: "lsh-decrypt-key(1)"
name: "lsh-decrypt-key"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lsh-decrypt-key/"
description: "lsh-decrypt-key – Decrypts the given key and outputs it in unecrypted form."
---

<p>lsh-decrypt-key – Decrypts the given key and outputs it in unecrypted form.</p> <h2>SYNOPSIS</h2>
<pre><code>lsh-decrypt-key [OPTION...]</code></pre><h2>DESCRIPTION</h2>
<p><b>CAUTION! The information in this manpage may be invalid or outdated. For authorative</b> <b>information on lsh, please see it's Texinfo manual (see the</b> <i>SEE ALSO</i> <b>section).</b></p>
<p>The given key (supplied on stdin or in the file given with the <b>--in</b> option) and it's passphrase is read. The key is decrypted and written to stdout (or the file supplied by the <b>--out</b> option).</p>

<p>This program is usually invoked by the lsh-upgrade-key script.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>--askpass</b>=<i>Program</i></dt> 
<dd>Program to use for reading passwords. Should be an absolute filename.</dd> 
<dt><b>--in</b>=<i>encrypted</i> key filename</dt> 
<dd>(defaults to stdin)</dd> 
<dt><b>--out</b>=<i>decrypted</i> key filename</dt> 
<dd>(defaults to stdout)</dd> 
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
<dd>Give a short usage message</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print program version   </dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>See the <b>--verbose</b> , <b>--trace</b> and <b>--debug</b> options.</p>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-lsh@gnu.org&gt;.</p>

 <h2>COPYING</h2>
<p>The lsh suite of programs is distributed under the GNU General Public License; see the COPYING and AUTHORS files in the source distribution for details.</p> <h2>AUTHOR</h2>
<p>The lsh program suite is written mainly by Niels Möller &lt;nisse@lysator.liu.se&gt;.</p>
<p>This man-page was written for lsh 2.0 by Pontus Freyhult &lt;pont_lsh@soua.net&gt;, it is based on a template written by J.H.M. Dassen (Ray) &lt;jdassen@wi.LeidenUniv.nl&gt;.</p>
 <h2>SEE ALSO</h2>
<p><b>DSA</b>(5), <b>lsh</b>(1), <b>lsh-authorize</b>(1), <b>lsh-decode-key</b>(1), <b>lsh-export-key</b>(1), <b>lsh-keygen</b>(1), <b>lsh-make-seed</b>(1), <b>lsh-upgrade</b>(1), <b>lsh-upgrade-key</b>(1), <b>lsh-writekey</b>(1), <b>lshd</b>(8), <b>secsh</b>(5), <b>SHA</b>(5), <b>SPKI</b>(5), <b>ssh-conv</b>(1)</p>
<p>The full documentation for <b>lsh</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>lsh</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info lsh</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
