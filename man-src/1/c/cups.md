---

title: "cups(1)"
name: "cups"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cups/"
description: "cups – a standards-based, open source printing system"
---

<p>cups – a standards-based, open source printing system</p> <h2>DESCRIPTION</h2>
<p><b>CUPS</b> is the software you use to print from applications like word processors, email readers, photo editors, and web browsers. It converts the page descriptions produced by your application (put a paragraph here, draw a line there, and so forth) into something your printer can understand and then sends the information to the printer for printing.</p>
<p>Now, since every printer manufacturer does things differently, printing can be very complicated. <b>CUPS</b> does its best to hide this from you and your application so that you can concentrate on printing and less on how to print. Generally, the only time you need to know anything about your printer is when you use it for the first time, and even then <b>CUPS</b> can often figure things out on its own.</p> <h3>HOW DOES IT WORK?</h3>
<p>The first time you print to a printer, <b>CUPS</b> creates a queue to keep track of the current status of the printer (everything OK, out of paper, etc.) and any pages you have printed. Most of the time the queue points to a printer connected directly to your computer via a USB port, however it can also point to a printer on your network, a printer on the Internet, or multiple printers depending on the configuration. Regardless of where the queue points, it will look like any other printer to you and your applications.</p>
<p>Every time you print something, <b>CUPS</b> creates a job which contains the queue you are sending the print to, the name of the document you are printing, and the page descriptions. Job are numbered (queue-1, queue-2, and so forth) so you can monitor the job as it is printed or cancel it if you see a mistake. When <b>CUPS</b> gets a job for printing, it determines the best programs (filters, printer drivers, port monitors, and backends) to convert the pages into a printable format and then runs them to actually print the job.</p>
<p>When the print job is completely printed, <b>CUPS</b> removes the job from the queue and moves on to any other jobs you have submitted. You can also be notified when the job is finished, or if there are any errors during printing, in several different ways.</p> <h3>WHERE DO I BEGIN?</h3>
<p>The easiest way to start is by using the web interface to configure your printer. Go to &quot;http://localhost:631&quot; and choose the Administration tab at the top of the page. Click/press on the Add Printer button and follow the prompts.</p>
<p>When you are asked for a username and password, enter your login username and password or the &quot;root&quot; username and password.</p>
<p>After the printer is added you will be asked to set the default printer options (paper size, output mode, etc.) for the printer. Make any changes as needed and then click/press on the Set Default Options button to save them. Some printers also support auto-configuration - click/press on the Query Printer for Default Options button to update the options automatically.</p>
<p>Once you have added the printer, you can print to it from any application. You can also choose Print Test Page from the maintenance menu to print a simple test page and verify that everything is working properly.</p>
<p>You can also use the <b><a href="/docs/linux/man/8-lpadmin/">lpadmin</a></b>(8) and <b><a href="/docs/linux/man/8-lpinfo/">lpinfo</a></b>(8) commands to add printers to <b>CUPS</b>. Additionally, your operating system may include graphical user interfaces or automatically create printer queues when you connect a printer to your computer.</p> <h3>HOW DO I GET HELP?</h3>
<p>The <b>OpenPrinting CUPS</b> website (https://openprinting.github.io/cups) provides access to the <i>cups</i> and <i>cups-devel</i> mailing lists, additional documentation and resources, and a bug report database. Most vendors also provide online discussion forums to ask printing questions for your operating system of choice.</p> <h2>ENVIRONMENT</h2>
<p><b>CUPS</b> commands use the following environment variables to override the default locations of files and so forth. For security reasons, these environment variables are ignored for setuid programs:</p>
<dl> 
<dt><b>CUPS_ANYROOT</b></dt> 
<dd>Whether to allow any X.509 certificate root (Y or N).</dd> 
<dt><b>CUPS_CACHEDIR</b></dt> 
<dd>The directory where semi-persistent cache files can be found.</dd> 
<dt><b>CUPS_DATADIR</b></dt> 
<dd>The directory where data files can be found.</dd> 
<dt><b>CUPS_ENCRYPTION</b></dt> 
<dd>The default level of encryption (Always, IfRequested, Never, Required).</dd> 
<dt><b>CUPS_EXPIREDCERTS</b></dt> 
<dd>Whether to allow expired X.509 certificates (Y or N).</dd> 
<dt><b>CUPS_GSSSERVICENAME</b></dt> 
<dd>The Kerberos service name used for authentication.</dd> 
<dt><b>CUPS_SERVER</b></dt> 
<dd>The hostname/IP address and port number of the CUPS scheduler (hostname:port or ipaddress:port).</dd> 
<dt><b>CUPS_SERVERBIN</b></dt> 
<dd>The directory where server helper programs, filters, backend, etc. can be found.</dd> 
<dt><b>CUPS_SERVERROOT</b></dt> 
<dd>The root directory of the server.</dd> 
<dt><b>CUPS_STATEDIR</b></dt> 
<dd>The directory where state files can be found.</dd> 
<dt><b>CUPS_USER</b></dt> 
<dd>Specifies the name of the user for print requests.</dd> 
<dt><b>HOME</b></dt> 
<dd>Specifies the home directory of the current user.</dd> 
<dt><b>IPP_PORT</b></dt> 
<dd>Specifies the default port number for IPP requests.</dd> 
<dt><b>LOCALEDIR</b></dt> 
<dd>Specifies the location of localization files.</dd> 
<dt><b>LPDEST</b></dt> 
<dd>Specifies the default print queue (System V standard).</dd> 
<dt><b>PRINTER</b></dt> 
<dd>Specifies the default print queue (Berkeley standard).</dd> 
<dt><b>TMPDIR</b></dt> 
<dd>Specifies the location of temporary files.</dd>
</dl> <h2>FILES</h2>
<pre><i>~/.cups/client.conf</i>
<i>~/.cups/lpoptions</i></pre> <h2>CONFORMING TO</h2>
<p><b>CUPS</b> conforms to the Internet Printing Protocol version 2.1 and implements the Berkeley and System V UNIX print commands.</p> <h2>NOTES</h2>
<p>CUPS printer drivers, backends, and PPD files are deprecated and will no longer be supported in a future feature release of CUPS. Printers that do not support IPP can be supported using applications such as <b><a href="/docs/linux/man/1-ippeveprinter/">ippeveprinter</a></b>(1).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-cancel/">cancel</a></b>(1), <b>client.conf</b>(5), <b><a href="/docs/linux/man/8-cupsctl/">cupsctl</a></b>(8), <b><a href="/docs/linux/man/8-cupsd/">cupsd</a></b>(8), <b><a href="/docs/linux/man/1-lp/">lp</a></b>(1), <b><a href="/docs/linux/man/8-lpadmin/">lpadmin</a></b>(8), <b><a href="/docs/linux/man/8-lpinfo/">lpinfo</a></b>(8), <b><a href="/docs/linux/man/1-lpoptions/">lpoptions</a></b>(1), <b><a href="/docs/linux/man/1-lpr/">lpr</a></b>(1), <b><a href="/docs/linux/man/1-lprm/">lprm</a></b>(1), <b><a href="/docs/linux/man/1-lpq/">lpq</a></b>(1), <b><a href="/docs/linux/man/1-lpstat/">lpstat</a></b>(1), CUPS Online Help (http://localhost:631/help), OpenPrinting CUPS Web Site (https://openprinting.github.io/cups), PWG Internet Printing Protocol Workgroup (http://www.pwg.org/ipp)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2020-2024 by OpenPrinting.</p>
