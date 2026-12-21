---
title: "pm-gawk(1)"
name: "pm-gawk"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pm-gawk/"
description: "persistent memory gawk – persistent data and functions"
---

<p>persistent memory gawk – persistent data and functions</p> <h2>SYNOPSIS</h2>
<pre><code>truncate -s size heap.pma
export GAWK_PERSIST_FILE=heap.pma
gawk ...
truncate -s size heap.pma
GAWK_PERSIST_FILE=heap.pma gawk ...
truncate -s size heap.pma
alias pm='GAWK_PERSIST_FILE=heap.pma'
pm gawk ...                       # succinct
unset GAWK_PERSIST_FILE   # disable persistence
export GAWK_PERSIST_FILE=other_heap.pma  # change heap
rm heap.pma               # delete heap</code></pre><h2>DESCRIPTION</h2>
<p><i>Gawk</i> 5.2 and later supports a persistent memory feature that can store script-defined variables and functions in a file for later use. The feature, called <i>pm-gawk</i>, is described in <i>GAWK: Effective AWK Programming</i> and in <i>Persistent Memory gawk User Manual</i>.</p>
<p><i>pm-gawk</i> is activated by passing to <i>gawk</i> the name of an initially empty (all-zero-bytes) <i>heap file</i>, via the environment variable GAWK_PERSIST_FILE. <i>pm-gawk</i> retains script-defined variables and functions in the heap file for use in subsequent <i>gawk</i> invocations.</p>
<p><i>pm-gawk</i> offers at least two advantages compared with the existing rwarray extension: it offers constant-time (``O(1) time'') access to individual elements of persistent associative arrays, and it can store script-defined functions in addition to variables.</p> <h2>EXAMPLES</h2>
<p>Demonstrate persistent variables:</p>
 <pre>$ <b>truncate -s 1G heap.pma</b>            # create heap file
$ <b>export GAWK_PERSIST_FILE=heap.pma</b>  # &quot;ambient&quot; env var
$ <b>gawk 'BEGIN { print ++i }'</b>
1
$ <b>gawk 'BEGIN { print ++i }'</b>
2
$ <b>gawk 'BEGIN { print ++i }'</b>
3
</pre> <p>To pass the environment variable on per-command basis:</p>
 <pre>$ <b>unset GAWK_PERSIST_FILE</b>
$ <b>GAWK_PERSIST_FILE=heap.pma gawk 'BEGIN { print ++i }'</b>
4
$ <b>GAWK_PERSIST_FILE=heap.pma gawk 'BEGIN { print ++i }'</b>
5
$ <b>GAWK_PERSIST_FILE=heap.pma gawk 'BEGIN { print ++i }'</b>
6
</pre> <p>To reduce visual clutter of per-command environment variable passing:</p>
 <pre>$ <b>alias pm='GAWK_PERSIST_FILE=heap.pma'</b>
$ <b>pm gawk 'BEGIN { print ++i }'</b>
7
$ <b>pm gawk 'BEGIN { print ++i }'</b>
8
</pre> <p>To refrain from activating persistence:</p>
 <pre>$ <b>unset GAWK_PERSIST_FILE</b>
$ <b>gawk 'BEGIN { print ++i }'</b>
1
$ <b>gawk 'BEGIN { print ++i }'</b>
1
</pre> <p>To permanently ``forget'' the contents of the heap file:</p>
 <pre>$ <b>rm heap.pma</b>
</pre> <h2>ENVIRONMENT VARIABLES</h2>
<p>GAWK_PERSIST_FILE contains the name of a heap file where script-defined variables and functions are stored. If this environment variable is not visible to <i>gawk</i>, the persistence feature is not activated and <i>gawk</i> behaves in its traditional manner.</p> <h2>VERSION INFORMATION</h2>
<p>Persistent memory <i>gawk</i> was first released in <i>gawk</i> 5.2.</p> <h2>AUTHORS</h2>
<p>Arnold Robbins, the maintainer of <i>gawk</i>, implemented <i>pm-gawk</i> using a persistent memory allocator (pma) provided by Terence Kelly. An earlier proof-of-concept prototype of persistent <i>gawk</i> was developed by Haris Volos, Zi Fan Tan, and Jianan Li using a fork of the official <i>gawk</i> sources.</p> <h2>CAVEATS</h2>
<p>The GNU/Linux CIFS filesystem is known to cause problems for the persistent memory allocator. Do not use a backing file on such a filesystem with <i>pm-gawk</i>.</p> <h2>BUG REPORTS</h2>
<p>Follow the procedures in <i>GAWK: Effective AWK Programming</i> and in <i>Persistent Memory gawk User Manual</i>. For suspected bugs related to persistence (as opposed to other non-persistence-related <i>gawk</i> bugs) please also send e-mail to Terence Kelly at one or more of these addresses: tpkelly@acm.org, tpkelly@eecs.umich.edu, or tpkelly@cs.princeton.edu.</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-gawk/">gawk</a></i>(1), <i>GAWK: Effective AWK Programming</i>, and <i>Persistent Memory gawk User Manual</i>. The two manuals should be available in the Info subsystem if Info installed on your system.</p>
<p>See https://web.eecs.umich.edu/~tpkelly/pma/ for the latest source code and manual.</p> <h2>COPYING PERMISSIONS</h2>
<p>Copyright © 2022 Terence Kelly.</p>
<p>Permission is granted to make and distribute verbatim copies of this manual page provided the copyright notice and this permission notice are preserved on all copies.</p>
<p>Permission is granted to copy and distribute modified versions of this manual page under the conditions for verbatim copying, provided that the entire resulting derived work is distributed under the terms of a permission notice identical to this one.</p>
<p>Permission is granted to copy and distribute translations of this manual page into another language, under the above conditions for modified versions, except that this permission notice may be stated in a translation approved by the Foundation.</p>
