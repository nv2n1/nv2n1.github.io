---

title: "mmafm(1)"
name: "mmafm"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mmafm/"
description: "mmafm – creates AFM font metrics for multiple master fonts"
---

<p>mmafm – creates AFM font metrics for multiple master fonts</p> <h2>SYNOPSIS</h2>
<pre><code>mmafm [OPTIONS...] font</code></pre><h2>DESCRIPTION</h2>
<p><b>Mmafm</b> creates AFM font metrics for PostScript multiple master fonts by interpolation. You pass it an AMFM file (multiple master font metrics) and options specifying the design point you want, and it writes the resulting AFM file to the standard output.</p>
<p>Each <i>font</i> argument is either the filename of an AFM or AMFM font metrics file, or a PostScript font name. If you give a font name, <b>mmafm</b> will look up the actual font metrics file using the PSRESOURCEPATH environment variable. This colon-separated path is searched for `PSres.upr' files, an Adobe method for indexing PostScript resources.</p>
<p>You can also give the name of a multiple master font instance, like `MinionMM_367_400_12_'. <b>Mmafm</b> will parse the font name and create that instance for you. `PSres.upr' files must be set up for this to work.</p>
<p>Any multiple master font should be distributed with a single AMFM file and several AFM files (one for each master). For Myriad, for example, the AMFM file is MyriadMM.amfm and the AFM files are MyriadMM-LightCn.afm, MyriadMM-LightSemiEx.afm, MyriadMM-BlackCn.afm, and MyriadMM-BlackSemiEx.afm. <b>Mmafm</b> needs to find all these files to function. For fonts in the Adobe type library, you can download the necessary files from &lt;http://www.lcdf.org/type&gt;; look for the mm-metrics package.</p>
<p>You must always supply the AMFM file (or its font name) on the command line, but <b>mmafm</b> will look for any required AFM files you don't supply yourself. It tries the PSRESOURCEPATH environment variable, and also looks for files named `<i>FontName</i>.afm' or `<i>FontName</i>.AFM' in the directory that contained the AMFM file. (The Myriad filenames given above fit this pattern.)</p>
<p><b>Mmafm</b> supports fonts with intermediate masters, like Adobe Jenson and Kepler. If your PSRESOURCEPATH environment variable is set up, it will handle these fonts automatically. Otherwise, you must first run `<b>mmpfb --amcp-info</b>' on the font outline files to create auxiliary AMCP files for these fonts. Each AMCP file should be in the same directory as its corresponding AMFM file and should have the same root filename, but with a `.amcp' extension instead of `.amfm'. See <b><a href="/docs/linux/man/1-mmpfb/">mmpfb</a></b>(1) for more information.</p> <h2>EXAMPLE</h2>
<pre>% mmafm --weight=400 --width=600 MyriadMM.amfm &gt; MyriadMM_400_600_.afm</pre> <h2>OPTIONS</h2>
<p>Long options may be abbreviated to their unique prefixes.</p>
<dl> 
<dt><b>--output=</b><i>file, </i><b>-o </b><i>file</i><b></b><i></i></dt> 
<dd>Send output to <i>file</i> instead of standard output.</dd> 
<dt><b>--weight=</b><i>N, </i><b>-w </b><i>N</i><b></b><i></i></dt> 
<dd>Set the weight axis to <i>N</i>.</dd> 
<dt><b>--width=</b><i>N, </i><b>-W </b><i>N</i><b></b><i></i></dt> 
<dd>Set the width axis to <i>N</i>.</dd> 
<dt><b>--optical-size=</b><i>N, </i><b>-O </b><i>N</i><b></b><i></i></dt> 
<dd>Set the optical size axis to <i>N</i>.</dd> 
<dt><b>--style=</b><i>N</i><b></b><i></i><b></b><i></i></dt> 
<dd>Set the style axis to <i>N</i>.</dd> 
<dt><b>--1</b>=<i>N</i> (<b>--2</b>=<i>N</i>, <b>--3</b>=<i>N</i>, <b>--4</b>=<i>N</i>)</dt> 
<dd>Set the first (second, third, fourth) axis to <i>N</i>.</dd> 
<dt><b>--precision=</b><i>N, </i><b>-p </b><i>N</i><b></b><i></i></dt> 
<dd>Round output numbers so they have at most <i>N</i> digits after the decimal point. Smaller numbers are less precise; `<b>-p</b> <b></b>0' rounds all numbers to integers. The default precision is 3.</dd> 
<dt><b>--min-kern=</b><i>N, </i><b>-k </b><i>N</i><b></b><i></i></dt> 
<dd>Only output kerning pairs whose absolute value is <i>N</i> or larger. Smaller minimum kerns make kerning more precise and the output AFM file bigger. The default minimum kern is 2.0.</dd>
</dl> <h2>TROUBLESHOOTING</h2>
<p>Some programs, such as TeX's <b>fontinst</b>, can choke on AFM files that include fractional numbers. Therefore, if you have trouble with an AFM file, try rerunning <b>mmafm</b> with the <b>--precision=0</b><b></b><b></b> option.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-mmpfb/">mmpfb</a></b>(1)</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><i>Font</i> requires intermediate master conversion programs</dt> 
<dd>You haven't yet created an AMCP file for <i>Font</i>.</dd>
</dl> <h2>AUTHOR</h2>
<p>Eddie Kohler, ekohler@gmail.com</p>
<p>The latest version is available from: <br/> http://www.lcdf.org/type/ <br/> AMFM and AFM files for Adobe Type Library fonts are also available at that URL.</p>
<p>Thanks to Melissa O'Neill for suggestions and patient debugging.</p>
