---
title: "Net::protoent(3)"
name: "net-protoent"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-protoent/"
description: "Net::protoent – by-name interface to Perl's built-in getproto*() functions"
---

<p>Net::protoent – by-name interface to Perl's built-in getproto*() functions</p> <h2>SYNOPSIS</h2>
<pre><code> use Net::protoent;
 my $p = getprotobyname(shift || 'tcp') || die "no proto";
 printf "proto for %s is %d, aliases are %s\n",
    $p-&gt;name, $p-&gt;proto, "@{$p-&gt;aliases}";
 use Net::protoent qw(:FIELDS);
 getprotobyname(shift || 'tcp') || die "no proto";
 print "proto for $p_name is $p_proto, aliases are @p_aliases\n";</code></pre><h2>DESCRIPTION</h2>
<p>This module's default exports override the core <b>getprotoent()</b>, <b>getprotobyname()</b>, and <b>getnetbyport()</b> functions, replacing them with versions that return &quot;Net::protoent&quot; objects. They take default second arguments of &quot;tcp&quot;. This object has methods that return the similarly named structure field name from the C's protoent structure from <i>netdb.h</i>; namely name, aliases, and proto. The aliases method returns an array reference, the rest scalars.</p>
<p>You may also import all the structure fields directly into your namespace as regular variables using the :FIELDS import tag. (Note that this still overrides your core functions.) Access these fields as variables named with a preceding &quot;p_&quot;. Thus, &quot;$proto_obj-&gt;name()&quot; corresponds to $p_name if you import the fields. Array references are available as regular array variables, so for example &quot;@{ $proto_obj-&gt;aliases() }&quot; would be simply @p_aliases.</p>
<p>The <b>getproto()</b> function is a simple front-end that forwards a numeric argument to <b>getprotobyport()</b>, and the rest to <b>getprotobyname()</b>.</p>
<p>To access this functionality without the core overrides, pass the &quot;use&quot; an empty import list, and then access function functions with their full qualified names. On the other hand, the built-ins are still available via the &quot;CORE::&quot; pseudo-package.</p> <h2>NOTE</h2>
<p>While this class is currently implemented using the Class::Struct module to build a struct-like class, you shouldn't rely upon this.</p> <h2>AUTHOR</h2>
<p>Tom Christiansen</p>
