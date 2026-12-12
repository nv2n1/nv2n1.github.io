---
title: "nand_fill_oob(9)"
name: "nand_fill_oob"
section: "9"
letter: "n"
url: "/docs/linux/man/9-nand_fill_oob/"
description: "nand_fill_oob – [INTERN] Transfer client buffer to oob"
---

<p>nand_fill_oob &#8211; [INTERN] Transfer client buffer to oob</p>
<h2>Synopsis</h2>
<dl>
<dt> <code>uint8_t * nand_fill_oob(struct mtd_info&nbsp;*&nbsp;</code><i>mtd</i><code>, uint8_t&nbsp;*&nbsp;</code><i>oob</i><code>, size_t&nbsp;</code><i>len</i><code>, struct mtd_oob_ops&nbsp;*&nbsp;</code><i>ops</i><code>);</code></dt></dl>
<h2>Arguments</h2>
<p><i>mtd</i></p>
<dl>
<dd>MTD device structure</dd></dl>
<p> <i>oob</i></p>
<dl>
<dd>oob data buffer</dd></dl>
<p> <i>len</i></p>
<dl>
<dd>oob data write length</dd></dl>
<p> <i>ops</i></p>
<dl>
<dd>oob ops structure</dd></dl>
<h2>Author</h2>
<p><code>Thomas Gleixner</code> &lt;tglx [at] linutronix.de&gt;</p>
<dl>
<dd>Author.</dd></dl>
<h2>Copyright</h2>
