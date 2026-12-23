---

title: "foomatic-rip(1)"
name: "foomatic-rip"
section: "1"
letter: "f"
url: "/docs/linux/man/1-foomatic-rip/"
description: "foomatic-rip – Universal print filter/RIP wrapper"
---

<p>foomatic-rip – Universal print filter/RIP wrapper</p> <h2>SYNOPSIS</h2>
<h3>General Options:</h3><p>foomatic-rip [-v] [-q] &lt;mode-specific options&gt;</p><h3>Spooler-less printing filter:</h3><p>foomatic-rip [-P &lt;printer&gt; | --ppd &lt;ppdfile&gt; ] [-J &lt;jobtitle&gt; ] [-o &lt;option&gt;=&lt;value&gt; [...]] [&lt;files&gt;]</p><h3>CUPS filter:</h3><p>foomatic-rip &lt;jobid&gt; &lt;user&gt; &lt;jobtitle&gt; &lt;numcopies&gt; &lt;options&gt; [&lt;file&gt;]</p><h2>DESCRIPTION</h2>
<p>foomatic-rip is a universal print filter which can be used as CUPS filter or stand-alone for spooler-less, direct printing. It has the following features:</p>

<dl> 
<dt>•</dt> 
<dd>It translates PostScript and PDF from standard input or a file to the printer's native language on standard output.  </dd> 
<dt>•</dt> 
<dd>The translation is done with an external renderer, usually Ghostscript (<b><a href="/docs/linux/man/1-gs/">gs</a>(1)</b>). If no translation is needed (PostScript printer) the renderer's command line reduces to <b><a href="/docs/linux/man/1-cat/">cat</a>(1)</b>. The way how this translation is done is described in a <b>PPD file</b>.  </dd> 
<dt>•</dt> 
<dd>Printer capabilities, how to handle user options, and how to build the renderer command line is always described by <b>PPD files</b>, these PPD files usually come from <b>Foomatic</b> or can be the ones supplied by the manufacturers of PostScript printers. The PPD files are the same for both CUPS and direct printing.  </dd> 
<dt>•</dt> 
<dd>foomatic-rip works with <b>CUPS</b> and for direct printing (<b>without</b> <b>spooler</b>), where the latter is mainly for testing and debugging. The mode is selected by the command line options and environment variables which are supplied to foomatic-rip.  </dd> 
<dt>•</dt> 
<dd>foomatic-rip does not only apply option settings supplied by the user through the command line of the printing command, but also searches the entire job for embedded option settings (only PostScript jobs). Here not only settings which affect the whole job are taken into account, but also settings in the page headers, which are only valid for the page where they were found, so applications which produce PostScript code with page-specific printer option settings are fully supported.  </dd>
</dl> <h2>DIRECT, SPOOLER-LESS PRINTING</h2> <h3>Options</h3>
<dl> 
<dt><b>-v</b></dt> 
<dd>verbose mode for debugging. <b>WARNING:</b> This will create a file in /tmp that contains the debugging information. This opens a security loophole and should not be used in production.  </dd> 
<dt><b>-q</b></dt> 
<dd>quiet mode - minimal information output  </dd> 
<dt><b>-P</b><i> &lt;printer&gt;</i></dt> 
<dd><i>&lt;printer&gt;</i> is the configured printer which should be used for this job.  </dd> 
<dt><b>--ppd</b><i> &lt;ppdfile&gt;</i></dt> 
<dd>The PPD file <i>&lt;ppdfile&gt;</i> should be applied for processing this job.</dd> 
<dt><b>-o</b><i> <i>&lt;option&gt;</i><b>=</b><i>&lt;value&gt;</i></i></dt> 
<dd>Option settings for this job.</dd> 
<dt><b><i>&lt;files&gt;</i></b></dt> 
<dd>The file(s) to be printed.  </dd>
</dl>
<p><b>foomatic-rip</b> will print from standard input unless at least one file to be printed is specified on the command line. If your printer PPD file is stored as <i>/etc/direct/&lt;printer&gt;.ppd</i> or <i>~/.foomatic/direct/&lt;printer&gt;.ppd</i> you can use it by simply specifying &quot;-P <i>&lt;printer&gt;</i>&quot;.</p>
<p>Put a line</p>
<p><b>*FoomaticRIPPostPipe: &quot;| </b><i>&lt;command&gt;</i><b>&quot;</b></p>
<p>into the PPD file, right after <b>*PPD-Adobe: &quot;4.3&quot;</b>, where <i>&lt;command&gt;</i> is a command into which you want to re-direct the output data. Due to the restrictions of PPD files <b>&lt;</b>, <b>&gt;</b>, and <b>&quot;</b> are not allowed in the <i>&lt;command&gt;</i>, replace them as follows:</p>

