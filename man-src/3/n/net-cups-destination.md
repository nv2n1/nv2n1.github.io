---
title: "Net::CUPS::Destination(3)"
name: "net-cups-destination"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-cups-destination/"
description: "Net::CUPS::Destination – CUPS Destination Object"
---

<p>Net::CUPS::Destination – CUPS Destination Object</p> <h2>SYNOPSIS</h2>
<pre><code>  use Net::CUPS::Destination;
  my $printer = $cups-&gt;getDestination( "lj4200dn" );
  my $name = $printer-&gt;getName();
  my @options = $printer-&gt;getOptions();
  my $jobid = $printer-&gt;printFile( $filename, $title );</code></pre><h2>DESCRIPTION</h2>
<p>Net::CUPS is an object oriented interface to the Common Unix Printing System.</p>
<p>Net::CUPS::Destination is an abstraction of the concept of a destination in CUPS. Destinations will most likely be a printer, but it can be any type of target in which a file is sent for processing.</p> <h2>METHODS</h2>
<dl> 
<dt><b>addOption</b></dt> 
<dd>$dest-&gt;addOption( $name, $value ); <p>Method to add another option name/value pair to the destination.</p> </dd> 
<dt><b>cancelJob</b></dt> 
<dd>my $dest-&gt;cancelJob( $jobid ); <p>Method to chancel a job sent to this destination.</p> </dd> 
<dt><b>getDescription</b></dt> 
<dd>my $description = $dest-&gt;<b>getDescription()</b>; <p>Provides the description string associated with this printer.</p> </dd> 
<dt><b>getError</b></dt> 
<dd>my $error = $dest-&gt;<b>getError()</b>; <p>Utility method for returning the last error that occurred.</p> </dd> 
<dt><b>getName</b></dt> 
<dd>my $name = $dest-&gt;<b>getName()</b>; <p>Method to return the name of the destination.</p> </dd> 
<dt><b>getJob</b></dt> 
<dd>my $job = $dest-&gt;getJob( $jobid ) <p>Method to get a specific job as a hash of attributes.</p> </dd> 
<dt><b>getJobs</b></dt> 
<dd>my @jobs = $dest-&gt;getJobs( $whose, $scope ); <p>This method will return an array of job identifiers. $whose is 0 for all users and 1 is just for the selected user. $scope is -1 for all jobs, 0 for active jobs and 1 for completed jobs.</p> </dd> 
<dt><b>getLocation</b></dt> 
<dd>Returns the location string for this destination.</dd> 
<dt><b>getOptionValue</b></dt> 
<dd>my $value = $dest-&gt;getOptionValue( $name ); <p>This utility method will return the value of the selected option.</p> </dd> 
<dt><b>getOptions</b></dt> 
<dd>my @options = $dest-&gt;<b>getOptions()</b>; <p>This method will return an array of the options currently set on the destination.</p> </dd> 
<dt><b>printFile</b></dt> 
<dd>my $jobid = $dest-&gt;printFile( $filename, $title ); <p>I know this is the method that you have been looking for. This is what you will use to send a file to handled by the destination. You must provide the name of the file and a title for the job.</p> </dd> 
<dt><b>getUri</b></dt> 
<dd>my $uri = $dest-&gt;<b>getUri()</b>; <p>This function returns the device URI of a destination. For example, a network printer might appear as socket://192.168.1.1</p> </dd> 
<dt><b>getState</b></dt> 
<dd>my $state = $dest-&gt;<b>getState()</b>; <p>This function returns the state of a destination. The value is an enumeration type with 3 meaning 'idle', 4 'processing' and 5 'stopped'.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Net::CUPS, Net::CUPS::PPD, Net::CUPS::IPP</p> <h2>SUPPORT</h2>
<p>Net::CUPS is currently maintained by Stefan Seifert &lt;NINE@cpan.org&gt;. The Github repository for this project is at &lt;https://github.com/niner/perl-Net-CUPS&gt;. Pull requests are welcome.</p> <h2>AUTHOR</h2>
<p>Dracken Technology, Inc. (http://www.dracken.com/)</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2003-2005 David Hageman</p>
<p>Copyright (c) 2006-2009 Dracken Technology, Inc.</p>
<p>All rights reserved.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.8 or, at your option, any later version of Perl 5 you may have available.</p>
<p>CUPS, the Common UNIX Printing System, the CUPS logo, and ESP Print Pro are the trademark property of Easy Software Products.</p>
