---
title: "totalopenstation-gui(1)"
name: "totalopenstation-gui"
section: "1"
letter: "t"
url: "/docs/linux/man/1-totalopenstation-gui/"
description: "totalopenstation – Total Open Station 0.3.0"
---

<p>totalopenstation – Total Open Station 0.3.0</p> <h2>FOR USERS</h2> <h3>Requirements</h3>
<p>TotalOpenStation is written using the <i>Python</i> language. Thus you'll need to have a working installation of the current version of a Python of your choice.</p>
<p>Across these pages we will refer to the standard <i>Python</i> distribution.</p>
<p>Obviously, we're not going to reinvent the wheel, so we have chosen to use some Python libraries for some specific tasks:</p> <ul> <li>the <i>pySerial</i> library</li> <li>the Python <i>Tkinter</i> GUI library, which comes with the standard Python setup</li>
</ul><p>pySerial is needed for downloading data from the serial port (even through a <i>serial-USB adapter</i>).</p>
<p>Tkinter is at the moment responsible of the Graphical User Interface. This might change in future releases of Total Open Station.</p> <h3>Getting Python</h3>
<p>If you're on GNU/Linux or a recent Mac OSX, Python should be already installed on your system, so you just need to get the mentioned libraries.</p>
<p>On Windows, you can get an installer from the main Python website, in the <i>download</i> section.</p> <h3>Getting libraries</h3>
<p>Generally speaking, refer to the <i>pySerial website</i>.</p> <h3>GNU/Linux</h3>
<p>Use your package manager (<b>apt-get</b>, <b>yum</b>) and look for a package named <b>python-serial</b> or <b>pyserial</b> and install it. To test whether the installation went fine, open a terminal, start the python interpreter with <b>python</b> and at the prompt type <b>import</b> <b>serial</b> then return. It should say nothing, like this:</p>

<pre>&gt;&gt;&gt; import serial
</pre>
<p>If it complains, something went wrong:</p> 
<pre>&gt;&gt;&gt; import serial
Traceback (most recent call last):
  File &quot;&lt;stdin&gt;&quot;, line 1, in &lt;module&gt;
