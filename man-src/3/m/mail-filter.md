---
title: "Mail::Filter(3)"
name: "mail-filter"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-filter/"
description: "Mail::Filter – filter mail through multiple subroutines"
---

<p>Mail::Filter – filter mail through multiple subroutines</p> <h2>SYNOPSIS</h2>
<pre><code> use Mail::Filter;
    
 my $filter = Mail::Filter-&gt;new( \&amp;filter1, \&amp;filter2 );
    
 my $mail   = Mail::Internet-&gt;new( [&lt;&gt;] );
 my $mail   = $filter-&gt;filter($mail);
 my $folder = Mail::Folder-&gt;new( .... );
 my $filter-&gt;filter($folder);</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Mail::Filter&quot; provides an interface to filtering Email through multiple subroutines.</p>
<p>&quot;Mail::Filter&quot; filters mail by calling each filter subroutine in turn. Each filter subroutine is called with two arguments, the first is the filter object and the second is the mail or folder object being filtered.</p>
<p>The result from each filter sub is passed to the next filter as the mail object. If a filter subroutine returns undef, then &quot;Mail::Filter&quot; will abort and return immediately.</p>
<p>The function returns the result from the last subroutine to operate on the mail object.</p> <h2>METHODS</h2> <h3>Constructors</h3>
<dl> 
<dt>Mail::Filter-&gt;<b>new</b>(@filters)</dt> 
<dd>Create a new &quot;Mail::Filter&quot; object with the given filter subroutines. Each filter may be either a code reference or the name of a method to call on the &lt;Mail::Filter&gt; object.</dd>
</dl> <h3>Accessors</h3>
<dl> 
<dt>$obj-&gt;<b>add</b>(@filters)</dt> 
<dd>Add the given @filters to the end of the filter list.</dd>
</dl> <h3>Processing</h3>
<dl> 
<dt>$obj-&gt;<b>filter</b>($mail|$folder)</dt> 
<dd>If the first argument is a Mail::Internet object, then this object will be passed through the filter list. If the first argument is a Mail::Folder object, then each message in turn will be passed through the filter list.</dd> 
<dt>$obj-&gt;<b>folder</b>()</dt> 
<dd>While the <b>filter()</b> method is called with a Mail::Folder object, these filter subroutines can call this method to obtain the folder object that is being processed.</dd> 
<dt>$obj-&gt;<b>msgnum</b>()</dt> 
<dd>If the <b>filter()</b> method is called with a Mail::Folder object, then the filter subroutines may call this method to obtain the message number of the message that is being processed.</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of the MailTools distribution, <i>http://perl.overmeer.net/mailtools/</i>.</p> <h2>AUTHORS</h2>
<p>The MailTools bundle was developed by Graham Barr. Later, Mark Overmeer took over maintenance without commitment to further development.</p>
<p>Mail::Cap by Gisle Aas &lt;aas@oslonett.no&gt;. Mail::Field::AddrList by Peter Orbaek &lt;poe@cit.dk&gt;. Mail::Mailer and Mail::Send by Tim Bunce &lt;Tim.Bunce@ig.co.uk&gt;. For other contributors see ChangeLog.</p> <h2>LICENSE</h2>
<p>Copyrights 1995-2000 Graham Barr &lt;gbarr@pobox.com&gt; and 2001-2024 Mark Overmeer &lt;perl@overmeer.net&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See <i>http://www.perl.com/perl/misc/Artistic.html</i></p>
