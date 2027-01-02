---
title: "Net::NIS(3)"
name: "net-nis"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-nis/"
description: "Net::NIS – Interface to Sun's Network Information Service"
---

<p>Net::NIS – Interface to Sun's Network Information Service</p> <h2>SYNOPSIS</h2>
<pre><code>  use Net::NIS;
  tie %hash, 'Net::NIS', $mapname [, $domainname];
  $value = $hash{$key};</code></pre><p>or</p><pre><code>  ($status, $value) = Net::NIS::yp_match
                          (Net::NIS::yp_get_default_domain(),
                          $mapname, $key);</code></pre><h2>DESCRIPTION</h2>
<p>The Net::NIS interface comes in three parts:</p>
<dl> 
<dt>1. raw</dt> 
<dd>The first part is the raw implementation of the NIS API.</dd> 
<dt>2. OO</dt> 
<dd>The second is the object interface, described in Net::NIS::Table.</dd> 
<dt>3. Tie</dt> 
<dd>The third is a new 'Tied' interface, allowing simple access to NIS maps using Perl hashes.</dd>
</dl>
<p>This document describes the NIS API implementation and the 'Tied' mechanism.</p> <h3>Tied Implementation</h3>
<p>NIS maps are simple key/value pairs, perfectly suited for Perl hashes. <b>Net::NIS</b> allows any given NIS map to be treated as a hash (read-only). Usage is:</p>

<pre>    tie %hash, 'Net::NIS', $mapname [, $domainname];
</pre>
<p><i>$mapname</i><i></i> must be specified, and be a valid map in the given domain. If the file <i>/var/yp/nicknames</i> exists, it is used to obtain a list of acceptable shortcut names, such as &quot;aliases&quot; for &quot;mail.aliases&quot;. Otherwise, a hardcoded set of the &quot;usual suspects&quot; is consulted.</p>
<p>If <i>$domainname</i><i></i> is not given, the &quot;yp_get_default_domain&quot; function is used to determine the current NIS domain. This is usually the same as will be displayed by the &quot;domainname&quot; command.</p>
<p>If <b>Net::NIS</b> cannot tie to a given <i>map</i>, it returns &quot;undef&quot;, with an appropriate error value in the variable <b>$yperr</b><b></b>. See &quot;ERRORS&quot;.</p>
<p>To look up an entry in a YP map, simply use the entry name as a key in the tied hash. <b>Net::NIS</b> returns a string if the key exists in the map, or &quot;undef&quot; if it is not found. For any errors other than YPERR_KEY, <b>Net::NIS</b> raises a fatal exception through &quot;croak&quot;.</p>
<p><b>Example</b></p>

<pre>  tie %alias, 'Net::NIS', 'mail.aliases'
    or die &quot;Cannot tie to mail.aliases YP map: $yperr\n&quot;;
  print &quot;postmaster is &quot;, $alias{postmaster} || &quot;&lt;unknown&gt;&quot;, &quot;\n&quot;;
</pre>
<p>As a special case, the magic map <b>__YPMASTER</b> can be used as an equivalent to 'ypwhich -m':</p>

<pre>  tie %ypmaster, 'Net::NIS', '__YPMASTER' or die ...;
  printf &quot;ypmaster(passwd) = %s\n&quot;, $ypmaster{'passwd.byname'};
  print  $_, &quot;\n&quot;    for sort keys %ypmaster;   # Only works on Linux!