ImportError: No module named serial
</pre>
<p>and you need to check with your distribution package manager and bug reporting system.</p> <h3>Mac OSX</h3>
<p>The simplest way is probably to install setuptools and use:</p> 
<pre>easy_install -U pyserial
</pre>
<h3>Microsoft Windows</h3>
<p>The pySerial website has executable installers for various versions of this operating system. As pySerial's documentation says, you will need also the <i>pywin32</i> library by Mark Hammond.</p> <h3>Installing</h3>
<p>There are a few different ways to install Total Open Station, depending on your operating system. If you are on GNU/Linux or Mac OSX, you should already have Python installed on your system. Instructions for Microsoft Windows are below.</p> <h3>Using <b>pip</b></h3>
<p>Until your operating system's packaging tools (e.g. <b>apt</b> or <b>yum</b>) allow you to install Total Open Station along with other programs, the recommended way to install is using <b>pip</b>, like:</p> 
<pre>pip install totalopenstation
</pre>
<p>This will install all the other required Python packages as well. <b>pip</b> is complementary with <i>virtualenv</i>, and it is encouraged that you use virtualenv to isolate your installation:</p> 
<pre>pip -E tops install totalopenstation
</pre>
<p>where <b>-E tops</b> creates a virtual environment named <b>tops</b> and installs totalopenstation into it.</p>
<p>Read more about <b>pip</b> at <i>http://pip.openplans.org/</i> and <i>http://guide.python-distribute.org/pip.html</i> .</p> <h3>Manual install with <b>setup.py</b></h3>
<p>If you manually download the source distribution file from PyPI or from the mercurial repository, first make sure you have installed all the <i>required packages</i>. Then, just <b>cd</b> into the uncompressed directory and:</p> 
<pre>python setup.py install
</pre>
<p>Again, it's strongly recommended to avoid a system-wide install. Use <b>virtualenv</b>.</p> <h3>Windows</h3>
<p>There is a binary installer available at <i>PyPI</i>. This requires you to install a <i>Python</i> distribution (latest available is 2.7.1 ‒ do not install Python 3 as we don't support it yet), and the <i>pyserial</i> and <i>setuptools</i> modules.</p> <h3>Getting sample data</h3>
<p>Even when your device is not listed among the supported ones, Total Open Station can still be useful, particularly for:</p> <dl> 
<dt>1.</dt> 
<dd>finding the right <b>serial connection parameters</b> from an unknown device. You can play with the 8 options and see the results in a text area. Once the downloaded results look good, you can be almost sure that you have used the right parameters, and we can add the tested model parameters to the program database;</dd> 
<dt>2.</dt> 
<dd>retrieving <b>sample data</b> from unknown models and submit them to allow support of those models in future releases of the program.</dd>
</dl><p>To do this, you can just use the main Total Open Station executable.</p>
<p><b>WARNING:</b></p> <p>Remember: Total Open Station is no wizard, and you have to tune the serial port options using your prior knowledge of your total station (e.g. read the manual that came with it, look at other programs' options).</p><h3>Glossary</h3> <dl> 
<dt><b>input format</b></dt> 
<dd>An input format is the way data downloaded from the total station are encoded. This might include a default order for X, Y and Z coordinates, particular ways of prefixing each point with some distinctive text string and other features. Each input format is unique, and it requires a dedicated module. Input formats are not readable by common CAD or GIS software packages, and it is TOPS's work to export them. These formats have a standard name, either given by the manufacturer or by the TOPS development team.</dd> 
<dt><b>model</b></dt> 
<dd>When we refer to a <i>model</i> we mean all total stations that have the same brand name and manufacturer (e.g. all those labeled “Trimble Geodimeter 600”).</dd> 
<dt><b>output format</b></dt> 
<dd>A format readable by GIS, CAD or any sort of common software, like CSV or DXF.</dd> 
<dt><b>serial-USB adapter</b></dt> 
<dd>While most total stations have a serial interface (port and cable), modern PCs and laptops tend to have just USB ports. In such cases, it is possible to use a serial-USB adapter cable, that enables you to connect the total station to one of your USB ports. Depending on your platform, the device might be identified as <b>/dev/ttyUSB0</b> or <b>COM5</b>.</dd>
</dl><h3>Users of Total Open Station</h3>
<p>So far, Total Open Station has been successfully used by:</p> <ul> <li>Università di Siena, <i>Dipartimento di Archeologia e Storia delle</i> <i>Arti</i>, for the excavations at Gortyna and Vignale</li> <li><i>Oxford Archaeology</i>, for fieldwork, using the <i>OpenMoko</i> mobile platform</li> <li><i>Arke_Geomática</i> has blogged about TOPS</li> <li><i>Arc-Team</i>: we have added support for the Trimble “area” format after Arc-Team sent us some sample data</li> <li>Università di Padova</li>
</ul>
<p>If you're in the number of happy users, let us know.</p> <h2>FOR DEVELOPERS</h2> <h3>Models</h3> <h3>General concepts</h3>
<p>General concepts here about models and abstract classes.</p> <h3><b>leica_tcr_1205</b> -- Leica TCR 1205</h3> <h3>Description</h3>
<p>This is a quite recent total station. Data were provided by Joseph Reeves of Oxford Archaeology.</p> <h3>Connection</h3> <dl> 
<dt><b>Baudrate</b></dt> 
<dd>higher than 19200</dd> 
<dt><b>Bytesize</b></dt> 
<dd>8</dd>
</dl><p>/1/no</p> <h3>Data format</h3>
<p>The data format is ASCII, quite simple.</p>
<p>The only thing to note is that data dumps contain both relative and absolute measures.</p> <h3>Other notes</h3> <h3><b>nikon_npl_350</b> -- Nikon NPL-350</h3>
<p>Download is in ASCII format.</p>
<p>Even the brute method <b>cat /dev/ttyS0 &gt; file</b> creates an ASCII file without any problem, so probably the default parameters for the serial port are OK.</p> <h3><b>zeiss_elta_r55</b> -- Zeiss Elta R55</h3> <h3>Description</h3>
<p>This is a quite old device, in use at the University of Siena. The first steps in TOPS development were achieved with it.</p> <h3>Connection</h3> <dl> 
<dt><b>Baudrate</b></dt> 
<dd>9600</dd> 
<dt><b>Bytesize</b></dt> 
<dd>7</dd> 
<dt><b>Parity</b></dt> 
<dd>None</dd>
</dl><h3>Output formats</h3>
<p>The Zeiss Elta R55 total station can output data in four different formats, only one of which is currently supported:</p> <ul> <li><i>if_zeiss_rec_500</i></li> <li>Zeiss R-4</li> <li>Zeiss R-5</li> <li>Zeiss R-E</li>
</ul><h3>Other notes</h3>
<p>The hardware interface consists of a serial RS232 cable, that works also with a common <i>serial-USB adapter</i> .</p> <h3>Other models</h3>
<p>Unimplemented <i>models</i> can be added to TotalOpenStation.</p>
<p>The best way to have your model included in the next version of TotalOpenStation is to file a support request in the bug tracker and attach some sample data dumps obtained with the Helper application.</p>
<p>If you can write Python code, you can also write a module by yourself using the existing ones as a guide. Should you write a module, we will be happy to receive it and include it in the TotalOpenStation source tree.</p>
<p><b>SEE ALSO:</b></p> <p>The <i>contributing</i> page to find out how to join the project and participate actively to the development.</p><h3>Input formats</h3>
<p>New in version 0.2: Total Open Station supports a number of input data formats, which are implemented separately from the device handling machinery (i.e. downloading data from your total station). This is because one device can output more than one format, and at the same time the same format can be used by more than one device (particularly this is the case for different models by the same manufacturer).</p>
 <h3>An overview about input data formats</h3>
<p>Generally speaking, data formats can be classified into two large groups:</p> <dl> 
<dt>1.</dt> 
<dd>“raw” field data with polar coordinates</dd> 
<dt>2.</dt> 
<dd>processed data, with XY(Z) cartesian coordinates</dd>
</dl><p>The latter are far more easy to process, because they don't require any computing of measurements.</p> <h3>XYZ formats</h3>
<p>These formats were the first kind of survey data format supported by Total Open Station.</p>
<p>Cartesian coordinates just need to be extracted from ASCII data</p> <h3>Leica TCR 1205</h3> <dl> 
<dt><b>moduleauthor</b></dt> 
<dd>Stefano Costa</dd> 
<dt><b>moduleauthor</b></dt> 
<dd>Luca Bianconi</dd>
</dl><p>This format is used by the Leica TCR 1205 (and other similar devices), and contains both polar and cartesian coordinates. At the moment, only cartesian coordinates are used to obtain exported data.</p> <h3>Acknowledgements</h3>
<p>Support for this format was added thanks to Joseph Reeves, OA Digital.</p> <h3>Nikon RAW format V2.00</h3> <dl> 
<dt><b>author</b></dt> 
<dd>Stefano Costa</dd>
</dl><p>This format contains polar data. It is the first polar format supported by Total Open Station.</p>
<p>Data are basically comma-separated values, but each row can have a different format and number of fields. Recorded points are in rows that start with the <b>SS</b> string, while fixed base points start with the <b>ST</b> string.</p> 
<pre>CO,Nikon RAW data format V2.00
CO,FATE2010
CO,Description:
CO,Client:
CO,Comments:
CO,Downloaded 08-Feb-2010 11:17:17
CO,Software: Pre-install version: 1.02
CO,Instrument: Nikon NPL-352
CO,Dist Units: Metres
CO,Angle Units: Gons
CO,Zero azimuth: North
CO,Zero VA: Zenith
CO,Coord Order: NEZ
CO,HA Raw data: Azimuth
CO,Tilt Correction:  VA:ON HA:ON
CO, FATE2010 &lt;JOB&gt; Created 04-Feb-2010 13:41:40
MP,1,,0.000,0.000,0.000,ST
CO,Temp:20C Press:760mmHg Prism:0 04-Feb-2010 13:47:08
ST,1,,,,1.430,0.0000,0.0000
F1,,1.500,,0.0000,110.5344,13:47:08
SS,2,1.500,8.986,107.9916,102.3376,14:00:04,P
SS,3,1.500,7.706,110.4894,103.4372,14:00:51,P
SS,4,1.500,7.620,105.5898,104.3960,14:01:30,P
SS,5,1.700,7.162,105.5474,103.7754,14:02:48,P
SS,6,1.500,8.539,105.0304,107.6552,14:04:43,P
SS,7,0.000,8.318,111.0776,109.4876,14:06:02,P
SS,8,1.500,7.085,108.6492,101.0370,14:38:22,P
SS,9,1.500,7.592,112.1108,100.0146,14:38:58,P
SS,10,1.500,7.616,114.3392,98.3016,14:40:03,P
SS,11,1.500,8.227,118.5482,97.8578,14:40:53,P
SS,12,1.500,8.364,111.9586,96.9256,14:41:44,P
SS,13,1.500,8.233,120.1832,93.9826,14:47:20,P
SS,14,1.500,7.438,116.4324,95.2816,14:48:15,P
SS,15,1.500,7.266,115.0854,99.0626,14:49:59,P
SS,16,1.500,6.622,112.4368,99.6468,14:50:19,P
SS,17,1.500,7.957,121.7916,93.7194,14:52:29,P
SS,18,1.500,7.956,134.1078,93.9716,14:53:09,P
SS,19,1.500,7.515,126.2412,94.4298,14:54:15,P
SS,20,1.500,6.711,130.6606,96.5976,14:55:03,P
SS,21,1.500,6.857,118.6338,96.0578,14:56:00,P
SS,22,1.500,6.433,117.1546,100.2926,14:56:52,P
SS,23,0.000,8.399,127.3100,103.7122,14:58:30,P
SS,24,0.000,8.351,128.5522,100.1180,14:59:08,P
SS,25,0.000,8.270,134.3588,101.1110,14:59:55,P
SS,26,0.000,8.274,133.8002,104.4368,15:00:26,P
SS,27,1.500,6.511,124.0842,99.5534,15:03:09,P
SS,28,1.500,5.974,122.1514,101.6522,15:04:23,P
SS,29,0.000,8.962,137.1236,98.3588,15:07:38,P
SS,30,0.000,8.934,136.3310,102.4348,15:08:05,P
SS,31,0.000,9.184,144.2620,103.4046,15:08:31,P
SS,32,0.000,9.387,149.0120,103.4142,15:08:59,P
SS,33,0.000,9.362,148.7352,99.7136,15:09:30,P
SS,34,0.000,9.219,144.4228,99.5388,15:09:53,P
SS,35,0.000,7.001,138.7436,114.7446,15:11:07,P
SS,36,1.500,5.851,131.9558,102.5750,15:22:52,P
SS,37,1.500,6.328,133.0952,101.2756,15:23:32,P
SS,38,1.500,5.808,135.2582,104.2262,15:24:29,P
SS,39,1.500,6.923,134.4702,99.9614,15:25:18,P
SS,40,1.500,6.879,139.7302,100.1380,15:25:55,P
SS,41,1.500,7.486,140.0246,98.6866,15:26:40,P
SS,42,1.500,7.661,135.3510,97.9216,15:28:03,P
SS,43,1.500,8.199,135.9068,96.7188,15:28:54,P
SS,44,1.500,8.225,143.5888,97.0652,15:29:50,P
SS,45,1.500,7.827,145.0258,97.5600,15:31:08,P
SS,46,1.500,7.860,147.3556,97.3464,15:31:44,P
SS,47,1.500,8.662,147.2374,95.8390,15:32:27,P
SS,48,1.500,8.568,144.4556,95.8270,15:33:11,P
SS,49,1.500,8.729,143.4210,93.5904,15:34:01,P
SS,50,1.500,8.339,136.3862,93.3592,15:34:38,P
SS,51,1.500,7.429,141.7392,102.7698,15:36:02,P
SS,52,1.500,6.913,140.8836,104.3052,15:36:41,P
SS,53,1.500,7.479,149.9490,103.0626,15:37:25,P
SS,54,1.500,6.938,149.6110,104.9004,15:38:12,P
SS,55,1.700,6.718,143.6064,104.5304,15:39:06,P
SS,56,1.700,6.734,138.1288,104.4754,15:39:44,P
CO,HT changed at PT=56 Old HT=1.500m
CO,OLD=56 X-3.787 Y5.548 Z-0.543
CO,HT changed at PT=55 Old HT=1.500m
CO,OLD=55 X-4.239 Y5.190 Z-0.548
SS,57,1.500,6.132,137.6602,109.0124,15:42:43,P
SS,58,1.500,8.966,150.7654,93.9858,15:44:05,P
SS,59,1.500,9.739,151.4094,93.7238,15:44:39,P
SS,60,1.500,9.919,155.4866,95.0466,15:45:26,P
SS,61,1.500,8.980,152.3926,95.1246,15:46:14,P
SS,62,1.500,9.107,155.8314,95.5764,15:47:06,P
SS,63,1.850,9.150,156.6374,93.9602,15:50:12,P
SS,64,0.000,9.292,157.4092,107.9238,15:52:21,P
SS,65,1.500,10.059,160.4978,95.4160,15:54:36,P
SS,66,1.500,9.330,161.8984,97.0678,15:55:51,P
SS,67,1.500,9.997,161.8576,99.2174,15:56:34,P
SS,68,1.500,10.786,167.3566,98.9458,15:57:09,P
SS,69,1.500,10.240,167.1484,99.9180,15:57:48,P
SS,70,1.780,9.705,169.0404,99.2786,15:59:17,P
CO,HT changed at PT=70 Old HT=1.500m
CO,OLD=70 X-8.579 Y4.536 Z0.040
SS,71,1.500,9.408,162.8840,100.4778,16:00:34,P
SS,72,1.750,9.183,163.3532,99.4422,16:02:31,P
SS,73,1.775,9.027,160.3550,99.1590,16:04:06,P
SS,74,1.900,8.753,160.1354,99.1978,16:05:45,P
SS,75,1.900,8.437,165.1502,99.4756,16:06:43,P
SS,76,1.900,8.230,159.7622,99.0878,16:07:33,P
SS,77,1.500,8.092,155.4420,102.0228,16:08:38,P
SS,78,1.500,7.861,150.3918,102.1856,16:09:31,P
SS,79,1.500,8.676,149.3206,100.1448,16:10:12,P
SS,80,1.500,8.841,154.4180,100.2618,16:11:07,P
SS,800,1.500,20.726,178.2156,91.7976,16:13:27,P
SS,801,1.500,21.722,179.8802,92.3712,16:14:05,P
SS,802,2.550,20.961,179.9716,92.2336,16:18:03,P
?
</pre>
<h3>Acknowledgements</h3>
<p>Support for this format was added thanks to Cynthia Mascione, Università di Siena.</p> <h3>Trimble AREA format</h3> <dl> 
<dt><b>moduleauthor</b></dt> 
<dd>Stefano Costa</dd> 
<dt><b>moduleauthor</b></dt> 
<dd>Luca Bianconi</dd> 
<dt><b>moduleauthor</b></dt> 
<dd>Alessandro Bezzi</dd>
</dl><h3><b>zeiss_rec_500</b> -- Zeiss REC 500</h3>
<p>This was the first format supported by Total Open Station. For historical reasons, its documentation is far more extended than those of other formats. The step by step procedure is useful for anyone who wants to hack on TOPS itself.</p> <h3>Step-by-step download procedure</h3>
<p>At the time I was doing the first tests, I found it useful to collect all steps. The program goes through them automatically:</p> 
<pre>&gt;&gt;&gt; import serial
&gt;&gt;&gt; ser = serial.Serial('/dev/ttyUSB0', \
    baudrate=9600, bytesize=serial.SEVENBITS, timeout=0, \
    parity=serial.PARITY_NONE, rtscts=1)
&gt;&gt;&gt; ser.open()
</pre>
<p>At this point, you have to start the download from the device menu. When this operation has finished, it's good practice to control if you have actually received any data:</p> 
<pre>&gt;&gt;&gt; ser.inWaiting()
648L
</pre>
<p>A non-zero result means that something has been downloaded. Good enough.</p>
<p>This number can be saved to a variable and passed as parameter to the <b>read()</b> command:</p> 
<pre>&gt;&gt;&gt; n = ser.inWaiting()
&gt;&gt;&gt; result = ser.read(n)
</pre>
<p>The <b>result</b> object is a string that contains our data:</p> 
<pre>&gt;&gt;&gt; print(result)
   0001 OR.COOR
   0002                   0S        X        0.000 Y         0.000 Z     0.000
   0003                                            Om     397.0370
   0004 POLAR
   0005 INPUT                       th       1.500 ih        0.000
   0006 INPUT                       th       0.000 ih        0.000 Z     0.000
   0007                   1         X       -0.472 Y         1.576 Z     0.004
END
</pre>
<p>So far, we can say that the downloaded file contains this information:</p> <ul> <li><b>OR.COOR</b>: but I don't know if this line can take other values too</li> <li><b>origin point</b> defined by the <b>OS</b> string followed by its <b>X</b>, <b>Y</b>, <b>Z</b> coordinates</li> <li><b>orientation angle</b> <b>Om</b>: are these gradiants?</li> <li><b>POLAR</b>: but I don't know if this line can take other values too</li> <li><b>INPUT</b>: are there always two <b>INPUT</b> lines?</li>
</ul> <ul> <li><b>th</b></li> <li><b>ih</b></li> <li><b>Z</b></li>
</ul>
<ul> <li>points, expressed as <b>N</b> (starting from 1), <b>X</b>, <b>Y</b>, <b>Z</b></li> <li><b>END</b>: after this line no more data</li>
</ul><h3>Other formats</h3>
<p>Unimplemented <i>formats</i> can be added to Total Open Station.</p>
<p>The best way to have your format included in the next version of TotalOpenStation is to file a support request in the bug tracker and attach some sample data dumps obtained with the Helper application.</p>
<p>If you can write Python code, you can also write a module by yourself using the existing ones as a guide. Should you write a module, we will be happy to receive it and include it in the TotalOpenStation source tree.</p>
<p><b>SEE ALSO:</b></p> <p>The <i>contributing</i> page to find out how to join the project and participate actively to the development.</p><h3>Adding a new input format</h3>
<p>There are hundreds of survey data formats out there. One by one, we will get them added into Total Open Station. Here's a general process that defines some minimum requirements when implementing new formats.</p> <h3>Documentation</h3>
<p>Always write documentation for the format. Add a new document in the <b>docs/input_formats/</b> directory of the source tree with a bare description, including:</p> <ul> <li>raw (polar) or processed (cartesian) format</li> <li>fixed-position based or fluid -- this changes the way the parser should work</li> <li>which devices or manufacturers use this format</li> <li>name of contributors</li>
</ul><p>Shortcomings of Total Open Station that the format exposes shouldn't be hidden, but rather made explicit both in code and documentation.</p> <h3>Sample data</h3>
<p>Never commit support for a new format without including the relevant sample data in the <b>sample_data</b> directory. Generally speaking, sample data files should follow these simple rules:</p> <ul> <li>quality is better than quantity, so prefer a smaller file with many different corner cases rather than a larger file with a bulk of ordinary data</li> <li>multiple files are OK, if they serve the purpose of showing different issues with the format</li> <li>files should be named with the same name of the Python module that implements the format, using a <b>.tops</b> extension, like <b>topcon_gts.tops</b> for a format implemented in a module named <b>topcon_gts.py</b> -- this will allow for simple automated tests</li>
</ul><h3>Code</h3>
<p>When you have fulfilled the two previous tasks, you can start writing code (or at least you should pretend doing that). New code is always better than old code, because you have learned better programming techniques, or because you are more confident with Total Open Station. Writing tests for your code isn't (yet) required, but it's highly encouraged. Don't break current practice.</p>
<p>All code implementing new formats should not break the existing API. Changing the API should be done at the scale of the entire library, to take into account the many different needs of each format and parser. The development of Total Open Station is not in a stable shape, so expect the API to change in future versions. However, please understand that a new format parser is not the right place to do that.</p>
<p>Experiments are welcome. Mercurial allows for easy branching: you are encouraged to clone our repository and go crazy with new features, formats.</p> <h3>Contributing</h3>
<p>Total Open Station is free software, released under the GNU <i>General</i> <i>Public License v3</i> or (at your option) any later version.</p>
<p>Development is tracked with <i>Mercurial</i>, a fast decentralized version control system. Installing <i>Mercurial</i> is not needed unless you want to participate in TOPS development, but please <b>do it</b>. The main development repository is on <i>bitbucket</i> where it's easy to fork the source code for your own experiments.</p>
<p>The suggested way of contributing is by sending patches using the Mercurial <i>patchbomb</i> extension to the <i>development mailing list</i>.</p> <h3>Coding standards</h3>
<p>We try to follow as much as possible <i>PEP-8</i>,</p> <h3>Roadmap</h3> <h3>Present</h3>
<p>Total Open Station is at version 0.2, which is an <b>alpha</b> release.</p> <h3>Near Future</h3>
<p>Total Open Station 0.3 will be released by June 2011. Planned features include:</p> <ul> <li>more responsive download dialogs</li> <li>more solid internal data format</li>
</ul><h3>Future</h3>
<p>Our plans for Total Open Station are focused on different areas of user experience and development practices. We envisage future versions based on concepts like:</p> <ul> <li>seamless integration with geospatial data software</li> <li>dedicated layout for intensive survey use</li> <li>enhanced mobile experience</li> <li>supporting always more devices and formats</li>
</ul><p>If you have an incredible idea on how Total Open Station should look like, let us know!</p> <h2>INDICES AND TABLES</h2> <ul> <li><i>genindex</i></li> <li><i>modindex</i></li> <li><i>search</i></li>
</ul><h2>COPYRIGHT</h2>
<p>2008-2011, Stefano Costa, Luca Bianconi</p>
