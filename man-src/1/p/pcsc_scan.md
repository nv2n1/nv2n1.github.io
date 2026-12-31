---

title: "pcsc_scan(1)"
name: "pcsc_scan"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pcsc_scan/"
description: "pcsc_scan – regularly scans every PC/SC readers connected to the host"
---

<p>pcsc_scan – regularly scans every PC/SC readers connected to the host</p> <h2>SYNOPSIS</h2>
<pre><code>pcsc_scan [options]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents the <b>pcsc_scan</b> command.</p>
<p><b>pcsc_scan</b> is a program that regularly scans every PC/SC readers connected to the host and display the status of the cards inserted in the readers.</p>
<p>The normal way to exit the program is to use Control-C.</p>
<p>When <b>pcsc_scan</b> is started it asks <b>PC/SC layer</b> the list of available smart card readers. The list is printed. A sequence number is printed before each reader.</p>
<p>Example: <br/> PC/SC device scanner <br/> V 1.6.2 (c) 2001-2022, Ludovic Rousseau &lt;ludovic.rousseau@free.fr&gt; <br/> Scanning present readers... <br/> 0: Gemalto PC Twin Reader</p>
<p>When a card is inserted in any reader some information is printed:</p>
<dl> 
<dt>date and time:</dt> 
<dd>Mon Oct 2 21:01:40 2023</dd> 
<dt>reader name:</dt> 
<dd>Reader 0: Gemalto PC Twin Reader</dd> 
<dt>card state and occurred event:</dt> 
<dd>Card state: Card inserted,</dd> 
<dt>ATR in case of card insertion:</dt> 
<dd>ATR: 3B 82 00 86 1E</dd> 
<dt>print an ATR analysis if the <b>ATR_analysis</b> command is available:</dt> 
<dd>ATR: 3B 82 00 86 1E <br/> + TS = 3B --&gt; Direct Convention <br/> + T0 = 82, Y(1): 1000, K: 2 (historical bytes) <br/> TD(1) = 00 --&gt; Y(i+1) = 0000, Protocol T = 0 <br/> ----- <br/> + Historical bytes: 86 1E</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>print help</dd> 
<dt><b>-V</b></dt> 
<dd>print version number</dd> 
<dt><b>-n</b></dt> 
<dd>do not print ATR analysis. Use this option if <b>ATR_analysis</b> is not available for example.</dd> 
<dt><b>-r</b></dt> 
<dd>prints the list of readers and then exits.</dd> 
<dt><b>-c</b></dt> 
<dd>prints the list of cards and then exits.</dd> 
<dt><b>-s</b></dt> 
<dd>stress mode. Sends APDU commands to the card indefinitely (until the card or the reader is removed).</dd> 
<dt><b>-t secs</b></dt> 
<dd>specify time program should run, in seconds. The program will terminate when this time has passed.</dd> 
<dt><b>-d</b></dt> 
<dd>debug: prints what changed between .dwCurrentState and .dwEventState fields for each reader.</dd> 
<dt><b>-p</b></dt> 
<dd>Plug and Play: force the use of the &quot;\\?PnP?\Notification&quot; specific reader.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-pcscd/">pcscd</a></b>(8), <b>ATR_analysis</b>(1)</p> <h2>AUTHOR</h2>
<p>Ludovic Rousseau &lt;ludovic.rousseau@free.fr&gt;</p>