</pre>
<p>Note that <b>keys()</b> only works on Linux, because Linux includes a helpful <b>yp_maplist()</b> function. On Linux, you can get a list of existing YP maps. On other OSes, you can't -- but given the name of an existing map, $ypmaster{$map} will work as expected.</p> <h3>NIS API Implementation</h3>
<p>The NIS package implements all functions described in the <b>ypclnt</b>(3N) manual page.</p>
<p>The following commands have been implemented:</p>
<dl> 
<dt>yp_bind($domain)</dt> 
<dd>Bind the process to a NIS server for the domain $domain. This function is rarely needed. See <b>yp_bind</b>(3N).</dd> 
<dt>yp_unbind($domain)</dt> 
<dd>Unbind the process from the specified $domain. This function is also rarely required. See <b>yp_unbind</b>(3N).</dd> 
<dt>$domain = <b>yp_get_default_domain()</b></dt> 
<dd>Return the host's local domain. (The same as the domainname program). See <b>yp_get_default_domain</b>(3N).</dd> 
<dt>($status, $value) = yp_match($domain, $map, $key)</dt> 
<dd>Return the $value for the given $key in the $map for the domain $domain. The $key must be an exact match for an item in the map (<i>i.e.</i> yp_match does no partial matching. The $value is only valid if $status is equal to YPERR_SUCCESS. <p>If called in scalar context, yp_match returns only $value, and it is up to the user to check $yperr.</p> </dd> 
<dt>($status, $key, $value) = yp_first($domain, $map)</dt> 
<dd>Return the first key-value pair from $map in $domain. As the NIS maps are stored in a DBM table, the order of the returned values is not obvious.</dd> 
<dt>($status, $key, $value) = yp_next($domain, $map, $key)</dt> 
<dd>Return the next key-value pair from $map in $domain. The $key must be provided from the previous yp_first or yp_next. The yp_first/yp_next method is not recommended, as under some circumstances, entries can be skipped or returned twice. yp_all is a better interface to use.</dd> 
<dt>($status, \%values) = yp_all($domain, $map)</dt> 
<dd>The yp_all call returns an entire map in the %values associative array.</dd> 
<dt>($status, $order) = yp_order($domain, $map)</dt> 
<dd>This function returns the order number for $domain. Whatever that is. It mustn't be very important, since it's not implemented on NIS+ servers running in &quot;YP-compatibility mode&quot;. I put it in for completeness.</dd> 
<dt>($status, $name) = yp_master($domain, $map)</dt> 
<dd>Returns the machine name of the master server for a map.</dd> 
<dt>$error = yperr_string($status) <b>[DEPRECATED, use </b><b>$yperr</b><b>]</b></dt> 
<dd>Returns a string representation of the error code passed in $status.</dd> 
<dt>$status = ypprot_err($code) <b>[DEPRECATED]</b></dt> 
<dd>Translates a NIS name service protocol error code to a ypclnt layer error code. Only used for the C version of yp_all, and it is only implemented here for completeness.</dd>
</dl> <h2>EXPORT</h2>
<p>The magic variable <b>$yperr</b><b></b> is exported by default (see &quot;ERRORS&quot;).</p> <h3>Exportable constants</h3>
<p>The following error status constants can be imported individually, or by using the ':all' symbol:</p>

<pre>    YPERR_SUCCESS       There is no error
    YPERR_BADARGS       Args to function are bad
    YPERR_RPC           RPC failure
    YPERR_DOMAIN        Can't bind to a server with this domain
    YPERR_MAP           No such map in server's domain
    YPERR_KEY           No such key in map
    YPERR_YPERR         Internal yp server or client error
    YPERR_RESRC         Local resource allocation failure
    YPERR_NOMORE        No more records in map database
    YPERR_PMAP          Can't communicate with portmapper
    YPERR_YPBIND        Can't communicate with ypbind
    YPERR_YPSERV        Can't communicate with ypserv
    YPERR_NODOM         Local domain name not set
    YPERR_BADDB         yp data base is bad
    YPERR_VERS          YP version mismatch
    YPERR_ACCESS        Access violation
    YPERR_BUSY          Database is busy
</pre> <h2>ERRORS</h2>
<p>Instead of having 'tie' succeed and the first access fail, <b>TIEHASH()</b> (the function executed when performing a <b>tie</b>) performs some sanity checks: it ensures the validity of the domain and map names. On failure, 'tie' returns &quot;undef&quot;, with an appropriate error value in <b>$yperr</b><b></b> :</p>

<pre>    tie %myhash, 'Net::NIS', 'foo-bar'
      or die &quot;Unable to access foo-bar map: $yperr\n&quot;
</pre>
<p>Note that the <b>$yperr</b><b></b> variable is magic, like Perl's <b>$!</b>. If accessed in a string context, it returns a human-friendly string obtained from the &quot;yperr_string&quot; library function. In a numeric context, <b></b><b>$yperr</b><b></b> returns the numeric status code returned from the last YP function. This can be compared against the error constants above, if you so desire.</p> <h3>Other Errors</h3>
<pre>    Your vendor has not defined Net::NIS macro YPERR_xxxx
</pre>
<p>This indicates that one of the standard YPERR_xxx constants is not defined in your host's &lt;rpcsct/ypclnt.h&gt; file. You might see this during make test on an old system, perhaps.</p>

<pre>    Unable to find 'KEY' in 'MAP'.  Reason: ...
</pre>
<p>If an attempt to access a tied variable fails for any reason other than 'no such key in map', <b>FETCH()</b> raises this fatal exception. It probably indicates that YP has gone down, or there is some other fatal error. This can be caught with eval{}, but I'm not sure what you can do about it...</p> <h2>AUTHOR</h2>
<p>Copyright (c) 1995, 2002 Rik Harris (<b>rik.harris@fulcrum.com.au</b>), 2002-2014 Ed Santiago. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>Net::NIS is currently maintained by Ed Santiago &lt;esm@cpan.org&gt;.</p>
<p>The Network Information Service (NIS) was formerly known as Sun Yellow Pages (YP). The functionality of the two remains the same; only the name has changed. The name Yellow Pages is a registered trademark in the United Kingdom of British Telecommunications plc, and may not be used without permission.</p>
