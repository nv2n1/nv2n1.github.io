---
title: "ifindex(8)"
name: "ifindex"
section: "8"
letter: "i"
url: "/docs/linux/man/8-ifindex/"
description: "ifindex – Create nodelist index"
---

<p><b>ifindex</b> - Create nodelist index</p> <h2>SYNOPSIS</h2>
<pre><code>ifindex [-h] [-x verbosity] [-I file]</code></pre><h2>DESCRIPTION</h2>
<p><i>Ifindex</i> creates a nodelist index which is used by ifcico for faster nodelist lookups.</p>
<p>Depending on the OPTIONS set when compiling the program, one of 3 different nodelist indices will be generated: a <i>db-</i> a <i>(g)dbm-</i> or a <i>dbz-</i> version. The <i>dbz-</i> type nodelist-index has some advantages (smaller indices and faster index generation) over the other 2 types but is currently only in <b>PRE-ALPHA</b> state - you should also read the README before using this type of nodelist-index.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Display a short help message.</dd> 
<dt><b>-x Verbosity</b></dt> 
<dd>Set the debug verbosity. <b>Verbosity</b> may be a number from 0 to 32 to set 'on' bits from 1 to number, or a string of letters where 'a' = bit 1, 'b' = bit 2, etc. up to bit 26.</dd> 
<dt><b>-I File</b></dt> 
<dd>Use the alternate configuration file <b>File.</b></dd>
</dl> <h2>RETURN CODES</h2>
<table> <tr> <td>0</td> <td>Successfull</td> </tr> <tr> <td>64</td> <td>command line usage error</td> </tr> <tr> <td>65</td> <td>error reading config file</td> </tr>
</table> <h2>DEBUG VERBOSITY</h2>
<table> <tr> <td>d</td> <td>lock files</td> </tr> <tr> <td>f</td> <td>aka matching</td> </tr> <tr> <td>g</td> <td>outbound directories</td> </tr> <tr> <td>h</td> <td>call</td> </tr> <tr> <td>j</td> <td>session handshake</td> </tr> <tr> <td>k</td> <td>file transfer</td> </tr> <tr> <td>l</td> <td>filelist</td> </tr> <tr> <td>m</td> <td>nodelist flags</td> </tr> <tr> <td>r</td> <td>modem</td> </tr> <tr> <td>t</td> <td>nodelist index</td> </tr> <tr> <td>z</td> <td>hydra protocol</td> </tr>
</table> <h2>FILES</h2>
<dl> 
<dt><b>$IFLIBDIR/config</b></dt> 
<dd>Runtime configuration file.</dd> 
<dt><b>nodelist.???</b></dt> 
<dd>A list of nodes in an FTN network.</dd>
</dl> <h2>SEE ALSO</h2>
<p>ifcico(8), ifinfo(8)</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Some ideas taken from Fidogate/RFmail package, written by Teemu Torma and hacked by Martin Junius. <br/> Some tcp code taken from JE version, written by Tsuneo Tanaka &lt;ttan@twics.com&gt;</p>
<p>1993, 1994 Eugene Crosser</p>
<p>This is free software. You can do what you wish with it as long as this copyright notice is preserved.</p>
<p>Manpage and dbz-nodelist-index support by Christof Meerwald &lt;cmeerw@mail.htl.fh-sbg.ac.at&gt;</p>
<p>Many thanks to the institute of computer science in Salzburg/Austria and especially to Anton Hofmann &lt;hofmann@wst.edvz.sbg.ac.at&gt; who made further work possible during his lecture.</p>
