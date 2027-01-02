---
title: "addtrans(1)"
name: "addtrans"
section: "1"
letter: "a"
url: "/docs/linux/man/1-addtrans/"
description: "addtrans – interactively add transactions to a ledger file"
---

<p>addtrans – interactively add transactions to a ledger file</p> <h2>SYNOPSIS</h2>
<pre><code>addtrans [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>addtrans</b> is a graphical application for quickly adding new transactions to a ledger file.</p>
<p>A tutorial for using this program, with screenshots, is available at <b>/usr/share/doc/ledgerhelpers/addtrans.html</b></p>
<p>The program must be supplied with locations of the ledger and price database files to work with. The location of each file is determined independently, using the following mechanisms, in this order. The first mechanism which yields a result, wins.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>,</dt> 
<dd><b>--help</b> Show help message and exit.</dd> 
<dt><b>--file FILE</b></dt> 
<dd>Specify path to ledger file to work with.</dd> 
<dt><b>--price-db PRICEDB</b></dt> 
<dd>Specify path to ledger price database to work with.</dd> 
<dt><b>--debug</b></dt> 
<dd>Turn on debugging output, may be useful for developers.</dd>
</dl> <h2>ENVIRONMENT</h2>
<p>The following environment variables are recognized by this program:</p>
<dl> 
<dt><b>LEDGER_FILE</b></dt> 
<dd>Path to ledger file to work with.</dd> 
<dt><b>LEDGER_PRICE_DB</b></dt> 
<dd>Path to ledger price database to work with.</dd>
</dl> <h2>FILES</h2>
<p>The config file for <b><a href="/docs/linux/man/1-ledger/">ledger</a></b>(1), namely file <b>.ledgerrc</b> in user's home directory is scanned looking for the following options.</p>
<dl> 
<dt><b>--file FILE</b></dt> 
<dd>Path to ledger file to work with.</dd> 
<dt><b>--price-db PRICEDB</b></dt> 
<dd>Path to ledger price database to work with.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ledger/">ledger</a></b>(1), <b>cleartrans-cli</b>(1), <b>sellstock-cli</b>(1), <b>sorttrans-cli</b>(1), <b>withdraw-cli</b>(1). <br/> A tutorial for using this program, with screenshots, is available at <b>/usr/share/doc/ledgerhelpers/addtrans.html</b></p>
