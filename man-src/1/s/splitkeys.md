---
title: "splitkeys(1)"
name: "splitkeys"
section: "1"
letter: "s"
url: "/docs/linux/man/1-splitkeys/"
description: "splitkeys – split an OpenPGP keyring"
---

<p>splitkeys – split an OpenPGP keyring</p> <h2>SYNOPSIS</h2>
<pre><code>splitkeys [ maxkeys ]</code></pre><h2>DESCRIPTION</h2>
<p>Splits an OpenPGP keyring into a bunch of keyrings of the format splitfile-%d.pgp, all of which contain no more than <i>maxkeys</i> keys (or 10000 if not specified).</p> <h2>EXAMPLES</h2>
<dl> 
<dt><b>splitkeys 1000 &lt; keyring.gpg</b></dt> 
<dd>Split keyring.gpg into a collection of keyrings all containing 1000 keys at most.</dd>
</dl> <h2>AUTHOR</h2>
<p>splitkeys was written by Jonathan McDowell &lt;noodles@earth.li&gt;. It can be found as part of onak at http://www.earth.li/projectpurple/progs/onak.html</p> <h2>SEE ALSO</h2>
<p><b>onak</b>(1)</p>
