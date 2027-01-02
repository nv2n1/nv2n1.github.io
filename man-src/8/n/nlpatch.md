---
title: "nlpatch(8)"
name: "nlpatch"
section: "8"
letter: "n"
url: "/docs/linux/man/8-nlpatch/"
description: "nlpatch – Patches a nodelist"
---

<p><b>nlpatch</b> - Patches a nodelist</p> <h2>SYNOPSIS</h2>
<pre><code>nlpatch [-h] [-x verbosity] [-I file] nodelist nodediff</code></pre><h2>DESCRIPTION</h2>
<p><i>Nlpatch patches a nodelist.</i></p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Display a short help message.</dd> 
<dt><b>-x Verbosity</b></dt> 
<dd>Set the debug verbosity. <b>Verbosity</b> may be a number from 0 to 32 to set 'on' bits from 1 to number, or a string of letters where 'a' = bit 1, 'b' = bit 2, etc. up to bit 26.</dd> 
<dt><b>-I File</b></dt> 
<dd>Use the alternate configuration file <b>File.</b></dd>
</dl> <h2>RETURN CODES</h2>
<table> <tr> <td>0</td> <td>Successfull</td> </tr> <tr> <td>1</td> <td>command line usage error</td> </tr> <tr> <td>2</td> <td>cannot open some files</td> </tr> <tr> <td>3</td> <td>could not read some files</td> </tr> <tr> <td>4</td> <td>CRC error</td> </tr> <tr> <td>5</td> <td>unknown command line</td> </tr> <tr> <td>6</td> <td>diff does not match old list</td> </tr>
</table> <h2>DEBUG VERBOSITY</h2>
<table> <tr> <td>d</td> <td>lock files</td> </tr> <tr> <td>f</td> <td>aka matching</td> </tr> <tr> <td>g</td> <td>outbound directories</td> </tr> <tr> <td>h</td> <td>call</td> </tr> <tr> <td>j</td> <td>session handshake</td> </tr> <tr> <td>k</td> <td>file transfer</td> </tr> <tr> <td>l</td> <td>filelist</td> </tr> <tr> <td>m</td> <td>nodelist flags</td> </tr> <tr> <td>r</td> <td>modem</td> </tr> <tr> <td>t</td> <td>nodelist index</td> </tr> <tr> <td>z</td> <td>hydra protocol</td> </tr>
</table> <h2>FILES</h2>
<dl> 
<dt><b>$IFLIBDIR/config</b></dt> 
<dd>Runtime configuration file.</dd> 
<dt><b>nodelist.???</b></dt> 
<dd>A list of nodes in an FTN network.</dd>
</dl> <h2>SEE ALSO</h2>
<p>ifmail(8), ifpack(8), ifunpack(8), iftoss(8), <a href="/docs/linux/man/8-mgetty/">mgetty</a>(8), getty(1)</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Some ideas taken from Fidogate/RFmail package, written by Teemu Torma and hacked by Martin Junius. <br/> Some tcp code taken from JE version, written by Tsuneo Tanaka &lt;ttan@twics.com&gt;</p>
<p>1993, 1994 Eugene Crosser</p>
<p>This is free software. You can do what you wish with it as long as this copyright notice is preserved.</p>
<p>Manpage and dbz-nodelist-index support by Christof Meerwald &lt;cmeerw@mail.htl.fh-sbg.ac.at&gt;</p>
<p>Many thanks to the institute of computer science in Salzburg/Austria and especially to Anton Hofmann &lt;hofmann@wst.edvz.sbg.ac.at&gt; who made further work possible during his lecture.</p>
