---
title: "Net::hostent(3)"
name: "net-hostent"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-hostent/"
description: "Net::hostent – by-name interface to Perl's built-in gethost*() functions"
---

<p>Net::hostent – by-name interface to Perl's built-in gethost*() functions</p> <h2>SYNOPSIS</h2>
<pre><code> use Net::hostent;</code></pre><h2>DESCRIPTION</h2>
<p>This module's default exports override the core <b>gethostbyname()</b> and <b>gethostbyaddr()</b> functions, replacing them with versions that return &quot;Net::hostent&quot; objects. This object has methods that return the similarly named structure field name from the C's hostent structure from <i>netdb.h</i>; namely name, aliases, addrtype, length, and addr_list. The aliases and addr_list methods return array reference, the rest scalars. The addr method is equivalent to the zeroth element in the addr_list array reference.</p>
<p>You may also import all the structure fields directly into your namespace as regular variables using the :FIELDS import tag. (Note that this still overrides your core functions.) Access these fields as variables named with a preceding &quot;h_&quot;. Thus, &quot;$host_obj-&gt;name()&quot; corresponds to $h_name if you import the fields. Array references are available as regular array variables, so for example &quot;@{ $host_obj-&gt;aliases() }&quot; would be simply @h_aliases.</p>
<p>The <b>gethost()</b> function is a simple front-end that forwards a numeric argument to <b>gethostbyaddr()</b> by way of Socket::inet_aton, and the rest to <b>gethostbyname()</b>.</p>
<p>To access this functionality without the core overrides, pass the &quot;use&quot; an empty import list, and then access function functions with their full qualified names. On the other hand, the built-ins are still available via the &quot;CORE::&quot; pseudo-package.</p> <h2>EXAMPLES</h2>
<pre> use Net::hostent;
 use Socket;
 @ARGV = ('netscape.com') unless @ARGV;
 for $host ( @ARGV ) {
    unless ($h = gethost($host)) {
        warn &quot;$0: no such host: $host\n&quot;;
        next;
    }
    printf &quot;\n%s is %s%s\n&quot;, 
            $host, 
            lc($h-&gt;name) eq lc($host) ? &quot;&quot; : &quot;*really* &quot;,
            $h-&gt;name;
    print &quot;\taliases are &quot;, join(&quot;, &quot;, @{$h-&gt;aliases}), &quot;\n&quot;
                if @{$h-&gt;aliases};     
    if ( @{$h-&gt;addr_list} &gt; 1 ) { 
        my $i;
        for $addr ( @{$h-&gt;addr_list} ) {
            printf &quot;\taddr #%d is [%s]\n&quot;, $i++, inet_ntoa($addr);
        } 
    } else {
        printf &quot;\taddress is [%s]\n&quot;, inet_ntoa($h-&gt;addr);
    } 
    if ($h = gethostbyaddr($h-&gt;addr)) {
        if (lc($h-&gt;name) ne lc($host)) {
            printf &quot;\tThat addr reverses to host %s!\n&quot;, $h-&gt;name;
            $host = $h-&gt;name;
            redo;
        } 
    }
 }
</pre> <h2>NOTE</h2>
<p>While this class is currently implemented using the Class::Struct module to build a struct-like class, you shouldn't rely upon this.</p> <h2>AUTHOR</h2>
<p>Tom Christiansen</p>
