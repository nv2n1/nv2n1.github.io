---
title: "cleartrans-cli(1)"
name: "cleartrans-cli"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cleartrans-cli/"
description: "cleartrans-cli – interactively clear transactions in a ledger file"
---

<p>cleartrans-cli – interactively clear transactions in a ledger file</p> <h2>SYNOPSIS</h2>
<pre><code>cleartrans</code></pre><h2>DESCRIPTION</h2>
<p><b>cleartrans-cli</b> is a text program for quickly clearing transactions in a ledger file.</p>
<p>This program looks for all uncleared transactions in the ledger file, whose effective date is not in the future. For each such transaction, it asks whether the transaction should be cleared, and prompts for an effective date for the transaction.</p>
<p>The resulting ledger is written to a new file, and atomically renamed to the original filename. This prevents accidental loss of data.</p>
<p>The program must be supplied with location of the ledger file to work with. The location of the file is determined using the following mechanisms, in this order. The first mechanism which yields a result, wins.</p> <h2>ENVIRONMENT</h2>
<p>The following environment variable is recognized by this program:</p>
<dl> 
<dt><b>LEDGER_FILE</b></dt> 
<dd>Path to ledger file to work with.</dd>
</dl> <h2>FILES</h2>
<p>The config file for <b><a href="/docs/linux/man/1-ledger/">ledger</a></b>(1), namely file <b>.ledgerrc</b> in user's home directory is scanned looking for the following option.</p>
<dl> 
<dt><b>--file FILE</b></dt> 
<dd>Path to ledger file to work with.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ledger/">ledger</a></b>(1), <b>addtrans</b>(1), <b>sellstock-cli</b>(1), <b>sorttrans-cli</b>(1), <b>withdraw-cli</b>(1).</p>
