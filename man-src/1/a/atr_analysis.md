---
title: "ATR_analysis(1)"
name: "atr_analysis"
section: "1"
letter: "a"
url: "/docs/linux/man/1-atr_analysis/"
description: "ATR_analysis – analyse a smart card ATR"
---

<p>ATR_analysis – analyse a smart card ATR</p> <h2>SYNOPSIS</h2>
<pre><code>ATR_analysis [ATRstring]</code></pre><h2>DESCRIPTION</h2>
<p><b>ATR_analysis</b> is used to parse the ATR (Answer To Reset) sent by a smart card.</p>
<p>The command also tries to find the card model using an ATR database stored in a text file called <i>smartcard_list.txt</i>.</p>
<p>The <i>smartcard_list.txt</i> file is searched in <i>$XDG_CACHE_HOME/smartcard_list.txt</i>, <i>$HOME/.smartcardlist.txt</i> and <i>/usr/share/pcsc/smartcard_list.txt</i>.</p>
<p>Example: <br/> $ ATR_analysis '3B A7 00 40 18 80 65 A2 08 01 01 52' <br/> ATR: 3B A7 00 40 18 80 65 A2 08 01 01 52 <br/> + TS = 3B --&gt; Direct Convention <br/> + T0 = A7, Y(1): 1010, K: 7 (historical bytes) <br/> TB(1) = 00 --&gt; Programming Param P: 0, I: 0 <br/> TD(1) = 40 --&gt; Y(i+1) = 0100, Protocol T = 0 <br/> ----- <br/> TC(2) = 18 --&gt; Work waiting time: 960 x 24 x (Fi/F) <br/> + Historical bytes: 80 65 A2 08 01 01 52</p>
<p> <br/> Possibly identified card: <br/> 3B A7 00 40 18 80 65 A2 08 01 01 52 <br/> Gemplus GPK8000</p> <h2>BUGS</h2>
<p>Maybe many bugs since I am not a ISO 7816 expert.</p> <h2>FILES</h2>
<p><i>smartcard_list.txt</i></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-pcscd/">pcscd</a></b>(8), <b><a href="/docs/linux/man/1-pcsc_scan/">pcsc_scan</a></b>(1)</p> <h2>AUTHOR</h2>
<p>Ludovic Rousseau &lt;ludovic.rousseau@free.fr&gt;</p>
