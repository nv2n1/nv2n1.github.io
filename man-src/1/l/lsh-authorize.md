---
title: "lsh-authorize(1)"
name: "lsh-authorize"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lsh-authorize/"
description: "lsh-authroize – secsh (SSH2) client"
---

<p>lsh-authroize – secsh (SSH2) client</p> <h2>SYNOPSIS</h2>
<pre><code>lsh-authorize KEY-FILE</code></pre><h2>DESCRIPTION</h2>
<p><b>CAUTION! The information in this manpage may be invalid or outdated. For authorative</b> <b>information on lsh, please see it's Texinfo manual (see the</b> <i>SEE ALSO</i> <b>section).</b></p>
<p>Authorizes public key login for the key corresponding to the public key contained in KEY-FILE.</p>
 <h2>FILES</h2>
<p>Authorized keys are stored under</p>
<p><b>$HOME/.lsh/authorized_keys_sha1/</b></p>
<p>the file name is currently the SHA1 hash of the public key, but this may change in the future.</p>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-lsh@gnu.org&gt;.</p>

 <h2>COPYING</h2>
<p>The lsh suite of programs is distributed under the GNU General Public License; see the COPYING and AUTHORS files in the source distribution for details.</p> <h2>AUTHOR</h2>
<p>The lsh program suite is written mainly by Niels Möller &lt;nisse@lysator.liu.se&gt;.</p>
<p>This man-page was written for lsh 2.0 by Pontus Freyhult &lt;pont_lsh@soua.net&gt;, it is based on a template written by J.H.M. Dassen (Ray) &lt;jdassen@wi.LeidenUniv.nl&gt;.</p>

 <h2>SEE ALSO</h2>
<p><b>lsftp</b>(1), <b>lshg</b>(1), <b>lsh-authorize</b>(1), <b>lsh-keygen</b>(1), <b>lsh-make-seed</b>(1), <b>lsh-upgrade</b>(1), <b>lsh-upgrade-key</b>(1), <b>lsh-writekey</b>(1), <b>lshd</b>(8), <b>ssh-conv</b>(1)</p>
<p>The full documentation for <b>lsh</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>lsh</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info lsh</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
