---

title: "simpos(1)"
name: "simpos"
section: "1"
letter: "s"
url: "/docs/linux/man/1-simpos/"
description: "simpos – Find position of a named object in the sky"
---

<p>simpos - Find position of a named object in the sky</p> <h2>Synopsis</h2>
<pre><code>simpos [options] [object name]</code></pre><h2>Description</h2>
<p><i>simpos</i> is a utility for finding the coordinates of any named object in the sky using the SIMBAD name resolver at either the CDS in Strasbourg or the ADS in Cambridge, MA. It can search SIMBAD, Vizier, and/or NED (NASA Extragalactic Database) in any order.</p> <h2>Options</h2>
<dl> 
<dt><b>object name</b></dt> 
<dd>Name of object for which to find coordinates.</dd> 
<dt><b>@listfile</b></dt> 
<dd>File with one object name per line.</dd> 
<dt><b>-a</b></dt> 
<dd>Print all information that is returned</dd> 
<dt><b>-b &lt;RA&gt; &lt;Dec&gt;</b></dt> 
<dd>Output B1950 (FK4) coordinates instead of default J2000 (FK5)</dd> 
<dt><b>-c</b></dt> 
<dd>Use the CDS server in Strasbourg, France rather than the default server at the Astrophysical Data System in Cambridge, Massachusetts, USA.</dd> 
<dt><b>-d</b></dt> 
<dd>Output RA and Dec in degrees instead of hh:mm:ss dd:mm:ss</dd> 
<dt><b>-e</b></dt> 
<dd>Output ecliptic coordinates</dd> 
<dt><b>-g</b></dt> 
<dd>Output galactic coordinates</dd> 
<dt><b>-i</b></dt> 
<dd>Print object ID(s) returned</dd> 
<dt><b>-n</b></dt> 
<dd>Find coordinates using NED</dd> 
<dt><b>-s</b></dt> 
<dd>Find coordinates using SIMBAD</dd> 
<dt><b>-t</b></dt> 
<dd>Print output as tab-separated table</dd> 
<dt><b>-v</b></dt> 
<dd>Verbose listing of results of search</dd> 
<dt><b>-z</b></dt> 
<dd>Find coordinates in the Vizier catalogs  </dd>
</dl> <h2>See Also</h2>
<p>scat()</p>
 <h2>Web Page</h2>
<p>http://tdc-www.harvard.edu/software/wcstools/scat/</p>
 <h2>Author</h2>
<p>Jessica Mink, SAO (jmink@cfa.harvard.edu)</p>
