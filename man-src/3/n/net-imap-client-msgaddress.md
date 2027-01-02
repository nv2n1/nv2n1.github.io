---
title: "Net::IMAP::Client::MsgAddress(3)"
name: "net-imap-client-msgaddress"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-imap-client-msgaddress/"
description: "Net::IMAP::Client::MsgAddress – email address object"
---

<p>Net::IMAP::Client::MsgAddress – email address object</p> <h2>DESCRIPTION</h2>
<p>Represents one email address as returned in an ENVELOPE part of the FETCH command.</p>
<p>When used in string context, this object magically translates to &quot;Full Name &lt;email@address.com&gt;&quot;.</p> <h2>METHODS</h2> <h3>&quot;new&quot; # constructor</h3>
<p>Creates a new object from the given array.</p>
<dl> 
<dt>name</dt> 
<dd>Returns the full name, if any</dd> 
<dt>at_domain_list</dt> 
<dd>Returns the &quot;at_domain_list&quot; part (WTF is that?)</dd> 
<dt>mailbox</dt> 
<dd>Returns the mailbox name (i.e. the 'email' part in the example above).</dd> 
<dt>host</dt> 
<dd>Returns the host name (i.e. the 'address.com' part).</dd> 
<dt>email</dt> 
<dd>Returns the full email address: &quot;$self-&quot;{mailbox} . '@' . $self-&gt;{host}&gt;.</dd> 
<dt>as_string</dt> 
<dd>Used by stringification. It returns the full name and email address as in &quot;Full Name &lt;email@address.com&gt;&quot;.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Net::IMAP::Client, Net::IMAP::Client::MsgSummary</p> <h2>AUTHOR</h2>
<p>Mihai Bazon, &lt;mihai.bazon@gmail.com&gt; <br/> http://www.dynarchlib.com/ <br/> http://www.bazon.net/mishoo/</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) Mihai Bazon 2008. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENCE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>
