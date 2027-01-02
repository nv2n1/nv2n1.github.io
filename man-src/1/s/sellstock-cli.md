---
title: "sellstock-cli(1)"
name: "sellstock-cli"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sellstock-cli/"
description: "sellstock-cli – record FIFO stock or commodity sales"
---

<p>sellstock-cli – record FIFO stock or commodity sales</p> <h2>SYNOPSIS</h2>
<pre><code>sellstock-cli</code></pre><h2>DESCRIPTION</h2>
<p><b>sellstock-cli</b> is a text program for quickly recording commodity sales in a ledger file.</p>
<p>The program first prompts for the account in which the commodity was stored, the account for commissions, and the account to credit for gains and losses, as well as the amount and name of sold commodity, its sale price, and the commission.</p>
<p>Then the program invokes <b>ledger</b> to list the dates and prices at which each commodity was purchased, lists them, subtracts the requested amount and shows the result.</p>
<p>Finally, the resulting transaction is shown, asking for a confirmation to save it to the journal.</p>
<p>The program must be supplied with location of the ledger file to work with. The location of the file is determined using the following mechanisms, in this order. The first mechanism which yields a result, wins.</p> <h2>ENVIRONMENT</h2>
<p>The following environment variable is recognized by this program:</p>
<dl> 
<dt><b>LEDGER_FILE</b></dt> 
<dd>Path to ledger file to work with.</dd>
</dl> <h2>FILES</h2>
<p>The config file for <b><a href="/docs/linux/man/1-ledger/">ledger</a></b>(1), namely file <b>.ledgerrc</b> in user's home directory is scanned looking for the following option.</p>
<dl> 
<dt><b>--file FILE</b></dt> 
<dd>Path to ledger file to work with.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ledger/">ledger</a></b>(1), <b>addtrans</b>(1), <b>cleartrans-cli</b>(1), <b>sorttrans-cli</b>(1), <b>withdraw-cli</b>(1).</p>
