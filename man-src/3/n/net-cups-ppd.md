---
title: "Net::CUPS::PPD(3)"
name: "net-cups-ppd"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-cups-ppd/"
description: "Net::CUPS::PPD – PostScript Printer Definition Object"
---

<p>Net::CUPS::PPD – PostScript Printer Definition Object</p> <h2>SYNOPSIS</h2>
<pre><code>  use Net::CUPS;
  use Net::CUPS::PPD;
  my $ppd = $cups-&gt;getPPD( "lj4200dn" );</code></pre><h2>DESCRIPTION</h2>
<p>Net::CUPS is an object oriented interface to the Common Unix Printing System.</p>
<p>Net::CUPS::PPD is an abstraction of methods to deal with PostSript Printer Definition files.</p> <h2>METHODS</h2>
<dl> 
<dt><b>getFirstOption</b></dt> 
<dd>my $option = $ppd-&gt;<b>getFirstOption()</b>;</dd> 
<dt><b>getNextOption</b></dt> 
<dd>my $option = $ppd-&gt;<b>getNextOption()</b>;</dd> 
<dt><b>getOption</b></dt> 
<dd>my $option = $ppd-&gt;getOption( $keyword );</dd> 
<dt><b>getPageLength</b></dt> 
<dd>my $length = $ppd-&gt;<b>getPageLength()</b>;</dd> 
<dt><b>getPageSize</b></dt> 
<dd>my %size = $ppd-&gt;<b>getPageSize()</b>;</dd> 
<dt><b>getPageWidth</b></dt> 
<dd>my $width = $ppd-&gt;<b>getPageWidth()</b>;</dd> 
<dt><b>isMarked</b></dt> 
<dd>my $result = $ppd-&gt;isMarked( $option, $choice );</dd> 
<dt><b>markDefaults</b></dt> 
<dd>$ppd-&gt;<b>markDefaults()</b>;</dd> 
<dt><b>markOption</b></dt> 
<dd>$ppd-&gt;markOption( $option, $choice );</dd>
</dl> <h2>SEE ALSO</h2>
<p>Net::CUPS, Net::CUPS::Destination, Net::CUPS::IPP</p> <h2>SUPPORT</h2>
<p>Net::CUPS is currently maintained by Stefan Seifert &lt;NINE@cpan.org&gt;. The Github repository for this project is at &lt;https://github.com/niner/perl-Net-CUPS&gt;. Pull requests are welcome.</p> <h2>AUTHOR</h2>
<p>Dracken Technology, Inc. (http://www.dracken.com/)</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2003-2005 David Hageman</p>
<p>Copyright (c) 2006-2009 Dracken Technology, Inc.</p>
<p>All rights reserved.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.8 or, at your option, any later version of Perl 5 you may have available.</p>
<p>CUPS, the Common UNIX Printing System, the CUPS logo, and ESP Print Pro are the trademark property of Easy Software Products.</p>
