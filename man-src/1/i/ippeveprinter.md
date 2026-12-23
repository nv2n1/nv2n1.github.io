---

title: "ippeveprinter(1)"
name: "ippeveprinter"
section: "1"
letter: "i"
url: "/docs/linux/man/1-ippeveprinter/"
description: "ippeveprinter – an ipp everywhere printer application for cups"
---

<p>ippeveprinter – an ipp everywhere printer application for cups</p> <h2>SYNOPSIS</h2>
<pre><code>ippeveprinter [ --help ] [ --no-web-forms ] [
    --pam-service service ] [ --version ] [ -2 ] [
    -A ] [ -D device-uri ] [ -F
    output-type/subtype ] [ -K keypath ] [ -M
    manufacturer ] [ -P filename.ppd ] [ -V
    ipp-version ] [ -a filename.conf ] [ -c
    command ] [ -d spool-directory ] [ -f
    type/subtype[,...] ] [ -i iconfile.png ] [ -k ]
    [ -l location ] [ -m model ] [ -n
    hostname ] [ -p port ] [ -r
    subtype[,subtype] ] [ -s speed[,color-speed] ] [
    -v[vvv] ] service-name</code></pre><h2>DESCRIPTION</h2>
<p><b>ippeveprinter</b> is a simple Internet Printing Protocol (IPP) server conforming to the IPP Everywhere (PWG 5100.14) specification. It can be used to test client software or act as a very basic print server that runs a command for every job that is printed.</p> <h2>OPTIONS</h2>
<p>The following options are recognized by <b>ippeveprinter:</b></p>
<dl> 
<dt><b>--help</b></dt> 
<dd>Show program usage.</dd> 
<dt><b>--no-web-forms</b></dt> 
<dd>Disable the web interface forms used to update the media and supply levels.</dd> 
<dt><b>--pam-service </b><i>service</i></dt> 
<dd>Set the PAM service name. The default service is &quot;cups&quot;.</dd> 
<dt><b>--version</b></dt> 
<dd>Show the CUPS version.</dd> 
<dt><b>-2</b></dt> 
<dd>Report support for two-sided (duplex) printing.</dd> 
<dt><b>-A</b></dt> 
<dd>Enable authentication for the created printer. <b>ippeveprinter</b> uses PAM to authenticate HTTP Basic credentials.</dd> 
<dt><b>-D </b><i>device-uri</i></dt> 
<dd>Set the device URI for print output. The URI can be a filename, directory, or a network socket URI of the form &quot;socket://ADDRESS[:PORT]&quot; (where the default port number is 9100). When specifying a directory, <b>ippeveprinter</b> will create an output file using the job ID and name.</dd> 
<dt><b>-F </b><i>output-type/subtype[,...]</i></dt> 
<dd>Specifies the output MIME media type. The default is &quot;application/postscript&quot; when the <b>-P</b> option is specified.</dd> 
<dt><b>-M </b><i>manufacturer</i></dt> 
<dd>Set the manufacturer of the printer. The default is &quot;Example&quot;.</dd> 
<dt><b>-P </b><i>filename.ppd</i></dt> 
<dd>Load printer attributes from the specified PPD file. This option is typically used in conjunction with the <b>ippeveps</b>(7) printer command (&quot;-c ippeveps&quot;).</dd> 
<dt><b>-V 1.1</b></dt> 
 
