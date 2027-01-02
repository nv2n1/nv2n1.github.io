---
title: "ifhp(8)"
name: "ifhp"
section: "8"
letter: "i"
url: "/docs/linux/man/8-ifhp/"
description: "ifhp – Almost Universal LPRng Print Filter"
---

<p>ifhp – Almost Universal LPRng Print Filter</p> <h2>SYNOPSIS</h2>
<p>ifhp [-F format] [-s statusfile] [-?value (other LPRng filter options)] [-Z[options[,options]*]* [-T[options[,options]*]* [accountingfile]</p><pre><code>ifhp.conf(configuration file)</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ifhp</b> is a general purpose filter for allmost all PostScript, PJL, PCL, and text based line printers.</p>
<p>The <b>ifhp</b> filter resets and synchronizes the printer, gets accounting information, and then checks the file to determine its format. Based on the format, it will do PCL, PostScript, or other initializations, and then transfer the file to the printer. Termination sequences are sent, followed by getting accounting information.</p> <h2>OPTIONS AND CONFIGURATION</h2>
<p>Options controlling <b>ifhp</b> operations are specified by <b>-T</b>option or <b>-Z</b>option values. These options have the form:</p>
<pre>Form          Same As
flag          flag=1
flag@         flag=0
flag=str  
flag#str</pre>
<p>The complete set of options and their effect on operation are detailed in the IFHP-HOWTO document. The following is a brief list of the more important ones that will have a dramatic effect on printer operation.</p>

<dl> 
<dt><b>model	=modelid</b></dt> 
<dd><br/> Specifies the printer modelid information. This is used to select an appropriate configuration from the ifhp configuration file.</dd> 
<dt><b>status (status@)</b></dt> 
<dd><br/> The <b>status</b> option enables checking for status information from the printer. See <b>STATUS, SYNC, WAITEND, AND PAGECOUNT</b> for details.</dd> 
<dt><b>sync (sync@, sync=ps, sync=pjl)</b></dt> 
 
<dt><b>waitend (waitend@, waitend=ps, waitend=pjl)</b></dt> 
<dd><br/> If the <b>status</b> option is enabled, <b>sync</b> will check to see that the printer is online and ready and the <b>waitent</b> will check that the job has finished. The <b>sync@</b> and <b>waitend@</b> will suppress these checks. See <b>STATUS, SYNC, WAITEND, AND PAGECOUNT</b> for details.</dd> 
<dt><b>pagecount (pagecount@, pagecount=ps, pagecount=pjl)</b></dt> 
<dd><br/> If the <b>status</b> option is enabled, <b>pagecount</b> will try to get the value of the printer pagecounter. See <b>STATUS, SYNC, WAITEND, AND PAGECOUNT</b> for details.</dd> 
<dt><b>config</b>=path,path,...</dt> 
<dd><br/> pathnames of configuration files to read to obtain printer configuration information.</dd> 
<dt><b>debug</b>=debuglevel</dt> 
<dd><br/> Set the debugging level. A larger number causes more verbose error messages. You have been warned.</dd> 
<dt><b>trace</b></dt> 
<dd><br/> Sends out debugging and tracing information on STDERR as well as to the status log file.</dd> 
<dt><b>stty</b>=options</dt> 
<dd><br/> Sets serial line configuration when a dev entry specified.</dd>
</dl> <h2>STATUS, SYNC, WAITEND, AND PAGECOUNT</h2>
<p>If the <b>status</b> option is true, then the <b>ifhp</b> filter will assume that the printer is attached by a bidirectional channel and will attempt to read status information from the printer. This also enables the <b>sync,</b> <b>sync</b> and <b>pagecount</b> handshaking and getting pagecount information from the printer.</p>
<p>The <b>sync</b> flag causes a special PJL job or PostScript job to be sent to the printer at the start of printing at periodic intervals. This job has the property that it will attempt to put the printer into a sane state and cause it to return status information. By default, if the printer supports PJL then the PJL job is used, otherwise if it supports PostScript, the PostScript job is used. You can force the sync method using <b>sync=pjl</b> or <b>sync=ps</b> if necessary, and suppress it using <b>sync@</b></p>
<p>The <b>waitend</b> flag causes a special PJL job or PostScript job to be sent to the printer at the end of the job at periodic intervals. This job has the property that it will attempt to put the printer into a sane state and cause it to return status information. By default, if the printer supports PJL then the PJL job is used, otherwise if it supports PostScript, the PostScript job is used. You can force the waitend method using <b>waitend=pjl</b> or <b>waitend=ps</b> if necessary, and suppress it using <b>waitend@</b></p>
<p>The <b>pagecount</b> flag causes a special PJL job or PostScript job to be sent to the printer at the start and end of the job. This job has the property that it causes the printer to return the value of a hardware page counter. By taking the difference of the start and end values of the pagecounter, an accurate measure of the number of pages (or impressions for some duplex printers) can be done. By default, if the printer supports PJL then the PJL job is used, otherwise if it supports PostScript, the PostScript job is used. You can force the pagecount method using <b>pagecount=pjl</b> or <b>pagecount=ps</b> if necessary, and suppress it using <b>pagecount@</b></p>
<p>The IFHP filter will puts tracing and status information in the file specified by the <b>-s</b> command line flag. If the status file does not exist, it will not be created. The diagnostic <b>trace</b> flag overrides this and directs the status to STDERR.</p>
<p>The pagecount information is put into the accounting file specified on the command line. If the accounting file does not exist, it will not be created.</p> <h2>JOB PROCESSING (LPR -Z) OPTIONS</h2>
<p>The <b>lpr</b> program passes the command line -Z options or the <b>lp</b> program -o options to the LPRng <b>lpd</b> server which then passes them to the ifhp filter. The options are used to control various printing features. For example if duplex printing and landscape is wanted, then</p>
<p><b>	lpr -P&lt;printer&gt; -Z'duplex,landscape' &lt;file&gt;</b></p>

<p>Since each printer has a different set of capabilities there are no standard set of -Z options. The following is a sample of the options provided by <b>ifhp</b>. Check the ifhp.conf file for all of the options supported by the printer.</p>
<dl> 
<dt><b>Input Tray Selection</b></dt> 
<dd>inupper, inlower, intray1, intray2, intray3, manual, envelope <br/> source=name <br/> The input tray selection options should start with the <b>in</b> prefix and corresponds to the various trays. The manual and envelope options are included to select manual feed or envelope feed. There is a possible source of conflict here as there may be an envelope feeder as well as an envelope media. This is a printer specific dependency. <br/> The source=name option allows users to use options such as -Zsource=inbin1, which may be useful for systems that have an unusual or nonstandard input selection mechanism. se select media (paper) from the specified tray or feeder.</dd> 
<dt><b>Output Bin Selection</b></dt> 
<dd>outupper, outlower, outbin1 <br/> outbin=name <br/> The output bin selection should start with the out prefix. <br/> The outbin=name form allow users to use options such as -Zoutbin=stapler, which may be useful for systems that have an unusual or nonstandard output selection mechanism.</dd> 
<dt><b>Media Size Selection</b></dt> 
<dd><pre>a0 a1 a2 a3 a4 a5 a6 a7 a8 a9 a10 b0 b1 b2 b3 b4 b5
archA archB archC archD archE flsa flse halfletter
note letter legal 11x17 ledger tabloid</pre> paper=name <br/> The paper size selection facilities usually are quite printer dependent, and the input tray selection and paper size selection mechanisms may interact in strange and mysterious ways. <br/> The paper=name form allow users to use options such as -Zpaper=b3, which may be useful for systems that have an unusual or nonstandard input media selection mechanism.</dd> 
<dt><b>Media Type Selection</b></dt> 
<dd>plain, preprinted, letterhead, transparency, glossy, prepunched, labels <br/> bond, recycled, color, heavy, cardstock <br/> Media Type is not the same as paper size, and corresponds to the name assigned to a particular media. Of course, the issue is complicated by the fact that some media have standard sizes as well. Again, the input tray selection, media size, and media type selection will interact in confusing and mysterious ways, depending on the whim of the printer firmware iplementors. <br/> You will notice that there is no generic mediatype=name facility. This is due to the radically different way that PostScript, PJL, PCL, etc., each handle media name and selection. While it is possible to determine the various strings, numbers, escape codes, etc., that need to be sent for each mediatype, a general mechanism is too fragile and fraught with peril for the unwary administrator to provide. You have been warned. Been there and have the scars to prove it. <br/> These are commonly used media type names gleaned from various PostScript Printer Description Files, Microsoft printer drivers, and arcane lore of the Printer Working Group. Note that these are not accepted terms in the paper industry for any of these type of media. You are warned.</dd> 
<dt><b>Duplex/Simplex</b></dt> 
<dd>duplex (lduplex) duplexshort (sduplex) <br/> simplex <br/> tumble (shortedge) <br/> The duplex (alias lduplex) and duplexshort (alias sduplex) will print on both sides of the paper; duplexshort will reverse the orientation; simplex will print only on one side of the paper. <br/> The tumble (shortedge) will reverse the orientation of the paper. Used when printing facing pages of duplex and there is a desperate need for this orientation.</dd> 
<dt><b>Copies</b></dt> 
<dd>copies=N <br/> Be aware that this option is totally bogus is usually ignored (except when you expect it to be ignored). You have been warned.</dd>
</dl> <h2>OF MODE</h2>
<p>The <b>OF</b> mode of operation is selected by the <b>-Fo</b> command line option. When operationg in OF mode it will scan the input for a two character stop sequence \031\011. When it finds the sequence it will suspend itself. The spooler will restart the filter with a SIGCONT signal when it has more output for it.</p> <h2>FILES</h2>
<dl> 
<dt><b>/etc/ifhp.conf</b></dt> 
<dd>Configuration files</dd> 
<dt><b>/usr/lib/ifhp/ifhp</b></dt> 
<dd>Executables.</dd>
</dl> <h2>SEE ALSO</h2>
<p>The IFHP-HOWTO document, which is included as part of the IFHP distribution. This is the principle reference for this filter.</p>

<p><b>lpd</b>(8), <b>printcap</b>(5).</p>

<pre>FTP sites: ftp://ftp.lprng.com

</pre>
<pre>WEB sites: http://www.lprng.com

</pre>
<pre>Mailing List.  Send email to lprng-request@lprng.com
with the word 'subscribe' in the boyd.</pre> <h2>BUGS</h2>
<p>They are not bugs. They are mis-documented features.</p> <h2>AUTHOR</h2>
<p>The IFHP filter was inspired by the LPRng CTI-ifhp filter, which was a descendent of the print filters developed by the <b>CTI-Print</b> project at the <b>Division of Computing Facilities</b> of the <b>Computer Technology Institute (CTI), Patras, Greece.</b></p> <h2>AUTHORS</h2>
<pre>Patrick Powell,
Astart Technologies,
San Diego, CA
&lt;papowell@lprng.com&gt;</pre>
