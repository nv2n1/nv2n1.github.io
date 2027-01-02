---
title: "withdraw-cli(1)"
name: "withdraw-cli"
section: "1"
letter: "w"
url: "/docs/linux/man/1-withdraw-cli/"
description: "withdraw-cli – record multi-currency ATM withdrawals in a ledger file"
---

<p>withdraw-cli – record multi-currency ATM withdrawals in a ledger file</p> <h2>SYNOPSIS</h2>
<pre><code>withdraw</code></pre><h2>DESCRIPTION</h2>
<p><b>withdraw-cli</b> is a text program for quickly entering cash withdrawal transactions in a ledger file.</p>
<p>This program interactively asks for accounts and withdrawn and deposited amounts, and adds a transaction to the ledger file after confirmation.</p>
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
<p><b><a href="/docs/linux/man/1-ledger/">ledger</a></b>(1), <b>addtrans</b>(1), <b>cleartrans-cli</b>(1), <b>sellstock-cli</b>(1), <b>sorttrans-cli</b>(1).</p>