<dt><b>-V 2.0</b></dt> 
<dd>Specifies the maximum IPP version to report. 2.0 is the default.</dd> 
<dt><b>-c </b><i>command</i></dt> 
<dd>Run the specified command for each document that is printed. If &quot;command&quot; is not an absolute path (&quot;/path/to/command&quot;), <b>ippeveprinter</b> looks for the command in the &quot;command&quot; subdirectory of the CUPS binary directory, typically /usr/lib/cups/command or /usr/libexec/cups/command. The <b><a href="/docs/linux/man/1-cups-config/">cups-config</a></b>(1) command can be used to discover the correct binary directory (&quot;cups-config --serverbin&quot;). In addition, the CUPS_SERVERBIN environment variable can be used to override the default location of this directory - see the <b><a href="/docs/linux/man/1-cups/">cups</a></b>(1) man page for more details.</dd> 
<dt><b>-d </b><i>spool-directory</i></dt> 
<dd>Specifies the directory that will hold the print files. The default is a directory under the user's current temporary directory.</dd> 
<dt><b>-f </b><i>type/subtype[,...]</i></dt> 
<dd>Specifies a list of MIME media types that the server will accept. The default depends on the type of printer created.</dd> 
<dt><b>-i </b><i>iconfile.png</i></dt> 
<dd>Specifies the printer icon file for the server. The file must be a PNG format image. The default is an internally-provided PNG image.</dd> 
<dt><b>-k</b></dt> 
<dd>Keeps the print documents in the spool directory rather than deleting them.</dd> 
<dt><b>-l </b><i>location</i></dt> 
<dd>Specifies the human-readable location string that is reported by the server. The default is the empty string.</dd> 
<dt><b>-m </b><i>model</i></dt> 
<dd>Specifies the model name of the printer. The default is &quot;Printer&quot;.</dd> 
<dt><b>-n </b><i>hostname</i></dt> 
<dd>Specifies the hostname that is reported by the server. The default is the name returned by the <b><a href="/docs/linux/man/1-hostname/">hostname</a></b>(1) command.</dd> 
<dt><b>-p </b><i>port</i></dt> 
<dd>Specifies the port number to listen on. The default is a user-specific number from 8000 to 8999.</dd> 
<dt><b>-r off</b></dt> 
<dd>Turns off DNS-SD service advertisements entirely.</dd> 
<dt><b>-r </b><i>subtype[,subtype]</i></dt> 
<dd>Specifies the DNS-SD subtype(s) to advertise. Separate multiple subtypes with a comma. The default is &quot;_print&quot;.</dd> 
<dt><b>-s </b><i>speed[,color-speed]</i></dt> 
<dd>Specifies the printer speed in pages per minute. If two numbers are specified and the second number is greater than zero, the server will report support for color printing. The default is &quot;10,0&quot;.</dd> 
<dt><b>-v[vvv]</b></dt> 
<dd>Be (very) verbose when logging activity to standard error.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The <b>ippeveprinter</b> program returns 1 if it is unable to process the command-line arguments or register the IPP service. Otherwise <b>ippeveprinter</b> will run continuously until terminated.</p> <h2>CONFORMING TO</h2>
<p>The <b>ippeveprinter</b> program is unique to CUPS and conforms to the IPP Everywhere (PWG 5100.14) specification.</p> <h2>ENVIRONMENT</h2>
<p><b>ippeveprinter</b> adds environment variables starting with &quot;IPP_&quot; for all IPP Job attributes in the print request. For example, when executing a command for an IPP Job containing the &quot;media&quot; Job Template attribute, the &quot;IPP_MEDIA&quot; environment variable will be set to the value of that attribute.</p>
<p>In addition, all IPP &quot;xxx-default&quot; and &quot;pwg-xxx&quot; Printer Description attributes are added to the environment. For example, the &quot;IPP_MEDIA_DEFAULT&quot; environment variable will be set to the default value for the &quot;media&quot; Job Template attribute.</p>
<p>Enumerated values are converted to their keyword equivalents. For example, a &quot;print-quality&quot; Job Template attribute with a enum value of 3 will become the &quot;IPP_PRINT_QUALITY&quot; environment variable with a value of &quot;draft&quot;. This string conversion only happens for standard Job Template attributes, currently &quot;finishings&quot;, &quot;orientation-requested&quot;, and &quot;print-quality&quot;.</p>
<p>Finally, the &quot;CONTENT_TYPE&quot; environment variable contains the MIME media type of the document being printed, the &quot;DEVICE_URI&quot; environment variable contains the device URI as specified with the &quot;-D&quot; option, the &quot;OUTPUT_FORMAT&quot; environment variable contains the output MIME media type, and the &quot;PPD&quot; environment variable contains the PPD filename as specified with the &quot;-P&quot; option.</p> <h2>COMMAND OUTPUT</h2>
<p>Unless they communicate directly with a printer, print commands send printer-ready data to the standard output.</p>
<p>Print commands can send messages back to <b>ippeveprinter</b> on the standard error with one of the following prefixes:</p>
<dl> 
<dt><b>ATTR: </b><i>attribute=value[ attribute=value]</i></dt> 
<dd>Sets the named attribute(s) to the given values. Currently only the &quot;job-impressions&quot; and &quot;job-impressions-completed&quot; Job Status attributes and the &quot;marker-xxx&quot;, &quot;printer-alert&quot;, &quot;printer-alert-description&quot;, &quot;printer-supply&quot;, and &quot;printer-supply-description&quot; Printer Status attributes can be set.</dd> 
<dt><b>DEBUG: </b><i>Debugging message</i></dt> 
<dd>Logs a debugging message if at least two -v's have been specified.</dd> 
<dt><b>ERROR: </b><i>Error message</i></dt> 
<dd>Logs an error message and copies the message to the &quot;job-state-message&quot; attribute.</dd> 
<dt><b>INFO: </b><i>Informational message</i></dt> 
<dd>Logs an informational/progress message if -v has been specified and copies the message to the &quot;job-state-message&quot; attribute unless an error has been reported.</dd> 
<dt><b>STATE: </b><i>keyword[,keyword,...]</i></dt> 
<dd>Sets the printer's &quot;printer-state-reasons&quot; attribute to the listed keywords.</dd> 
<dt><b>STATE: -</b><i>keyword[,keyword,...]</i></dt> 
<dd>Removes the listed keywords from the printer's &quot;printer-state-reasons&quot; attribute.</dd> 
<dt><b>STATE: +</b><i>keyword[,keyword,...]</i></dt> 
<dd>Adds the listed keywords to the printer's &quot;printer-state-reasons&quot; attribute.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Run <b>ippeveprinter</b> with a service name of My Cool Printer:</p>
<pre>    ippeveprinter &quot;My Cool Printer&quot;</pre>
<p>Run the <b><a href="/docs/linux/man/1-file/">file</a></b>(1) command whenever a job is sent to the server:</p>
<pre>    ippeveprinter -c /usr/bin/file &quot;My Cool Printer&quot;</pre> <h2>SEE ALSO</h2>
<p><b>ippevepcl</b>(7), <b>ippeveps</b>(7), PWG Internet Printing Protocol Workgroup (http://www.pwg.org/ipp)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2020-2024 by OpenPrinting.</p>
