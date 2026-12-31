---

title: "lofromtemplate(1)"
name: "lofromtemplate"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lofromtemplate/"
description: "libreoffice – LibreOffice office suite"
---

<p>libreoffice - LibreOffice office suite</p>
 <h2>SYNOPSIS</h2>
<pre><code>libreoffice [--accept=accept-string] [--base] [--calc] [--cat file] [--convert-to output_file_extension[:output_filter_name] [--outdir output_dir] file]... [--display display] [--draw] [--global] [--headless] [--help|-h|-?] [--impress] [--invisible] [--infilter="&lt;filter&gt;"] [--math] [--minimized] [-n file]... [--nodefault] [--nolockcheck] [--nologo] [--norestore] [-o file]... [-p file...] [--print-to-file [--printer-name printer_name] [--outdir output_dir] file]... [--pt printername file...] [--script-cat file] [--show Impress file]... [--unaccept=accept-string] [--terminate_after_init] [--view file]... [--web] [--writer] [file...]
lobase
localc
lodraw
lofromtemplate
loimpress
lomath
loweb
lowriter</code></pre><h2>DESCRIPTION</h2>
<p>LibreOffice (LO for short) is a multi-platform office productivity suite. It was derived from OpenOffice.org 3.3 Beta on September 28, 2010.</p>
<p><b>libreoffice</b> is a shell script that sets up the environment and passes the command line arguments to the <b>soffice.bin</b> binary.</p>
<p>Alternatively, the following helper scripts start the respective module:</p>
<p>sbase, scalc, sdraw, simpress, smath, sofficerc, swriter</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>--accept=</b><i>accept-string</i></dt> 
<dd>Specifies a UNO-URL connect-string to create a UNO acceptor through which other programs can connect to access the API. Note that API access allows execution of arbitrary commands. The syntax of a UNO-URL connect-string is: <i>uno:connection-type,params;protocol-name,params;ObjectName</i>  </dd> 
<dt><b>--base</b></dt> 
<dd>Starts the wizard for a new Base document.  </dd> 
<dt><b>--calc</b></dt> 
<dd>Starts with a new Calc document.  </dd> 
<dt><b>--cat</b> <i>file</i>...</dt> 
<dd>Dump text content of the following files to console (implies --headless). Cannot be used with --convert-to.  </dd> 
<dt><b>--convert-to</b> output_file_extension[:output_filter_name] [--outdir output_dir] <i>file</i>...</dt> 
<dd>Batch converts files. If <i>--outdir</i> is not specified then the current working directory is used as the output directory for the converted files. It implies <i>--headless</i>. <p>Examples:</p> <p><b>--convert-to</b> pdf *.doc</p> <p>Converts all .doc files to PDFs.</p> <p><b>--convert-to</b> pdf:writer_pdf_Export --outdir /home/user *.doc</p> <p>Converts all .doc files to PDFs using the settings in the Writer PDF export dialog and saving them in /home/user.</p>  </dd> 
<dt><b>--display </b><i>display</i></dt> 
<dd>This option specifies the X server to use; see <b><a href="/docs/linux/man/7-x/">X</a></b>(7)  </dd> 
<dt><b>--draw</b></dt> 
<dd>Starts with a new Draw document.  </dd> 
<dt><b>--global</b></dt> 
<dd>Starts with a new Global document.  </dd> 
<dt><b>--headless</b></dt> 
<dd>Starts in &quot;headless mode&quot;, which allows using the application without user a interface. <p>This special mode can be used when the application is controlled by external clients via the API.</p> <p>It implies --invisible and strictly ignores any GUI environment. --quickstart does not work with this parameter.</p>  </dd> 
<dt><b>--help</b>|<b>-h</b>|<b>-?</b></dt> 
<dd>Lists LibreOffice command line parameters.  </dd> 
<dt><b>--impress</b></dt> 
<dd>Starts with a new Impress document.  </dd> 
<dt><b>--invisible</b></dt> 
<dd>Starts in invisible mode. <p>Neither the start-up logo nor the initial program window will be visible. LO can be controlled and documents and dialogs can be opened via the API.</p> <p>When started with this parameter, it can only be quit using the taskmanager (Windows) or the kill command (UNIX based systems).</p> <p>--quickstart does not work with this parameter.</p>  </dd> 
<dt><b>--infilter=&quot;&lt;filter&gt;&quot;</b></dt> 
<dd>Force an input filter type if possible. For example --infilter=&quot;Calc Office Open XML&quot; only  </dd> 
<dt><b>--math</b></dt> 
<dd>Starts with a new Math document.  </dd> 
<dt><b>--minimized</b></dt> 
<dd>Keeps the splash screen minimized.  </dd> 
<dt><b>-n </b><i>template</i>...</dt> 
<dd>Creates the a new document from the given templates.  </dd> 
<dt><b>--nodefault</b></dt> 
<dd>Starts LO without creating a new document. The next time you start LO, the welcome screen is shown. <p>It's used together with <b>--nologo</b> by quick starters. Note that <b>--quickstart</b> has no longer been supported since OpenOffice.org 2.0.0.</p>  </dd> 
<dt><b>--nolockcheck</b></dt> 
<dd>Disables the check for remote instances using the installation.  </dd> 
<dt><b>--nologo</b></dt> 
<dd>Disables the splash screen at program start.  </dd> 
<dt><b>--norestore</b></dt> 
<dd>Disables restart and file recovery after a system crash. It is possible that LO will try to restore a file it keeps crashing on, if that happens <b>--norestore</b> is the only way to start LO.  </dd> 
<dt><b>--nosplash</b></dt> 
<dd>Disables the splash screen at program start.  </dd> 
<dt><b>-o </b><i>file</i>...</dt> 
<dd>Opens the given files for editing, even templates. <p>Without <b>-o</b> a template file would create a new document derived from that template.</p>  </dd> 
<dt><b>-p </b><i>file</i>...</dt> 
<dd>Prints the given files to the default printer and ends. The splash screen does not appear. <p>If the file name contains spaces, then it must be enclosed in quotation marks.</p>  </dd> 
<dt><b>--print-to-file [--printer-name printer_name] [--outdir output_dir] file...</b></dt> 
<dd>Batch print files to file. If --printer-name is not specified the default printer is used. If --outdir is not specified then the current working directory is used as the output directory for the converted files. <p>Examples:</p> <p>--print-to-file *.doc</p> <p>Prints all .doc files to the current working directory using the default printer.</p> <p>--print-to-file --printer-name nasty_lowres_printer --outdir /home/user *.doc</p> <p>Prints all .doc files to /home/user directory using the nasty_lowres_printer.</p>  </dd> 
<dt><b>--pt </b><i>printername</i> <i>file</i>...</dt> 
<dd>Prints the given files to the printer <i>printername</i> and ends. The splash screen does not appear. <p>If a file name contains spaces, then it must be enclosed in quotation marks.</p>  </dd> 
<dt><b>--quickstart </b><b>--quickstart=no</b></dt> 
<dd>Starts LO with its quick starter. <b>--quickstart disable the quick starter.</b> <p>Does not work with --invisible or --headless.</p>  </dd> 
<dt><b>--script-cat</b> <i>file</i></dt> 
<dd>Dump text content of any scripts embedded in the files to console (implies --headless). Cannot be used with --convert-to.  </dd> 
<dt><b>--show </b><i>Impress file</i>...</dt> 
<dd>Opens the given Impress files, starts the presentation and quits after they have finished.  </dd> 
<dt><b>--unaccept=</b><i>accept-string</i></dt> 
<dd>Closes an acceptor that was created with <b>--accept</b> option. <p>Use <b>--unaccept</b>=<i>all</i> to close all open acceptors.</p>  </dd> 
<dt><b>--terminate_after_init</b></dt> 
<dd>Starts LO and terminates after it registers some UNO services. Doesn't show the splash during startup.  </dd> 
<dt><b>--view </b><i>file</i>...</dt> 
<dd>Opens the given files read-only creating a temporary copy of them at $TMPDIR.  </dd> 
<dt><b>--web</b></dt> 
<dd>Starts with a new HTML document.  </dd> 
<dt><b>--writer</b></dt> 
<dd>Starts with a new Writer document.  </dd>
</dl> <h2>TROUBLESHOOTING PROBLEMS</h2>
<p>See <b>http://wiki.documentfoundation.org/BugReport</b> for more details on how to report bugs in LibreOffice.</p> <h2>SEE ALSO</h2>
<p><b>http://www.documentfoundation.org/</b></p>
 <h2>AUTHOR</h2>
<p>This manual page was created by Rene Engelhard &lt;rene@debian.org&gt; for the Debian GNU/Linux Distribution, because the original package does not have one. It was updated for Novell by Petr Mladek &lt;petr.mladek@novell.com&gt; and adapted for LibreOffice by Philipp Weissenbacher &lt;philipp.weissenbacher@gmail.com&gt;.</p>
