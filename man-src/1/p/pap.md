---

title: "pap(1)"
name: "pap"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pap/"
description: "pap – client interface to remote printers using Printer Access Protocol"
---

<p>pap – client interface to remote printers using Printer Access Protocol</p> <h2>Synopsis</h2>
<pre><code>pap [-A address] [-c] [-d] [-e] [-E] [-p nbpname] [-s statusfile] [-w] [-W] [files]</code></pre><h2>Description</h2>
<p><b>pap</b> is used to connect and send files to an AppleTalk connected printer using the Apple Printer Access Protocol (PAP). When <b>pap</b> starts execution, it tries to open a session with the printer using PAP, and then downloads the <i>files</i> to the printer.</p>
<p>If no <i>files</i> are given on the command line, <b>pap</b> begins reading from standard input.</p>
<p>If no printer is specified on the command line, <b>pap</b> looks for a file called <i>.paprc</i> in the current working directory and reads it to obtain the <i>nbpname</i> of a printer. Blank lines and lines that begin with a `<i>#</i>’ are ignored. <i>type</i> and <i>zone</i> default to <i>LaserWriter</i> and the zone of the local host, respectively.</p>
<p>Note that <b>pap</b> is designed to be useful as a communication filter for sending <b>lpd</b>(8) spooled print jobs to AppleTalk connected printers. See <b><a href="/docs/linux/man/8-psf/">psf</a></b>(8) for hints on how to use it this way.</p> <h2>Options</h2>
<p><b>-A</b> <i>address</i></p> <p>Connect to the printer with Appletalk address <i>address</i> and do not consult the <i>.paprc</i> file to find a printer name. See <b><a href="/docs/linux/man/3-atalk_aton/">atalk_aton</a></b>(3) for the syntax of <i>address</i>.</p> <p><b>-c</b></p> <p>Take cuts. The PAP protocol specified a simple queuing procedure, such that the clients tell the printer how long they have been waiting to print. This option causes <b>pap</b> to lie about how long it has been waiting.</p> <p><b>-d</b></p> <p>Enable debug output.</p> <p><b>-e</b></p> <p>Send any message from the printer to stderr instead of stdout. <b><a href="/docs/linux/man/8-psf/">psf</a></b>(8) invokes <b>pap</b> with this option.</p> <p><b>-E</b></p> <p>Don’t wait for EOF from the printer. This option is useful for printers which don’t implement PAP correctly. In a correct implementation, the client side should wait for the printer to return EOF before closing the connection. Some clients don’t wait, and hence some printers have related bugs in their implementation.</p> <p><b>-p</b> <i>nbpname</i></p> <p>Connect to the printer named <i>nbpname</i> and do not consult the <i>.paprc</i> file to find a printer name. See <b><a href="/docs/linux/man/3-nbp_name/">nbp_name</a></b>(3) for the syntax of <i>nbpname</i>.</p> <p><b>-s</b> <i>statusfile</i></p> <p>Update the file called <i>statusfile</i> to contain the most recent status message from the printer. <b>pap</b> gets the status from the printer when it is waiting for the printer to process input. The <i>statusfile</i> will contain a single line terminated with a newline. This is useful when <b>pap</b> is invoked by <b><a href="/docs/linux/man/8-psf/">psf</a></b>(8) within <i>lpd</i>’s spool directory.</p> <p><b>-w</b></p> <p>Wait for the printer status to contain the word “waiting” before sending the job. This is to defeat printer-side spool available on HP IV and V printers.</p> <p><b>-W</b></p> <p>Wait for the printer status to contain the word “idle” before sending the job. This is to defeat printer-side spool available on HP IV and V printers.</p> <h2>Files</h2>
<p><i>.paprc</i></p> <p>file read to obtain printer name if not specified on command line</p> <h2>See Also</h2>
<p><a href="/docs/linux/man/3-nbp_name/">nbp_name</a>(3), <a href="/docs/linux/man/3-atalk_aton/">atalk_aton</a>(3), lpd(8), <a href="/docs/linux/man/8-psf/">psf</a>(8)</p> <h2>Author</h2>
<p>Contributors to the Netatalk Project (https://netatalk.io/contributors)</p>
