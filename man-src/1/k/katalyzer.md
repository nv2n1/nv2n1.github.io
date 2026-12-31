---

title: "katalyzer(1)"
name: "katalyzer"
section: "1"
letter: "k"
url: "/docs/linux/man/1-katalyzer/"
description: "katalyzer – analyzes Kate streams and displays various information about them."
---

<p>katalyzer – analyzes Kate streams and displays various information about them.</p>
 <h2>SYNOPSIS</h2>
<pre><code>katalyzer [-hV] [-l types] [-l!] [ infile ]</code></pre><h2>DESCRIPTION</h2>
<p><b>katalyzer</b> analyzes Kate streams and displays information about them. The type of information to select is selectable on the command line. Several multiplexed Kate streams may be analyzed at the same time.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Show command line help.</dd> 
<dt><b>-V</b></dt> 
<dd>Show version information.</dd> 
<dt><b>-l</b> types</dt> 
<dd>Select the types of information to log, from the list below. These characters may be concatenated in a single -l option, as, eg, <b>ls</b> does (eg, <b>katalyzer</b> -l Ttv). Refer to the <b>katalyzer</b> command line help for a fully up to date list of types. <br/> e: errors <br/> p: packet <br/> c: container specific information <br/> T: Timing <br/> t: text <br/> v: event <br/> d: dump page and packets <br/> S: statistics <br/> -: miscellaneous information that doesn't belong in any other type  </dd> 
<dt><b>-l!</b></dt> 
<dd>Shorthand to select all information to log.   </dd>
</dl> <h2>EXAMPLES</h2>
<p>Analyzes any Kate stream in an Ogg file:</p>
<p> <br/> katalyzer input.ogg</p>
<p>Analyzes any Kate stream in an Ogg file, displaying only errors:</p>
<p> <br/> katalyzer -l e input.ogg</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-katedec/">katedec</a></b>(1), <b><a href="/docs/linux/man/1-kateenc/">kateenc</a></b>(1)</p>
