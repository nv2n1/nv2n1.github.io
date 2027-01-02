---
title: "Net::GPSD3::Return::SKY(3)"
name: "net-gpsd3-return-sky"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-gpsd3-return-sky/"
description: "Net::GPSD3::Return::SKY – Net::GPSD3 Return SKY Object"
---

<p>Net::GPSD3::Return::SKY – Net::GPSD3 Return SKY Object</p>  <h2>DESCRIPTION</h2>
<p>Provides a Perl object interface to the SKY object returned by the GPSD daemon.</p>
<p>An example JSON object:</p>
<p><i>Protcol 3.1 versions</i></p>

<pre>  {
    &quot;class&quot;:&quot;SKY&quot;,
    &quot;tag&quot;:&quot;MID4&quot;,
    &quot;device&quot;:&quot;/dev/ttyUSB0&quot;,
    &quot;time&quot;:1253593665.430,
    &quot;hdop&quot;:23.60,
    &quot;reported&quot;:9,
    &quot;satellites&quot;:
      [
        {&quot;PRN&quot;:15,&quot;el&quot;:77,&quot;az&quot;:123,&quot;ss&quot;:0, &quot;used&quot;:false},
        {&quot;PRN&quot;:18,&quot;el&quot;:25,&quot;az&quot;:268,&quot;ss&quot;:0, &quot;used&quot;:false},
        {&quot;PRN&quot;:27,&quot;el&quot;:13,&quot;az&quot;:150,&quot;ss&quot;:0, &quot;used&quot;:false},
        {&quot;PRN&quot;:29,&quot;el&quot;:47,&quot;az&quot;:228,&quot;ss&quot;:0, &quot;used&quot;:false},
        {&quot;PRN&quot;:5, &quot;el&quot;:39,&quot;az&quot;:58, &quot;ss&quot;:46,&quot;used&quot;:true },
        {&quot;PRN&quot;:21,&quot;el&quot;:41,&quot;az&quot;:309,&quot;ss&quot;:33,&quot;used&quot;:true },
        {&quot;PRN&quot;:10,&quot;el&quot;:32,&quot;az&quot;:61, &quot;ss&quot;:40,&quot;used&quot;:true },
        {&quot;PRN&quot;:8, &quot;el&quot;:12,&quot;az&quot;:48, &quot;ss&quot;:40,&quot;used&quot;:true },
        {&quot;PRN&quot;:2, &quot;el&quot;:9, &quot;az&quot;:124,&quot;ss&quot;:0, &quot;used&quot;:false}
      ]
  }
</pre>
<p><i>Protcol 3.4 versions</i></p>

<pre>  {
    &quot;class&quot;:&quot;SKY&quot;,
    &quot;tag&quot;:&quot;0x0120&quot;,
    &quot;device&quot;:&quot;/dev/cuaU0&quot;,
    &quot;xdop&quot;:0.58,
    &quot;ydop&quot;:0.96,
    &quot;vdop&quot;:1.92,
    &quot;tdop&quot;:1.14,
    &quot;hdop&quot;:1.90,
    &quot;gdop&quot;:2.93,
    &quot;pdop&quot;:2.70,
    &quot;satellites&quot;:[
      {&quot;PRN&quot;:17,&quot;el&quot;:76,&quot;az&quot;:174,&quot;ss&quot;:34,&quot;used&quot;:true},
      {&quot;PRN&quot;:28,&quot;el&quot;:57,&quot;az&quot;:38,&quot;ss&quot;:30,&quot;used&quot;:false},
      {&quot;PRN&quot;:27,&quot;el&quot;:22,&quot;az&quot;:314,&quot;ss&quot;:18,&quot;used&quot;:true},
      {&quot;PRN&quot;:7,&quot;el&quot;:15,&quot;az&quot;:127,&quot;ss&quot;:29,&quot;used&quot;:true},
      {&quot;PRN&quot;:15,&quot;el&quot;:31,&quot;az&quot;:297,&quot;ss&quot;:27,&quot;used&quot;:true},
      {&quot;PRN&quot;:11,&quot;el&quot;:18,&quot;az&quot;:54,&quot;ss&quot;:28,&quot;used&quot;:false},
      {&quot;PRN&quot;:24,&quot;el&quot;:18,&quot;az&quot;:63,&quot;ss&quot;:29,&quot;used&quot;:false},
      {&quot;PRN&quot;:9,&quot;el&quot;:4,&quot;az&quot;:313,&quot;ss&quot;:18,&quot;used&quot;:false},
      {&quot;PRN&quot;:8,&quot;el&quot;:45,&quot;az&quot;:117,&quot;ss&quot;:33,&quot;used&quot;:true},
      {&quot;PRN&quot;:26,&quot;el&quot;:49,&quot;az&quot;:245,&quot;ss&quot;:37,&quot;used&quot;:true},
      {&quot;PRN&quot;:4,&quot;el&quot;:5,&quot;az&quot;:170,&quot;ss&quot;:17,&quot;used&quot;:false},
      {&quot;PRN&quot;:138,&quot;el&quot;:44,&quot;az&quot;:157,&quot;ss&quot;:40,&quot;used&quot;:true}
    ]
  }
</pre> <h2>METHODS PROPERTIES</h2> <h3>class</h3>
<p>Returns the object class</p> <h3>string</h3>
<p>Returns the JSON string</p> <h3>parent</h3>
<p>Return the parent Net::GPSD object</p> <h3>device</h3> <h3>tag</h3> <h3>time</h3> <h3>timestamp</h3> <h3>datetime</h3> <h3>reported</h3>
<p>Count of satellites in view</p> <h3>used</h3>
<p>Count of satellites used in calculation</p> <h3>satellites</h3>
<p>Returns a list of satellite data structures.</p>

<pre>  my $satellites=$sky-&gt;satellites(); #[{},...]
  my @satellites=$sky-&gt;satellites(); #({},...)
</pre> <h3>Satellites</h3>
<p>Returns a list of Net::GPSD3::Return::Satellite objects.</p>

<pre>  my @satellites=$sky-&gt;Satellites; #(bless{},...)
  my $satellites=$sky-&gt;Satellites; #[bless{},...]
</pre> <h2>BUGS</h2>
<p>Log on RT and Send to gpsd-dev email list</p> <h2>SUPPORT</h2>
<p>DavisNetworks.com supports all Perl applications including this package.</p>
<p>Try gpsd-dev email list</p> <h2>AUTHOR</h2>
<pre>  Michael R. Davis
  CPAN ID: MRDVT
  STOP, LLC
  domain=&gt;michaelrdavis,tld=&gt;com,account=&gt;perl
  http://www.stopllc.com/
</pre> <h2>COPYRIGHT</h2>
<p>This program is free software licensed under the...</p>

<pre>  The BSD License
</pre>
<p>The full text of the license can be found in the LICENSE file included with this module.</p> <h2>SEE ALSO</h2>
<p>Net::GPSD3, DateTime, Net::GPSD3::Return::Unknown</p>
