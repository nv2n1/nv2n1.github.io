---

title: "pbmtoppa(1)"
name: "pbmtoppa"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pbmtoppa/"
description: "pbmtoppa – convert PBM image to HP Printer Performance Architecture (PPA)"
---

<p>pbmtoppa – convert PBM image to HP Printer Performance Architecture (PPA)</p>
 <h2>SYNOPSIS</h2>
<pre><code>pbmtoppa [pbm_file [ppa_file]]</code></pre><h2>DESCRIPTION</h2>
<p>This program is part of <b><a href="/docs/linux/man/1-netpbm/">Netpbm</a></b>(1).</p>
<p><b>pbmtoppa</b> converts page images in PBM format to Hewlett Packard's PPA (Printer Performance Architecture) format, which is the data stream format expected by some HP &quot;Windows-only&quot; printers including the HP Deskjet 820C series, the HP DeskJet 720 series, and the HP DeskJet 1000 series.</p>
<p><i>pbm_file</i> is the file specification of the input file or <b>-</b> for Standard Input. The default is Standard Input.</p>
<p>The input file contains one or more PBM images, with each one being a single page. Each image must have the exact dimensions of a page (at 600 pixels per inch in both directions). Significantly, this is the format that Ghostscript produces.</p>
<p><i>ppa_file</i> is the file specification of the output file or <b>-</b> for Standard Output. The default is Standard Output.</p>
<p>To print Postscript on an HP PPA printer, just use Ghostscript with the <b>pbmraw</b> (or <b>pbm</b>) device driver.</p>
<p>You can generate a test page for use with this program with <b>pbmpage</b>.</p>
<p>You can also set up a printer filter so you can submit PBM input directly to your print queue. See the documentation for your print spooler for information on how to do that, or look in hp820install.doc for an example lpd print filter for Postscript and text files.</p>
<p>Sometimes, <b>pbmtoppa</b> generates a file which the printer will not print (because <b>pbmtoppa</b>'s input is unprintable). When this happens, all three lights blink to signal the error. This is usually because there is material outside of the printer's printable area. To make the file print, increase the margins via <b>pbmtoppa</b> options or a configuration file. See the section on calibration below.</p>
 <h3>About PPA</h3>
<p>The PPA printer language is a far lower level language than most. When you use a PPA printer, most of the processing that a conventional printer does is done instead on the computer end of the wire. In particular, <b>pbmtoppa</b> has to do &quot;swath cutting,&quot; and &quot;sweep formatting,&quot; which other printers do themselves. There is very little intelligence inside a PPA printer; <b>pbmtoppa</b> generates direct controls for the printer's hardware.</p>
<p>The design goal of PPA was to reduce the cost of a printer by exploiting computing resources already present in the computer that requests the printing. CPU power, ROM, and RAM requirements inside the printer are all reduced compared to a conventional printer.</p>
<p>PPA was new in 1997. It was preceded by Hewlett Packard's PCL (Printer Control Language) language. HP manufactured PPA printers for only a few years, and no one else ever did.</p>
 <h2>OPTIONS</h2>
<p>In addition to the options common to all programs based on libnetpbm (most notably <b>-quiet</b>, see <a href="index.html#commonoptions"> <br/> Common Options</a> ), <b>pbmtoppa</b> recognizes the following command line options:</p>

<dl> 
<dt><b>-v</b> <i>version</i></dt> 
<dd>printer version (720, 820, or 1000)  </dd> 
<dt><b>-x</b> <i>xoff</i></dt> 
<dd>horizontal offset adjustment in 1/600 inches.  </dd> 
<dt><b>-y</b> <i>yoff</i></dt> 
<dd>vertical offset adjustment in 1/600 inches.  </dd> 
<dt><b>-t</b> <i>topmarg</i></dt> 
<dd>top margin in 1/600 inches (default: 150 = 0.25 inch)  </dd> 
<dt><b>-l</b> <i>leftmarg</i></dt> 
<dd>left margin in 1/600 inches (default: 150 = 0.25 inch)  </dd> 
<dt><b>-r</b> <i>rightmarg</i></dt> 
<dd>right margin in 1/600 inches (default: 150 = 0.25 inch)  </dd> 
<dt><b>-b</b> <i>botmarg</i></dt> 
<dd>bottom margin in 1/600 inches (default: 150 = 0.25 inch)  </dd> 
<dt><b>-s</b> <i>paper</i></dt> 
<dd>paper size: <b>us</b> or <b>a4</b>. Default is <b>us</b>.  </dd> 
<dt><b>-d</b> <i>dpi</i></dt> 
<dd>Print resolution in dots per inch.  </dd> 
<dt><b>-f</b> <i>cfgfile</i></dt> 
<dd>Read parameters from the configuration file named <i>cfgfile</i>. See CONFIGURATION FILES   </dd>
</dl>
<p>The offset adjustments you specify with <b>-x</b> and <b>-y</b> accumulate. I.e. if you specify them multiple times, the total offset adjustment is the sum of the adjustments you specify. <b>-x 60 -x 120</b> is the same as <b>-x 180</b>.</p>
<p>The <b>-v</b> option undoes any preceding <b>-x</b> and <b>-y</b> options, leaving the horizontal and vertical adjustments their default values.</p>

 <h2>CONFIGURATION FILES</h2>
<p>You can use a configuration file to specify parameters rather than use invocation options. <b>pbmtoppa</b> processes the file <b>/etc/pbmtoppa.conf</b>, if it exists, before processing any options. It then processes each configuration file named by a <b>-f</b> option in order, applying the parameters from the configuration file as if they were invocation options used in the place of the <b>-f</b> option.</p>
<p>Configuration files have the following format:</p>

<pre><b>#</b><i>Comment</i>
<i>key1</i> <i>value1</i>
<i>key2</i> <i>value2</i>
[etc.]
</pre>
<p>Valid <i>key</i>s are <b>version</b>, <b>xoffset</b>, <b>yoffset</b>, <b>topmargin</b>, <b>leftmargin</b>, <b>rightmargin</b>, <b>bottommargin</b>, <b>papersize</b>, or any non-null prefix of these words. Valid values are the same as with the corresponding invocation parameters.</p>
 <h2>EXAMPLES</h2>
<p>Print a test pattern:</p>
<pre><b>pbmpage | pbmppa &gt;/dev/lp1</b>
</pre>
<p>Print three pages:</p>
<pre><b>cat page1.pbm page2.pbm page3.pbm | pbmppa &gt;/dev/lp1</b>
</pre>
<p>Print the Postscript file myfile.ps:</p>
<pre>gs -sDEVICE=rawpbm -q -dNOPAUSE -r600 \
   -sOutputFile=- myfile.ps ;\
| pbmtoppa | lpr
</pre>
 <h2>CALIBRATION</h2>
<p>To be able to print successfully and properly, you need to tell <b>pbmtoppa</b> an X and a Y offset appropriate for your printer to use when generating the page. You can specify these offsets with the <b>-x</b> and <b>-y</b> invocation options or with the <b>xoff</b> and <b>yoff</b> parameters in a <b>pbmtoppa</b> configuration file.</p>
<p>To determine the correct offsets, use the <b>pbmpage</b> program.</p>
<p>If while trying to do this calibration, the printer refuses to print a page, but just blinks all three lights, specify large margins (e.g. 600 pixels -- one inch) via <b>pbmpage</b> invocation options while doing the calibration.</p>
<p>For example:</p>
<pre><b>pbmpage | pbmtoppa &gt;/dev/lp1</b>
</pre><p>or</p><pre><b>pbmpage | pbmtoppa | lpr -l</b>
</pre>
<p>(if your printer filter recognizes the '-l' (direct output) parameter).</p>
<p>In the test pattern, the grid is marked off in pixel coordinate numbers. Unfortunately, these coordinates are probably cut off before the edge of the paper. You'll have to use a ruler to estimate the pixel coordinate of the left and top edges of the actual sheet of paper (should be within +/- 300, may be negative; there are 600 pixels per inch).</p>
<p>Add these coordinates to the X and Y offsets by either editing the configuration file or using the <b>-x </b> and <b>-y</b> command-line parameters.</p>
<p>When <b>pbmtoppa</b> is properly calibrated, the center mark should be in the center of the paper. Also, the margins should be able to be as small as 1/4 inch without causing the printer to choke with 'blinking lights syndrome'.</p>
 <h2>RED HAT LINUX INSTALLATION</h2>
<p>RedHat users may find the following tip from Panayotis Vryonis &lt;<i>vrypan@hol.gr</i>&gt; helpful. The same should work for the 820 and 1000, but it hasn't been tested. Also, use the pbmraw GSDriver if you have it; it's faster.</p>
<p>Here is a tip to integrate HP720C capability in RedHat's printtool:</p>
<p>Install pbmtoppa. Copy pbmtoppa to /usr/bin.</p>
<p>Edit &quot;printerdb&quot; (in my system it is found in /usr/lib/rhs/rhs-printfilters ) and append the following lines:</p>

<pre>  
----------------------Cut here-----------------------
StartEntry: DeskJet720C
  GSDriver: pbm
  Description: {HP DeskJet 720C}
  About: { \
        This driver drives the HP DeskJet 720C \
        inkjet printer. \
        It cannot do color printing. \
        IMPORTANT! Insert \
           &quot;- | pbm2ppa -&quot; \
        in the &quot;Extra GS Options &quot; field.\
      }
  Resolution: {600} {600} {}
EndEntry
----------------------------------------------------
  
</pre>
<p>Now you can add an HP720C printer just like any other, using printtool.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pbmpage/">pbmpage</a></b>(1), <b><a href="/docs/linux/man/1-pstopnm/">pstopnm</a></b>(1), <b>pbm</b>(1)</p>
<p>This program was derived from <b>pbm2ppa</b>. <b>pbm2ppa</b> is obsolete and has been replaced by <b>pnm2ppa</b>, which does the same things as <b>pbmtoppa</b> except it also works with color and has lots more features. See <a href="http://pnm2ppa.sourceforge.net">http://pnm2ppa.sourceforge.net</a> for more information about the PPA protocol and the separately distributed <b>pnm2ppa</b> program.</p>
<p>The file INSTALL-MORE in the pbmtoppa directory of the Netpbm source code contains detailed instructions on setting up a system to use pbmtoppa to allow convenient printing on HP PPA printers. It was written by Michael Buehlmann.</p>
 <h2>AUTHOR</h2>
<p>Tim Norman. Copyright (C) 1998. Licensed under GNU General Public License</p>
<p>Manual page by Bryan Henderson, May 2000.</p> <h2>DOCUMENT SOURCE</h2>
<p>This manual page was generated by the Netpbm tool 'makeman' from HTML source. The master documentation is at</p>
<dl> 
 
<dd><b>http://netpbm.sourceforge.net/doc/pbmtoppa.html</b></dd>
</dl>