<pre><b>Character	Replacement</b>
<b>---------------------</b>
<b>	&lt;	&amp;lt;</b>
<b>	&gt;	&amp;gt;</b>
<b>	&quot;	&amp;quot;</b>
<b>	'	&amp;apos;</b>
<b>	&amp;	&amp;amp;</b></pre>
<p>This way you can print directly to your printer, use</p>
<p><b>*FoomaticRIPPostPipe: &quot;| cat &amp;gt; /dev/lp0&quot;</b></p>
<p>or</p>
<p><b>*FoomaticRIPPostPipe: &quot;| cat &amp;gt; /dev/usb/lp0&quot;</b></p>
<p>for local parallel or USB printers. To make normal users able to print this way add them to the group <b>lp</b> and make sure that the appropriate printer device file <i>/dev/...</i> is group-writable for the <b>lp</b> group.</p>
<p>for a TCP/Socket/JetDirect printer with the host name <b>printer</b> listening on port <b>9100</b> you need this:</p>
<p><b>*FoomaticRIPPostPipe: &quot;| /usr/bin/nc -w 1 printer 9100&quot;</b></p>
<p>Note the &quot;-w 1&quot; in the &quot;nc&quot; command line, it makes &quot;nc&quot; exiting immediately after the data is transferred to the printer.</p>
<p><b>*FoomaticRIPPostPipe: &quot;| rlpr -Plp@printserver&quot;</b></p>
<p>directs your jobs to the LPD printer queue <b>lp</b> on the machine named <b>printserver</b>.</p>
<p>See also http://www.openprinting.org/direct-doc.html</p>
 <h2>PRINTING WITH SPOOLER</h2>
<p>See the documentation on the OpenPrinting Web site: http://www.openprinting.org/ </p>
 <h2>CONFIGURATION FILE</h2>
<p>The file <b>/etc/cups/foomatic-rip.conf</b> or if it is not readable the file <b>/etc/foomatic/filter.conf</b> is read whenever foomatic-rip is executed. It allows one to configure the behavior of foomatic-rip as follows (lines beginning with <b>#</b> are comments and therefore get ignored):</p>

<dl> 
<dt><b>debug: 0|1</b></dt> 
<dd>Turns on (<b>1</b>) or off (<b>0</b>) the debug mode. This is equivalent to supplying the <b>--debug</b> command line option. Default setting is <b>0</b>.  </dd> 
<dt><b>echo:</b><i> [&lt;path&gt;/]&lt;executable&gt;</i></dt> 
<dd>Sets the path to an <b><a href="/docs/linux/man/1-echo/">echo</a>(1)</b> executable which supports <b>-n</b>.  </dd> 
<dt><b>gspath:</b><i> [&lt;path&gt;/]&lt;executable&gt;</i></dt> 
<dd>Sets the path to the Ghostscript (<b><a href="/docs/linux/man/1-gs/">gs</a>(1)</b>) executable. To be used if Ghostscript is at a non-standard location or if an alternative Ghostscript should be used.  </dd> 
<dt><b>execpath:</b><i> &lt;path&gt;[:&lt;path&gt;]...</i></dt> 
<dd>Sets the <b>$PATH</b> variable to be used by foomatic-rip.  </dd> 
<dt><b>cupsfilterpath:</b><i> &lt;path&gt;[:&lt;path&gt;]...</i></dt> 
<dd>Sets the directories (colon-separated) in which foomatic-rip searches for CUPS filters.  </dd> 
<dt><b>preferred_shell:</b><i> [&lt;path&gt;/]&lt;executable&gt;</i></dt> 
<dd>Sets the preferred shell to use when executing FoomaticRIPCommandLine and friends. Several PPD files use shell constructs that require a more modern shell like <b>bash</b>, <b>zsh</b>, or <b>ksh</b>.   </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/etc/cups/ppd/&lt;printer&gt;.ppd</dt> 
 
<dt>/etc/direct/&lt;printer&gt;.ppd</dt> 
<dd> <p>The PPD files of the currently defined printers</p>  </dd> 
<dt>/etc/cups/foomatic-rip.conf</dt> 
 
<dt>/etc/foomatic/filter.conf</dt> 
<dd> <p>Configuration file for foomatic-rip</p>    </dd>
</dl> <h2>EXIT STATUS</h2>
<p><b>foomatic-rip</b> returns 0 unless something unexpected happens.</p>
 <h2>AUTHOR</h2>
<p>Till Kamppeter &lt;<i>till.kamppeter@gmail.com</i>&gt; with parts of Manfred Wassmanns's &lt;<i>manolo@NCC-1701.B.Shuttle.de</i>&gt; man pages for the Foomatic 2.0.x filters.</p>
 <h2>BUGS</h2>
<p>None so far.</p>
<p>Please send bug reports to the OpenPrinting bug tracker:</p>
<p>http://bugs.linuxfoundation.org/</p>
<p>Use &quot;OpenPrinting&quot; as the product and &quot;cups-filters&quot; as the component.</p>
