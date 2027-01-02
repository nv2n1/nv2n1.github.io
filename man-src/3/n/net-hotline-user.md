---
title: "Net::Hotline::User(3)"
name: "net-hotline-user"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-hotline-user/"
description: "Net::Hotline::User – User object used internally by Net::Hotline::Client"
---

<p>Net::Hotline::User – User object used internally by Net::Hotline::Client</p> <h2>SYNOPSIS</h2>
<pre><code>    use Net::Hotline::User;
    $user = new Net::Hotline::User;
    $user-&gt;nick("joe blow");
    $user-&gt;icon(128);
    print "Nick: ", $user-&gt;nick(), "\n";
    ...</code></pre><h2>DESCRIPTION</h2>
<p>Net::Hotline::User is a simple class for storing and retrieving user information, You should never have to create your own Net::Hotline::User objects when using Net::Hotline::Client. Getting and setting attributes is all that should be necessary.</p> <h2>CONSTRUCTION</h2>
<dl> 
<dt>new SOCKET, NICK, LOGIN, ICON, COLOR</dt> 
<dd>With no arguments, creates a new Net::Hotline::User object with all attributes set to undef. The other option is to supply exactly 5 arguments as listed above.</dd>
</dl> <h2>METHODS</h2>
<p>All the Net::Hotline::User methods are simple attribute get/set routines. If given an argument, they set an attribute. In all cases, they return the current value of the attribute.</p>
<dl> 
<dt>color NUMBER</dt> 
<dd>The color of the user in the userlist. Values are numbers from 0 to 3. The hash HTLC_COLORS defined in Net::Hotline::Constants contains number to name color mappings (i.e. $HTLC_COLORS{2} is &quot;red&quot;). Example:  <pre>        use Net::Hotline::Constants qw(HTLC_COLORS);
        ...
        print $user-&gt;nick(), &quot; is &quot;, $HTLC_COLORS{$user-&gt;color()}, &quot;\n&quot;;
    </pre> </dd> 
<dt>icon NUMBER</dt> 
<dd>The user's icon number. Negative values are accepted.</dd> 
<dt>info TEXT</dt> 
<dd>User information as a block of &quot;pretty-formatted&quot; text.</dd> 
<dt>login TEXT</dt> 
<dd>The user's login name.</dd> 
<dt>nick TEXT</dt> 
<dd>The user's nickname in the userlist.</dd> 
<dt>socket NUMBER</dt> 
<dd>The user's unique socket number. User's are assigned a socket number whenthey connect to a Hotline server.</dd>
</dl> <h2>AUTHOR</h2>
<p>John C. Siracusa (siracusa@mindspring.com)</p> <h2>COPYRIGHT</h2>
<p>Copyright(c) 1999 by John Siracusa. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
