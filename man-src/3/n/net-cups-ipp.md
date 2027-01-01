---
title: "Net::CUPS::IPP(3)"
name: "net-cups-ipp"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-cups-ipp/"
description: "Net::CUPS::IPP – Internet Printing Protocol Object"
---

<p>Net::CUPS::IPP – Internet Printing Protocol Object</p> <h2>SYNOPSIS</h2>
<pre><code>  use Net::CUPS::IPP;
  my $ipp = Net::CUPS::IPP-&gt;new( IPP_GET_JOB_ATTRIBUTE );
  my $size = $ipp-&gt;getSize();
  $ipp-&gt;addString( $group, $type, $name, $charset, $value );</code></pre><h2>DESCRIPTION</h2>
<p>Net::CUPS is an object oriented interface to the Common Unix Printing System.</p>
<p>Net::CUPS::IPP is an abstraction of the IPP implementation in CUPS.</p> <h2>METHODS</h2>
<dl> 
<dt><b>addString</b></dt> 
<dd>$ipp-&gt;addString( $group, $type, $name, $charset, $value ); <p>Implementation of the CUPS C function &quot;ippAddString&quot;. Please refer the IPP documentation for its usage.</p> </dd> 
<dt><b>getAttributes</b></dt> 
<dd>my @attributes = $ipp-&gt;<b>getAttributes()</b>; <p>This method will return an array of all the attributes in an IPP request.</p> </dd> 
<dt><b>getAttributeValue</b></dt> 
<dd>my $value = $ipp-&gt;getAttributeValue( $name ); <p>Method to return the associated value with method.</p> </dd> 
<dt><b>getSize</b></dt> 
<dd>my $size = $ipp-&gt;<b>getSize()</b>; <p>Utility to function to acquire the size of the IPP request. This is mainly useful for debugging.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Net::CUPS, Net::CUPS::PPD, Net::CUPS::Destination</p> <h2>SUPPORT</h2>
<p>Net::CUPS is currently maintained by Stefan Seifert &lt;NINE@cpan.org&gt;. The Github repository for this project is at &lt;https://github.com/niner/perl-Net-CUPS&gt;. Pull requests are welcome.</p> <h2>AUTHOR</h2>
<p>Dracken Technology, Inc. (http://www.dracken.com/)</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2003-2005 David Hageman</p>
<p>Copyright (c) 2006-2009 Dracken Technology, Inc.</p>
<p>All rights reserved.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.8 or, at your option, any later version of Perl 5 you may have available.</p>
<p>CUPS, the Common UNIX Printing System, the CUPS logo, and ESP Print Pro are the trademark property of Easy Software Products.</p>
