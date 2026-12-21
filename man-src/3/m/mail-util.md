---
title: "Mail::Util(3)"
name: "mail-util"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-util/"
description: "Mail::Util – mail utility functions"
---

<p>Mail::Util – mail utility functions</p> <h2>INHERITANCE</h2>
<pre> Mail::Util
   is an Exporter
</pre> <h2>SYNOPSIS</h2>
<pre><code>  use Mail::Util qw( ... );</code></pre><h2>DESCRIPTION</h2>
<p>This package provides several mail related utility functions. Any function required must by explicitly listed on the use line to be exported into the calling package.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt><b>mailaddress</b>( [$address] )</dt> 
<dd>Return a guess at the current users mail address. The user can force the return value by setting the MAILADDRESS environment variable. [2.10] You may set the $address via the parameter. <p>WARNING: When not supplied via the environment variable, &lt;mailaddress&gt; looks at various configuration files and other environmental data. Although this seems to be smart behavior, this is not predictable enough (IMHO) to be used. Please set the MAILADDRESS explicitly, and do not trust on the &quot;automatic detection&quot;, even when that produces a correct address (on the moment)</p> <p>example:</p>  <pre> # in your main script
 $ENV{MAILADDRESS} = 'me@example.com';
 # everywhere else
 use Mail::Util 'mailaddress';
 print mailaddress;
 # since v2.10
 mailaddress &quot;me@example.com&quot;;
    </pre> </dd> 
<dt><b>maildomain</b>()</dt> 
<dd>Attempt to determine the current user mail domain string via the following methods</dd>
</dl> <ul> <li>Look for the MAILDOMAIN environment variable, which can be set from outside the program. This is by far the best way to configure the domain.</li> <li>Look for a sendmail.cf file and extract DH parameter</li> <li>Look for a smail config file and usr the first host defined in hostname(s)</li> <li>Try an SMTP connect (if Net::SMTP exists) first to mailhost then localhost</li> <li>Use value from Net::Domain::domainname (if Net::Domain exists)</li>
</ul> <p>WARNING: On modern machines, there is only one good way to provide information to this method: the first; always explicitly configure the MAILDOMAIN.</p>
<p>example:</p>

<pre> # in your main script
 $ENV{MAILDOMAIN} = 'example.com';
 # everywhere else
 use Mail::Util 'maildomain';
 print maildomain;
</pre> <dl> 
<dt><b>read_mbox</b>($file)</dt> 
<dd>Read $file, a binmail mailbox file, and return a list of references. Each reference is a reference to an array containing one message. <p>WARNING: This method does not quote lines which accidentally also start with the message separator &quot;From&quot;, so this implementation can be considered broken. See Mail::Box::Mbox</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of the MailTools distribution, <i>http://perl.overmeer.net/mailtools/</i>.</p> <h2>AUTHORS</h2>
<p>The MailTools bundle was developed by Graham Barr. Later, Mark Overmeer took over maintenance without commitment to further development.</p>
<p>Mail::Cap by Gisle Aas &lt;aas@oslonett.no&gt;. Mail::Field::AddrList by Peter Orbaek &lt;poe@cit.dk&gt;. Mail::Mailer and Mail::Send by Tim Bunce &lt;Tim.Bunce@ig.co.uk&gt;. For other contributors see ChangeLog.</p> <h2>LICENSE</h2>
<p>Copyrights 1995-2000 Graham Barr &lt;gbarr@pobox.com&gt; and 2001-2024 Mark Overmeer &lt;perl@overmeer.net&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See <i>http://www.perl.com/perl/misc/Artistic.html</i></p>
