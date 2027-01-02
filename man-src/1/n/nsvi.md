---
title: "nsvi(1)"
name: "nsvi"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nsvi/"
description: "nsvi – transfer a zone, edit it, then upload the edits"
---

<p>nsvi – transfer a zone, edit it, then upload the edits</p> <h2>SYNOPSIS</h2>
<pre><code>nsvi [-01cCdDghvV] [-k keyfile] [-y [hmac:]name:key]
[-S mode|num] [-s server] &lt;zone&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <b>nsvi</b> program makes an AXFR request for the zone, runs your editor so you can make whatever changes you require, then it runs <b>nsdiff</b> | <b>nsupdate</b> to push those changes to the server.</p>
<p>Automatically-maintained DNSSEC records are stripped from the zone before it is passed to your editor, and you do not need to manually adjust the SOA serial number.</p> <h2>OPTIONS</h2>
<p>Most <b>nsvi</b> options are passed to <b>nsdiff</b> and some to <b>nsupdate</b>.</p>
<dl> 
<dt><b>-h</b></dt> 
<dd>Display this documentation.</dd> 
<dt><b>-V</b></dt> 
<dd>Display version information.</dd> 
<dt><b>-v</b></dt> 
<dd>Verbose mode.</dd> 
<dt><b>-n</b></dt> 
<dd>Interactive confirmation. <p>When you quit the editor, you will be shown the changes, then asked whether to make the update (press <b>U</b> or <b>Y</b>), edit again (press <b>E</b> or <b>R</b>), or quit (press another key).</p> </dd> 
<dt><b>-01cCdD</b></dt> 
 
<dt><b>-S</b> <b>mode</b>|<i>num</i></dt> 
<dd>These options are passed to <b>nsdiff</b>. For details see the nsdiff manual.</dd> 
<dt><b>-s</b> <i>server</i>[#<i>port</i>]</dt> 
<dd>Transfer the zone from the server given in this option, and send the update request to the same place. You can specify the server host name or IP address, optionally followed by a &quot;#&quot; and the port number. <p>If you do not use the <b>-s</b> option, the zone will be transferred from <i>localhost</i>, and <b>nsvi</b> will use <b>nsupdate</b> <b>-l</b> to update the zone.</p> </dd> 
<dt><b>-g</b></dt> 
<dd>Passed to <b>nsupdate</b> to use GSS-TSIG for UPDATE.</dd> 
<dt><b>-k</b> <i>keyfile</i></dt> 
<dd>TSIG key file, passed to <b>dig</b>, <b>nsdiff</b>, and <b>nsupdate</b>.</dd> 
<dt><b>-y</b> [<i>hmac</i>:]<i>name</i>:<i>key</i></dt> 
<dd>Literal TSIG key, passed to <b>dig</b>, <b>nsdiff</b>, and <b>nsupdate</b>.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>TMPDIR</b></dt> 
<dd>Location for temporary files.</dd> 
<dt><b>VISUAL</b></dt> 
 
<dt><b>EDITOR</b></dt> 
<dd>Which editor to use. $VISUAL is used if it is set, otherwise $EDITOR, otherwise <b>vi</b>.</dd>
</dl> <h2>VERSION</h2>
<pre>  This is nsvi-1.85 &lt;https://dotat.at/prog/nsdiff/&gt;
  Written by Tony Finch &lt;fanf2@cam.ac.uk&gt; &lt;dot@dotat.at&gt;
  at Cambridge University Information Services.
  You may do anything with this. It has no warranty.
</pre> <h2>ACKNOWLEDGMENTS</h2>
<p>Thanks to Tristan Le Guern for the <b>-n</b> option and Mantas Mikulėnas for the <b>-g</b> option. Thanks to David McBride and Petr Menšík for providing useful feedback.</p> <h2>SEE ALSO</h2>
<p><b>nsdiff</b>(1), <b><a href="/docs/linux/man/1-nsupdate/">nsupdate</a></b>(1), <b><a href="/docs/linux/man/1-dig/">dig</a></b>(1).</p>
