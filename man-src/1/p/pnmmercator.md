---

title: "pnmmercator(1)"
name: "pnmmercator"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pnmmercator/"
description: "pnmmercator – transform a worldmap from rectangular projection to Mercator projection and vice-versa"
---

<p>pnmmercator – transform a worldmap from rectangular projection to Mercator projection and vice-versa</p>
 <h2>SYNOPSIS</h2>
<p>pnmmercator [-inverse] [-nomix] [-[v]verbose] [filename]</p><p>Minimum unique abbreviation of option is acceptable. You may use double hyphens instead of single hyphen to denote options.</p><h2>DESCRIPTION</h2>
<p>This program is part of <b><a href="/docs/linux/man/1-netpbm/">Netpbm</a></b>(1).</p>
<p>The <b>pnmmercator</b> utility, converts a rectangular projection worldmap to a Mercator projection format, as used for maps.google.com and many other online maps. The map used as input for <b>pnmmercator</b> must have rows for -90 to 90 degrees latitude and columns for -180 to +180 degrees longitude. The file will typically be twice as wide as high, but this is not a requirement. The output file will be using the <a href="http://en.wikipedia.org/wiki/Mercator_projection">Mercator projection</a> and will get double the height of the input file.</p>
<p>Maps using the Mercator projection are stretched more the closer a row is to the North or South Pole. The last few degrees (&gt; 85 or &lt; -85 degrees) are not part of a Mercator map at all because they would be stretched too much and the rows close to the edge will show banding, because they originate from the same row in the original map.</p>
<p>To overcome this, the program will by default do interpolation of pixel colors, which will eliminate the banding effect, but will cause some blurring of the output. With the -nomix option, this interpolation of colors isn't applied. You can obtain the highest quality output by starting with an input map of high resolution, so that you can follow the <b>pnmmercator</b> transformation with a <b>pamscale</b> reduction in size.</p>
<p>This program can also convert a Mercator projection map back to a rectangular projection based. As said, the Mercator map doesn't have information about the latitudes close to the poles. Therefore the top rows in the output image will be identical and copied from the row corresponding with latitude of 85 degrees. The same at the bottom of the map.</p>
<p>Pnmmercator doesn't have any provision for scaling the image. You can scale by piping the output of the program through Netpbm programs such as <b>pamscale</b>.</p>
<p>You can find maps to be used as input at <b>flatplanet.sourceforge.net</b>(1) or <a href="http://www.evl.uic.edu/pape/data/Earth/">uic.edu/pape</a> .</p>
<p>The point of a Mercator projection map is that compass directions work on it. If you draw a straight line northeast from some point on the Mercator map, the line traces the course you would sail if you sailed a compass bearing of northeast from that spot. Naturally, primitive navigators appreciated that. The biggest drawback of Mercator is that areas to the north and south appear much larger than they are in real life. For example, Greenland appears to be larger than South America even though it only a ninth as large. Note that areas away from the equator are stretched north-south as well as east-west.</p>
<p>A rectangular projection is one where vertical distance is proportional to angular latitude distance of the represented area and horizontal distance is proportional to angular longitude.</p>

 <h2>PARAMETERS</h2>
<p><b></b><i>filename</i><b></b><i> is the name of the input file. If you don't specify</i> <i>this, </i><b>pnmmercator</b><i> reads the image from standard Input.</i></p>
 <h2>OPTIONS</h2>
<p>In addition to the options common to all programs based on libnetpbm (most notably <b>-quiet</b>, see <a href="index.html#commonoptions"> <br/> Common Options</a> ), <b>pnmmercator</b> recognizes the following command line options:</p>

<dl> 
<dt><b>-inverse</b></dt> 
<dd> <p>With this option a conversion from Mercator to degrees is applied.The output image will have half the height of the input map.</p>  </dd> 
<dt><b>-nomix</b></dt> 
<dd> <p>Default behaviour is that color blending is applied in between two adjacent rows. If you specify the -nomix parameter there is no blending. The consequence is a banding at the top and bottom of the map. With this option, the output map will also consist of exactly the same colors as the input.</p>  </dd> 
<dt><b>-verbose</b> and <b>-vverbose</b></dt> 
<dd> <p>This parameter outputs some additional information. If you double the 'v', it will output debug data about the lat/long degree and Mercator conversions.</p>    </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>pnm</b>(1) and <b><a href="/docs/linux/man/1-pamscale/">pamscale</a></b>(1) <b><a href="/docs/linux/man/1-ppmglobe/">ppmglobe</a></b>(1)</p>
 <h2>HISTORY</h2>
<p><b>pnmmercator</b> was new in Netpbm 10.49 (December 2009).</p>
 <h2>AUTHORS</h2>
<p><i>Willem van Schaik</i> (of <b>pnmtopng</b>/<b>pngtopnm</b> fame) wrote this program in October 2009 and suggested it for inclusion in Netpbm.</p> <h2>DOCUMENT SOURCE</h2>
<p>This manual page was generated by the Netpbm tool 'makeman' from HTML source. The master documentation is at</p>
<dl> 
 
<dd><b>http://netpbm.sourceforge.net/doc/pnmmercator.html</b></dd>
</dl>
