---
title: "bup-config(5)"
name: "bup-config"
section: "5"
letter: "b"
url: "/docs/linux/man/5-bup-config/"
description: "bup-config – bup configuration options"
---

<p>bup-config – bup configuration options</p> <h2>DESCRIPTION</h2>
<p>The following options may be set in the relevant git config (<a href="/docs/linux/man/1-git-config/">git-config</a>(1)).</p> <h2>OPTIONS</h2>
<dl> 
<dt>pack.packSizeLimit</dt> 
<dd>Respected when writing pack files (e.g. via bup save ...). Currently read from the repository to which the pack files are being written, excepting bup on REMOTE... which incorrectly reads the value from the REMOTE repository.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-config/">git-config</a>(1)</p> <h2>BUP</h2>
<p>Part of the bup(1) suite.</p> <h2>AUTHORS</h2>
<p>Rob Browning <a href="mailto:rlb@defaultvalue.org">rlb@defaultvalue.org</a>.</p>
