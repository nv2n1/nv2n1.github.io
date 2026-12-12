---

title: "pcsc_scan(1)"
name: "pcsc_scan"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pcsc_scan/"
description: "pcsc_scan – regularly scans every PC/SC readers connected to the host"
---

<p> pcsc_scan &#8211; regularly scans every PC/SC readers connected to the host </p>
<h2>SYNOPSIS</h2>
<p> <code>pcsc_scan [</code><i>options</i><code>]</code></p>
<h2>DESCRIPTION</h2>
<p> This manual page documents briefly the <code>pcsc_scan</code> command. </p>
<p> <code>pcsc_scan</code> is a program that regularly scans every PC/SC readers connected to the host </p>
<p> The normal way to exit the program is to use Control-C. </p>
<p> When <code>pcsc_scan</code> is started it asks <code>pcscd</code> the list of available smart card readers. The list is printed. A sequence number is printed before each reader. </p>
<p> Example:<br/>
&nbsp;PC/SC device scanner<br/>
&nbsp;V 1.1.0&nbsp;(c)&nbsp;2001-2002, Ludovic Rousseau<br/>
&nbsp;PC/SC lite version: 1.1.1<br/>
&nbsp;0: GemPC410 0 0<br/>
&nbsp;1: GemPC430 0 0 </p>
<p> When a card is inserted in any reader some information is printed:</p>
<dl>
<dt>date and time:</dt>
<dd> Thu Jun 13 18:56:14 2002</dd>
<dt>reader name:</dt>
<dd> Reader 0 (GemPC410 0 0)</dd>
<dt>card state and occured event:</dt>
<dd> Card state: State has changed, Card inserted,</dd>
<dt>ATR in case of card insertion:</dt>
<dd> ATR: 3B 82 00 86 1E</dd>
<dt>print an ATR analysis if the <code>ATR_analysis</code> command is available:</dt>
<dd>
&nbsp;ATR: 3B 82 00 86 1E<br/>
&nbsp;+&nbsp;TS&nbsp;=&nbsp;3B &#8211;&gt;&nbsp;Direct Convention<br/>
&nbsp;+&nbsp;T0&nbsp;=&nbsp;82,&nbsp;Y(1): 1000, K: 2&nbsp;(historical bytes)<br/>
TD(1)&nbsp;=&nbsp;00 &#8211;&gt;&nbsp;Y(i+1)&nbsp;=&nbsp;0000, Protocol T&nbsp;=&nbsp;0<br/>
&nbsp;&#8212;&#8211;<br/>
&nbsp;+&nbsp;Historical bytes: 86 1E</dd></dl>
<h2>OPTIONS</h2>
<dl>
<dt><code>-h</code></dt>
<dd> print help</dd>
<dt><code>-V</code></dt>
<dd> print version number</dd>
<dt><code>-n</code></dt>
<dd> do not print ATR analysis</dd></dl>
<h2>SEE ALSO</h2>
<p> <code><a href="/docs/linux/man/8-pcscd/">pcscd</a></code>(8), <code>ATR_analysis</code>(1)</p>
<h2>AUTHOR</h2>
<p> Ludovic Rousseau &lt;ludovic.rousseau [at] free.fr&gt; </p>
