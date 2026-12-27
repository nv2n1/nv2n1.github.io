---
title: "Net::netent(3)"
name: "net-netent"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-netent/"
description: "Net::netent – by-name interface to Perl's built-in getnet*() functions"
---

<p>Net::netent – by-name interface to Perl's built-in getnet*() functions</p> <h2>SYNOPSIS</h2>
<pre><code> use Net::netent qw(:FIELDS);
 getnetbyname("loopback")               or die "bad net";
 printf "%s is %08X\n", $n_name, $n_net;
 use Net::netent;
 $n = getnetbyname("loopback")          or die "bad net";
 { # there's gotta be a better way, eh?
     @bytes = unpack("C4", pack("N", $n-&gt;net));
     shift @bytes while @bytes &amp;&amp; $bytes[0] == 0;
 }
 printf "%s is %08X [%d.%d.%d.%d]\n", $n-&gt;name, $n-&gt;net, @bytes;</code></pre><h2>DESCRIPTION</h2>
<p>This module's default exports override the core <b>getnetbyname()</b> and <b>getnetbyaddr()</b> functions, replacing them with versions that return &quot;Net::netent&quot; objects. This object has methods that return the similarly named structure field name from the C's netent structure from <i>netdb.h</i>; namely name, aliases, addrtype, and net. The aliases method returns an array reference, the rest scalars.</p>
<p>You may also import all the structure fields directly into your namespace as regular variables using the :FIELDS import tag. (Note that this still overrides your core functions.) Access these fields as variables named with a preceding &quot;n_&quot;. Thus, &quot;$net_obj-&gt;name()&quot; corresponds to $n_name if you import the fields. Array references are available as regular array variables, so for example &quot;@{ $net_obj-&gt;aliases() }&quot; would be simply @n_aliases.</p>
<p>The <b>getnet()</b> function is a simple front-end that forwards a numeric argument to <b>getnetbyaddr()</b>, and the rest to <b>getnetbyname()</b>.</p>
<p>To access this functionality without the core overrides, pass the &quot;use&quot; an empty import list, and then access function functions with their full qualified names. On the other hand, the built-ins are still available via the &quot;CORE::&quot; pseudo-package.</p> <h2>EXAMPLES</h2>
<p>The <b>getnet()</b> functions do this in the Perl core:</p>

<pre>    sv_setiv(sv, (I32)nent-&gt;n_net);
</pre>
<p>The <b>gethost()</b> functions do this in the Perl core:</p>

<pre>    sv_setpvn(sv, hent-&gt;h_addr, len);
</pre>
<p>That means that the address comes back in binary for the host functions, and as a regular perl integer for the net ones. This seems a bug, but here's how to deal with it:</p>

<pre> use strict;
 use Socket;
 use Net::netent;
 @ARGV = ('loopback') unless @ARGV;
 my($n, $net);
 for $net ( @ARGV ) {
     unless ($n = getnetbyname($net)) {
        warn &quot;$0: no such net: $net\n&quot;;
        next;
     }
     printf &quot;\n%s is %s%s\n&quot;, 
            $net, 
            lc($n-&gt;name) eq lc($net) ? &quot;&quot; : &quot;*really* &quot;,
            $n-&gt;name;
     print &quot;\taliases are &quot;, join(&quot;, &quot;, @{$n-&gt;aliases}), &quot;\n&quot;
                if @{$n-&gt;aliases};     
     # this is stupid; first, why is this not in binary?
     # second, why am i going through these convolutions
     # to make it looks right
     {
        my @a = unpack(&quot;C4&quot;, pack(&quot;N&quot;, $n-&gt;net));
        shift @a while @a &amp;&amp; $a[0] == 0;
        printf &quot;\taddr is %s [%d.%d.%d.%d]\n&quot;, $n-&gt;net, @a;
     }
     if ($n = getnetbyaddr($n-&gt;net)) {
        if (lc($n-&gt;name) ne lc($net)) {
            printf &quot;\tThat addr reverses to net %s!\n&quot;, $n-&gt;name;
            $net = $n-&gt;name;
            redo;
        } 
     }
 }
</pre> <h2>NOTE</h2>
<p>While this class is currently implemented using the Class::Struct module to build a struct-like class, you shouldn't rely upon this.</p> <h2>AUTHOR</h2>
<p>Tom Christiansen</p>
