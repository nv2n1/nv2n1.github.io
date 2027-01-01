---
title: "lou_trace(1)"
name: "lou_trace"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lou_trace/"
description: "lou_trace – A tool to list all the rules that were used for a Braille translation"
---

<p>lou_trace – A tool to list all the rules that were used for a Braille translation</p> <h2>SYNOPSIS</h2>
<pre><code>lou_trace [OPTIONS] TABLE[,TABLE,...]</code></pre><h2>DESCRIPTION</h2>
<p>Examine and debug Braille translation tables. This program allows you to inspect liblouis translation tables by printing out the list of applied translation rules for a given input.</p>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>display version information and exit</dd> 
<dt><b>-f</b>, <b>--forward</b></dt> 
<dd>forward translation using the given table</dd> 
<dt><b>-b</b>, <b>--backward</b></dt> 
<dd>backward translation using the given table</dd> 
<dt><b>--noContractions</b></dt> 
<dd>Use no contractions</dd> 
<dt><b>--dotsIO</b></dt> 
<dd>Display dot patterns</dd> 
<dt><b>--ucBrl</b></dt> 
<dd>Use Unicode Braille patterns</dd> 
<dt><b>--noUndefined</b></dt> 
<dd>Disable output of undefined dot numbers during back-translation</dd> 
<dt><b>--partialTrans</b></dt> 
<dd>Use partial back-translation If neither <b>-f</b> nor <b>-b</b> are specified forward translation is assumed</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Bert Frees.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to liblouis-liblouisxml@freelists.org. <br/> Liblouis home page: &lt;http://www.liblouis.io&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2024 Swiss Library for the Blind, Visually Impaired and Print Disabled. License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>lou_trace</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>lou_trace</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info liblouis</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
