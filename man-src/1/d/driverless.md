---

title: "driverless(1)"
name: "driverless"
section: "1"
letter: "d"
url: "/docs/linux/man/1-driverless/"
description: "driverless – PPD generator utility for driverless printing"
---

<p><b>driverless </b>- PPD generator utility for driverless printing <b></b></p> <h2>SYNOPSIS</h2>
<pre><code>driverless [-h | --help | --version] [-d | -v | --debug] [list] [_ipps._tcp] [_ipp._tcp] [--std-ipp-uris] | [cat driver URI] | [IPP printer URI]</code></pre><h2>DESCRIPTION</h2>
<p><b>driverless</b> generates PPD files for printers which are designed for driverless IPP printing (currently IPP Everywhere, AirPrint, Mopria, and Wi-Fi-Direct printers, network printers and also IPP-over-USB printers with the help of <a href="/docs/linux/man/8-ippusbxd/">ippusbxd</a>(8)) by polling capability information from the printers via IPP. it can be either called for listing suitable printers in the network and for actually generating the PPD. It can also be called by CUPS when CUPS is listing available PPDs/drivers or creating print queues, making the setup of driverless printers with printer setup tools transparently working.</p>
<p>driverless is placed in /usr/lib/cups/driver/ for listing available driverless-capable printers and generating PPDs for them. It should also be put in /usr/lib/cups/backend/ (preferably by a symbolic link) to list IPP device URIs for suitable printers. Printer setup tools like system-config-printer, the CUPS web interface at http://localhost:631/, and CUPS' command line utilities can use driverless with CUPS to list available driverless-capable printers, determine their IPP device URIs and generate PPDs for them. The printers will be automatically and correctly set up for driverless printing. Note that driverless printing requires IPP communication with the printer.</p>
<p>A second symbolic link to /usr/lib/cups/driver/driverless from /usr/bin/ allows driverless to be called directly by a user.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b><b>-h</b>, <b>--help</b>, <b>--version</b></b></dt> 
<dd>Show help page, including version number.</dd> 
<dt><b><b>-v</b>, <b>-d</b>, <b>--debug</b></b></dt> 
<dd>Debug mode, verbose logging to stderr.</dd> 
<dt><b><b>list</b></b></dt> 
<dd>List the driver URIs and metadata for all available IPP/IPPS printers suitable for driverless PPD file generation (to be used by CUPS).</dd> 
<dt><b><b>_ipps._tcp</b></b></dt> 
<dd>Check for only IPPS printers supporting driverless printing .</dd> 
<dt><b><b>_ipp._tcp</b></b></dt> 
<dd>Check for only IPP printers supporting driverless printing .</dd> 
<dt><b><b>--std-ipp-uris</b></b></dt> 
<dd>Show URIS in standard form</dd> 
<dt><b><b>cat</b> <i>driver URI</i></b></dt> 
<dd>Generate the PPD file for the supplied <i>driver URI</i> from the output of &quot;list&quot; (to be used by CUPS).</dd> 
<dt><b><i>IPP printer URI</i><b></b></b></dt> 
<dd>Generate the PPD file for the supplied <i>IPP printer URI</i> (suitable URIs are listed when calling driverless without options).</dd>
</dl>
<p>When called without options, the IPP printer URIs of all available driverless-capable IPP printers will be listed.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-cups-browsed/">cups-browsed</a></b>(8), <b><a href="/docs/linux/man/1-ippfind/">ippfind</a></b>(1), <b><a href="/docs/linux/man/8-ippusbxd/">ippusbxd</a></b>(8)</p> <h2>AUTHOR</h2>
<p>The authors of <b>driverless</b> are listed in /usr/share/doc/<b>cups-filters</b>/AUTHORS.</p>
