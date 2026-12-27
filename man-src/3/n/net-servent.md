---
title: "Net::servent(3)"
name: "net-servent"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-servent/"
description: "Net::servent – by-name interface to Perl's built-in getserv*() functions"
---

<p>Net::servent – by-name interface to Perl's built-in getserv*() functions</p> <h2>SYNOPSIS</h2>
<pre><code> use Net::servent;
 my $s = getservbyname(shift || 'ftp') || die "no service";
 printf "port for %s is %s, aliases are %s\n",
    $s-&gt;name, $s-&gt;port, "@{$s-&gt;aliases}";
 use Net::servent qw(:FIELDS);
 getservbyname(shift || 'ftp') || die "no service";
 print "port for $s_name is $s_port, aliases are @s_aliases\n";</code></pre><h2>DESCRIPTION</h2>
<p>This module's default exports override the core <b>getservent()</b>, <b>getservbyname()</b>, and <b>getnetbyport()</b> functions, replacing them with versions that return &quot;Net::servent&quot; objects. They take default second arguments of &quot;tcp&quot;. This object has methods that return the similarly named structure field name from the C's servent structure from <i>netdb.h</i>; namely name, aliases, port, and proto. The aliases method returns an array reference, the rest scalars.</p>
<p>You may also import all the structure fields directly into your namespace as regular variables using the :FIELDS import tag. (Note that this still overrides your core functions.) Access these fields as variables named with a preceding &quot;s_&quot;. Thus, &quot;$serv_obj-&gt;name()&quot; corresponds to $s_name if you import the fields. Array references are available as regular array variables, so for example &quot;@{ $serv_obj-&gt;aliases()}&quot; would be simply @s_aliases.</p>
<p>The <b>getserv()</b> function is a simple front-end that forwards a numeric argument to <b>getservbyport()</b>, and the rest to <b>getservbyname()</b>.</p>
<p>To access this functionality without the core overrides, pass the &quot;use&quot; an empty import list, and then access function functions with their full qualified names. On the other hand, the built-ins are still available via the &quot;CORE::&quot; pseudo-package.</p> <h2>EXAMPLES</h2>
<pre> use Net::servent qw(:FIELDS);
 while (@ARGV) {
     my ($service, $proto) = ((split m!/!, shift), 'tcp');
     my $valet = getserv($service, $proto);
     unless ($valet) {
         warn &quot;$0: No service: $service/$proto\n&quot;
         next;
     }
     printf &quot;service $service/$proto is port %d\n&quot;, $valet-&gt;port;
     print &quot;alias are @s_aliases\n&quot; if @s_aliases;
 }
</pre> <h2>NOTE</h2>
<p>While this class is currently implemented using the Class::Struct module to build a struct-like class, you shouldn't rely upon this.</p> <h2>AUTHOR</h2>
<p>Tom Christiansen</p>
