---
title: "apsfilterconfig(8)"
name: "apsfilterconfig"
section: "8"
letter: "a"
url: "/docs/linux/man/8-apsfilterconfig/"
description: "apsfilter – magic print filter with auto file type recognition"
---

<p><code>apsfilter</code> – magic print filter with auto file type recognition</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>lpr</code></td> <td>[<code>-P</code><var>printer</var>] [<code>-C</code> <var>option1:...:optionN</var>] [<var>file ...</var>] (lpd style)</td> </tr>
</table><table> <tr> <td><code>lpr</code></td> <td>[<code>-P</code><var>printer</var>] [<code>-Z</code> <var>option1:...:optionN</var>] [<var>file ...</var>] (LPRng style)</td> </tr>
</table><table> <tr> <td><code>lp</code></td> <td>[<code>-d</code> <var>printer</var>] [<code>-o</code> <var>option1:...:optionN</var>] [<var>file ...</var>] (Solaris style)</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>Apsfilter</code> is a magic print filter which allows you to print different document types “automagically” without having to convert them manually into a document format which is understood by your printer hardware.</p>
<p><code>Apsfilter</code> uses third-party software to convert every supported file type into PostScript (PS) first. If you have a real PS printer, the data stream is then sent directly to the PS printer, otherwise it is piped through the famous PS interpreter <a href="/docs/linux/man/1-gs/">gs</a>(1) which supports a wide range of output devices.</p>
<p>Thus the question whether a particular printer is supported by <code>apsfilter</code> is actually the question of it either understanding PS directly, or being supported by <a href="/docs/linux/man/1-gs/">gs</a>(1) in some way (possibly using some emulation of another printer's software interface, like Epson's ESC/P2 or HP's PCL).</p>
<p>Another important thing to remember is that the required driver support has to be present in the installed <a href="/docs/linux/man/1-gs/">gs</a>(1) binary. <code>gs -h</code> lists (among others) which drivers are currently compiled in. SETUP warns when a selected driver is missing and guides in choosing another driver.</p>
<p>The <i>FreeBSD ports collection</i> offers an easy and comfortable framework for FreeBSD users to configure and install apsfilter, <a href="/docs/linux/man/1-gs/">gs</a>(1), gs third-party driver and filter programs for their personal needs.</p>
<p>The <code>apsfilter</code> script is designed to avoid temporary files as much as possible. So it is very efficient in use and doesn't fill up filesystems even when printing large printjobs in high resolution and best print quality.</p>
<p><code>Apsfilter</code> offers a wide range of customization options through config files and <a href="/docs/linux/man/1-lpr/">lpr</a>(1) command line options, see below.</p> <h3>Advantages over other magic filters</h3>
<p><code>Apsfilter</code> and its SETUP is completely written in a script language (see <a href="/docs/linux/man/1-sh/">sh</a>(1) ). So it is easy to understand and modify even for users and admins who are quite new to the Unix business.</p>
<p><code>Apsfilter</code> is highly customizable and its developement since 1994 has shown that it scales very well with the still growing demand of additional features.</p> <h3>Supported printers</h3>
<p>Apsfilter supports locally connected serial, parallel and USB printers.</p>
<p>Remote printing cababilities: Unix remote printing (lpd protocol), printing to an AppleTalk remote printer via <a href="/docs/linux/man/1-pap/">pap</a>(1) as well as Windows remote printing via SAMBAs <a href="/docs/linux/man/1-smbclient/">smbclient</a>(1) on Windows 95/98/NT/2000 printer as guest user or using a real password protected Windows account.</p>
<p><code>Apsfilter</code> 's SETUP utility supports in installing all supported printer types, no matter if local or remote printer, into the printer capability database /etc/printcap.</p> <h3>Supported file types</h3>
<p>ar, arc, arj, ASCII, BMP, CAB, cpio, DATA, DVI, FBM, FIG, FITS, GIF, Group 3 FAX, HTML, IFF ILBM, JPEG, Kodak Photo CD (PCD), LHA, MGR, MIFF, PAM, PGM, PBM, PNM, PPM, PDF, PNG, Postscript (PS), RAR, RLE, RPM, SGI, Sketch, Sunraster, TAR, Targa (TGA), TIFF ROFF, WMF, WorPerfect graphics, XCF, X Pixmap (XPM), X Window dump (XWD), ZIP, ZOO. Note that actual support depends on the installed filter programs.</p> <h3>Installation</h3>
<p>Extract the tarball and execute <code>./configure</code> in the <code>apsfilter</code> directory (maybe with some options; use <code>./configure --help</code> to see a listing).</p>
<p>After that, login as root and call <code>make install</code>; then you can set up printers with <code>/usr/share/apsfilter/SETUP</code>.</p>
<p>SETUP adds the printer to the /etc/printcap database to make it available to the lpd(8) print spooler, and configures <code>apsfilter</code> for operation with that printer.</p>
<p>After successfull installation, SETUP remembers its previous configuration settings in a file called SETUP.cfg.</p> <h3>Command line options</h3>
<p>Several command line options to <code>apsfilter</code> are available which allow the user to influence the printing quality, color mode, paper size etc. The <i>handbook</i> includes a detailed listing.</p>
<dl> 
<dt><code>draft</code></dt> 
<dd>Draft quality.</dd> 
<dt><code>lo|low</code></dt> 
<dd>Low quality.</dd> 
<dt><code>med|medium</code></dt> 
<dd>Medium quality.</dd> 
<dt><code>hi|high</code></dt> 
<dd>High quality.</dd> 
<dt><code>photo</code></dt> 
<dd>Photo quality.</dd> 
<dt><code>uni|bi</code></dt> 
<dd>Uni-/bi-directional sweeps.</dd> 
<dt><code>plain</code></dt> 
<dd>Plain paper.</dd> 
<dt><code>coated</code></dt> 
<dd>Coated (inkjet) paper.</dd> 
<dt><code>glossy</code></dt> 
<dd>Glossy paper.</dd> 
<dt><code>premium</code></dt> 
<dd>Premium (photo) paper.</dd> 
<dt><code>trans</code></dt> 
<dd>Transparencies.</dd> 
<dt><code>color|colour</code></dt> 
<dd>Color printing.</dd> 
<dt><code>gray|grey</code></dt> 
<dd>Gray printing.</dd> 
<dt><code>mono</code></dt> 
<dd>B/W printing.</dd> 
<dt><code>auto</code></dt> 
<dd>Automatic filetype recognition and data conversion.</dd> 
<dt><code>ascii</code></dt> 
<dd>Force printing as ASCII document. For example to print Postscript source code without actually interpreting it.</dd> 
<dt><code>raw</code></dt> 
<dd>Pass-through mode, your print data won't be changed by any filter.</dd> 
<dt><code>a3|a4|legal|ledger|tabloid</code></dt> 
<dd>Paper size.</dd> 
<dt><code>a2ps|mpage|enscript|recode</code></dt> 
<dd>Text file filter to use, when printing ASCII documents.</dd> 
<dt><code>tray0...tray9</code></dt> 
<dd>Paper feed tray number.</dd> 
<dt><code>pretty=N</code></dt> 
<dd>highlight level for pretty-printing (N=0,1,2)</dd> 
<dt><code>header|noheader</code></dt> 
<dd>Whether you want headers in your text prints.</dd> 
<dt><code>border|noborder</code></dt> 
<dd>Whether you want borders in your text prints.</dd> 
<dt><code>1pps|2pps|4pps|8pps</code></dt> 
<dd>Pages per sheet.</dd> 
<dt><code>landscape|portrait</code></dt> 
<dd>Paper orientation.</dd> 
<dt><code>book</code></dt> 
<dd>Output pages in &quot;book&quot; format, implies &quot;2pps,duplex,shortbind&quot;</dd> 
<dt><code>duplex|simplex</code></dt> 
<dd>Whether to use duplex mode or not.</dd> 
<dt><code>shortbind|longbind</code></dt> 
<dd>Paper binding edge.</dd> 
<dt><code>copies=N</code></dt> 
<dd>Number of copies.</dd>
</dl> <h2>EXAMPLES</h2>
<p><code>lpr -C high:color:glossy file.gif tex.dvi.gz file.html ...</code></p>
<p>prints some files of different types no matter whether compressed or not on the Unix default printer (see <a href="/docs/linux/man/1-lpr/">lpr</a>(1) ).</p>
<p>The <code>-C</code> option to the <code>lpr</code> command sets additional ghostscript driver-specific options. Here, ‘<code>high</code>’ means <i>high resolution</i> (e. g. 600 dpi for an HP Printer using gs's “cdj850” printer driver), <i>color output</i> (e.g. 32 bits per pixel), and the paper type is set to <i>glossy paper</i></p>

<p><code>lpr -C duplex somefile</code></p>
<p>enables <i>pseudo duplex printing</i> by halting the print queue after printing a documents even pages and so giving the user a chance to flip paper and restart printing after executing a special user command on the command line.</p>
<p>User gets a notification mail containing a session oriented magic <i>wakeup command</i> and <i>key</i> which restarts printing of the odd pages of the print job.</p>
<p>The so called <i>magic command</i> makes sure that only the initiator of the print job is able to restart printing after reinserting the paper.</p>
<p><i>Beware,</i> if you have nasty users, this can cause print jobs to hang, filling up the print queue and at least the /var file system.</p> <h2>FILES</h2>
<dl> 
<dt>/etc/printcap</dt> 
<dd>printer capability data base</dd> 
<dt>/usr/share/apsfilter/bin/apsfilter</dt> 
<dd>apsfilter script</dd> 
<dt>/usr/share/apsfilter/SETUP</dt> 
<dd>printer installation script, creates/updates /etc/printcap</dd> 
<dt>/usr/share/apsfilter/SETUP.cfg</dt> 
<dd>saved settings from last printer setup</dd> 
<dt>/usr/share/doc/apsfilter/handbook.html</dt> 
<dd>the apsfilter handbook in HTML format</dd> 
<dt>/etc/apsfilter/</dt> 
<dd>configuration directory</dd> 
<dt>/etc/apsfilter/apsfilterrc</dt> 
<dd>global configuration file</dd> 
<dt>/etc/apsfilter/apsN/</dt> 
<dd>printer specific configuration directory</dd> 
<dt>/etc/apsfilter/apsN/apsfilterrc</dt> 
<dd>printer specific configuration file</dd> 
<dt>$HOME/.apsfilter/apsfilterrc.apsN</dt> 
<dd>user definable printer specific configuration file</dd> 
<dt>/etc/apsfilter/apsN/smbclient.conf</dt> 
<dd>smbclient config file for printing on Windows remote printer</dd> 
<dt>/etc/apsfilter/apsN/pap.conf</dt> 
<dd>pap config file for printing on AppleTalk printer</dd> 
<dt>/etc/apsfilter/apsN/lpr.conf</dt> 
<dd>config file for remote printer that needs special treatment</dd>
</dl> <h2>SEE ALSO</h2>
<p>aps2file(1), apsfilter-bug(1), apspreview(1), <a href="/docs/linux/man/1-gs/">gs</a>(1), gs-hpdj(1), <a href="/docs/linux/man/1-lpr/">lpr</a>(1), <a href="/docs/linux/man/1-smbclient/">smbclient</a>(1), apsfilterrc(5), printcap(5), lpd(8)</p> <h2>BUGS</h2>
<p>See apsfilter software center - <code>http://www.apsfilter.org/</code> - for new versions, bugfixes and known bugs.</p>
<p>Please use the new tool apsfilter-bug(1) to release bug- or problem reports. It automatically presents you a <code>form</code> in an editor window which asks you some standard questions. If you save and quit the editor session, then this report is sent automatically via <code>e-mail</code> to the proper apsfilter mailinglist.</p>
<p>If apsfilter fails to print something or prints it in a way you wouldn't expect and you want to report an apsfilter error then please save the debugging output of one print session using the new aps2file(1) utility by typing <code>aps2file -D -Z options file &gt; /dev/null 2&gt; file.debug</code> and including the debugging output in the file <code>file.debug</code> into the edit session of the <code>apsfilter-bug</code> utility, so that it is included into the mail to the apsfilter mailinglist.</p>
<p>Please note that you need to run /bin/sh (Bourne Shell), bash or a compatible shell, so that the above mentioned output redirection works. Under C-shell (/bin/csh) or tcsh it would't work. If you don't know, then simply make sure you use the Bournce shell by typing <code>/bin/sh</code> or <code>bash</code>, then you should have no problems with redirection of <code>stdout</code> and <code>stderr</code> (&gt; /dev/null 2&gt; file.debug).</p> <h2>DOCUMENTATION</h2>
<p>See official apsfilter homepage</p>
<dl> 
<dt>http://www.apsfilter.org/handbook.html</dt> 
<dd>Apsfilter Handbook including the Frequently Asked Questions (FAQ)</dd>
</dl> <h2>USER FORUM</h2>
<p>Please send questions to the official apsfilter help channel <code>apsfilter-help@apsfilter.org</code>. The above section <code>BUGS</code> and the file <code>HOWTO-BUGREPORTS</code> tells you how to report bugs. If you want to know how to troubleshoot your apsfilter installation, please read the manpage aps2file(1) and apsfilter-bug(1) as well as the <code>Apsfilter Handbook</code> carefully.</p> <h2>HISTORY</h2>
<p>The <code>apsfilter</code> manpage appeared first in apsfilter V 5.4.0.</p>
