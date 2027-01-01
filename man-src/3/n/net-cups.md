---
title: "Net::CUPS(3)"
name: "net-cups"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-cups/"
description: "Net::CUPS – Common Unix Printing System Interface"
---

<p>Net::CUPS – Common Unix Printing System Interface</p> <h2>SYNOPSIS</h2>
<pre><code>  use Net::CUPS;
  my $cups = Net::CUPS-&gt;new();
  my $printer = $cups-&gt;getDestination( "lj4200dn" );</code></pre><h2>DESCRIPTION</h2>
<p>Net::CUPS is an object oriented interface to the Common Unix Printing System.</p> <h2>METHODS</h2>
<dl> 
<dt><b>getDestination</b></dt> 
<dd>my $printer = $cups-&gt;getDestination( $printer_name ); <p>This method takes the name of the printer to acquire. If the printer does not exist it will return nothing.</p> </dd> 
<dt><b>getDestinations</b></dt> 
<dd>my @printers = $cups-&gt;<b>getDestinations()</b>; <p>This method will return an array of destinations currently configured on the cups server.</p> </dd> 
<dt><b>getPassword</b></dt> 
<dd>my $password = $cups-&gt;getPassword( $prompt ); <p>Method to retrieve the password from the user via the password callback.</p> </dd> 
<dt><b>getPPD</b></dt> 
<dd>my $ppd = $cups-&gt;getPPD( $name ); <p>Returns a Net::CUPS::PPD object for the default printer or for the specified printer or class.</p> </dd> 
<dt><b>getPPDMakes</b></dt> 
<dd>my $makes = $cups-&gt;<b>getPPDMakes()</b>; <p>Returns an arrary of scalers holding the names of all the makers (e.g. HP or Lexmark) of PPD files installed on the CUPS server</p> </dd> 
<dt><b>getAllPPDs</b></dt> 
<dd>my $ppds = $cups-&gt;<b>getAllPPDs()</b>; <p>Returns an array of scalers with the maker and model of all the PPDs installed on the CUPS server</p> </dd> 
<dt><b>getPPDFileName</b></dt> 
<dd>$cups-&gt;getPPDFileName($ppd_name_and_make); <p>Returns the file name of the PPD specified by the name and make as found in the array returned by getAllPPDs. The file name is used by addDestination and is relative to where the CUPS server is instructed to look (e.g /usr/share/ppd).</p> </dd> 
<dt><b>getServer</b></dt> 
<dd>my $server_name = $cups-&gt;<b>getServer()</b>; <p>A method to return either the hostname or the IP address of the active print server.</p> </dd> 
<dt><b>getUsername</b></dt> 
<dd>my $username = $cups-&gt;<b>getUsername()</b>; <p>This method will return the current username associated with the CUPS transaction.</p> </dd> 
<dt><b>requestData</b></dt> 
<dd>my $result = $cups-&gt;requestData( $request, $resource, $filename ); <p>Send an IPP request to the server. This function is based off the C CUPS function cupsDoRequest and cupsDoRequestFile. The $filename is optional.</p> </dd> 
<dt><b>setPasswordCB</b></dt> 
<dd>$cups-&gt;setPasswordCB( $function ) <p>Method to set the callback function to be used by getPassword.</p> </dd> 
<dt><b>setServer</b></dt> 
<dd>$cups-&gt;setServer( $server_ip ); <p>This method will change the current cups server to another hosts.</p> </dd> 
<dt><b>setUsername</b></dt> 
<dd>$cups-&gt;setUsername( $username ); <p>A method to change the username associated with CUPS interaction.</p> </dd> 
<dt><b>deleteDestination</b></dt> 
<dd>$cups-&gt;deleteDestination( $destination_name ); <p>A method to delete an existing destination</p> </dd> 
<dt><b>addDestination</b></dt> 
<dd>$cups-&gt;addDestination( $name, $location, $printer_info, $ppd_name, $device_uri) A method to create a new destination. The $ppd_name variable should be the one returned for that printer by the getPPDFileName method. It will be relative to where the CUPS server is configured to look for PPD files (e.g. /usr/share/ppd).</dd>
</dl> <h2>SEE ALSO</h2>
<p>Net::CUPS::Destination, Net::CUPS::PPD, Net::CUPS::IPP</p> <h2>SUPPORT</h2>
<p>Net::CUPS is currently maintained by Stefan Seifert &lt;NINE@cpan.org&gt;. The Github repository for this project is at &lt;https://github.com/niner/perl-Net-CUPS&gt;. Pull requests are welcome.</p> <h2>AUTHOR</h2>
<p>Dracken Technology, Inc. (http://www.dracken.com/)</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Aike Reyer &lt;aike@users.sourceforge.net&gt; supplied the password handling code.</p>
<p>Mark Gannon &lt;mark@truenorth.nu&gt; supplied the code for PPD acquisition, destination creation and destination deletion.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2003-2005 David Hageman</p>
<p>Copyright (c) 2006-2009 Dracken Technology, Inc.</p>
<p>All rights reserved.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.8 or, at your option, any later version of Perl 5 you may have available.</p>
<p>CUPS, the Common UNIX Printing System, the CUPS logo, and ESP Print Pro are the trademark property of Easy Software Products.</p>
