---

title: "skycoor(1)"
name: "skycoor"
section: "1"
letter: "s"
url: "/docs/linux/man/1-skycoor/"
description: "skycoor – Convert coordinates"
---

<p>skycoor - Convert coordinates</p> <h2>Synopsis</h2>
<pre><code>skycoor [-bdgjv] [-n ndec] ra1 dec1 sys1 ... ran decn sysn
or
skycoor [-vbjg] [-n ndec] @listfile</code></pre><h2>Description</h2>
<p><i>skycoor</i> converts coordinates between the J2000, B1950, and galactic coordinate systems, rounding to a specified number of decimal places and printing in degrees or hh:mm:ss.sss dd:mm:ss.sss. Input coordinates may also be in either format, and the system (J2000, B1950, or galactic) may be in upper or lower case. No spaces are allowed within the individual coordinates</p> <h2>Options</h2>
<dl> 
<dt><b>-b</b></dt> 
<dd>B1950 (FK4) output</dd> 
<dt><b>-d</b></dt> 
<dd>RA and Dec output in degrees</dd> 
<dt><b>-e</b></dt> 
<dd>Ecliptic longitude and latitude output</dd> 
<dt><b>-g</b></dt> 
<dd>Galactic longitude and latitude output</dd> 
<dt><b>-i r|d|</b></dt> 
<dd>Input units (r=radians, d=degrees, else hh:mm:sss dd:mm:sss)</dd> 
<dt><b>-j</b></dt> 
<dd>J2000 (FK5) output</dd> 
<dt><b>-n &lt;num&gt;</b></dt> 
<dd>Number of decimal places in output RA seconds</dd> 
<dt><b>-o &lt;num&gt;</b></dt> 
<dd>Offset coordinates by this many arcseconds</dd> 
<dt><b>-p</b></dt> 
<dd>RA and Dec proper motion in milliarcseconds/year</dd> 
<dt><b>-q</b></dt> 
<dd>Output system, including equinox</dd> 
<dt><b>-r &lt;RA&gt; &lt;Dec&gt; &lt;RA&gt; &lt;Dec&gt;</b></dt> 
<dd>Angular separation between two RA, Dec pairs</dd> 
<dt><b>-s</b></dt> 
<dd>Output ra= dec= epoch= radecsys= for sethead</dd> 
<dt><b>-v</b></dt> 
<dd>Print more intermediate information</dd> 
<dt><b>-w</b></dt> 
<dd>Convert RA, Dec equatorial coordinates to x,y,z</dd> 
<dt><b>-x</b></dt> 
<dd>Convert x,y,z equatorial coordinates to RA, Dec</dd> 
<dt><b>-y &lt;epoch&gt;</b></dt> 
<dd>Epoch of coordinates in years  </dd>
</dl> <h2>Author</h2>
<p>Jessica Mink, SAO (jmink@cfa.harvard.edu)</p>
