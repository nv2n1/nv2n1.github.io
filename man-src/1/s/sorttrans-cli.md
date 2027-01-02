---
title: "sorttrans-cli(1)"
name: "sorttrans-cli"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sorttrans-cli/"
description: "sorttrans-cli – sorts a ledger file in chronological order"
---

<p>sorttrans-cli – sorts a ledger file in chronological order</p> <h2>SYNOPSIS</h2>
<pre><code>sorttrans-cli [options]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-y</b></dt> 
<dd>Write back the file immediately, without showing the differences.</dd> 
<dt><b>-h</b>,</dt> 
<dd><b>--help</b> Show help message and exit.</dd> 
<dt><b>--file FILE</b></dt> 
<dd>Specify path to ledger file to work with.</dd> 
<dt><b>--price-db PRICEDB</b></dt> 
<dd>Specify path to ledger price database to work with.</dd> 
<dt><b>--debug</b></dt> 
<dd>Turn on debugging output, may be useful for developers.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>sorttrans-cli</b> is a text program for sorting a ledger in chronological order.</p>
<p>The program loads the ledger file and sorts the transactions in memory. Then, depending on the command-line options, it either writes the sorted file back, or invokes <b>meld</b> with the original and sorted version shown, for interactive editing.</p>
<p>The program must be supplied with location of the ledger file to work with. If not supplied using the command-line option <b>--file</b>, the location of the file is determined using the following mechanisms, in this order. The first mechanism which yields a result, wins.</p> <h2>ENVIRONMENT</h2>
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
<p><b><a href="/docs/linux/man/1-ledger/">ledger</a></b>(1), <b><a href="/docs/linux/man/1-meld/">meld</a></b>(1), <b>addtrans</b>(1), <b>cleartrans-cli</b>(1), <b>sellstock-cli</b>(1), <b>withdraw-cli</b>(1).</p>
