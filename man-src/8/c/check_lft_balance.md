---
title: "check_lft_balance(8)"
name: "check_lft_balance"
section: "8"
letter: "c"
url: "/docs/linux/man/8-check_lft_balance/"
description: "check_lft_balance – check InfiniBand unicast forwarding tables balance"
---

<p>check_lft_balance - check InfiniBand unicast forwarding tables balance</p> <h2>SYNOPSIS</h2>
<pre><code>check_lft_balance.sh [-hRv]</code></pre><h2>DESCRIPTION</h2>
<p>check_lft_balance.sh is a script which checks for balancing in Infiniband unicast forwarding tables. It analyzes the output of <b>dump_lfts(8)</b> and <b><a href="/docs/linux/man/8-iblinkinfo/">iblinkinfo</a>(8)</b></p> <h2>OPTIONS</h2> <dl> 
<dt><b><b>-h</b></b></dt> 
<dd>show help</dd> 
<dt><b><b>-R</b></b></dt> 
<dd>Recalculate dump_lfts information, ie do not use the cached information. This option is slower but should be used if the diag tools have not been used for some time or if there are other reasons to believe that the fabric has changed.</dd> 
<dt><b><b>-v</b></b></dt> 
<dd>verbose output</dd>
</dl><h2>SEE ALSO</h2>
<p><b>dump_lfts(8)</b> <b><a href="/docs/linux/man/8-iblinkinfo/">iblinkinfo</a>(8)</b></p> <h2>AUTHORS</h2> <dl> 
<dt><b>Albert Chu</b></dt> 
<dd>&lt; &lt;chu11@llnl.gov&gt; &gt;</dd>
</dl>
