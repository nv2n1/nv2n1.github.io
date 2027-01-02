---
title: "Bot::BasicBot::Pluggable::Store(3)"
name: "bot-basicbot-pluggable-store"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bot-basicbot-pluggable-store/"
description: "Bot::BasicBot::Pluggable::Store – base class for the back-end pluggable store"
---

<p>Bot::BasicBot::Pluggable::Store – base class for the back-end pluggable store</p> <h2>VERSION</h2>
<p>version 1.30</p> <h2>SYNOPSIS</h2>
<pre><code>  my $store = Bot::BasicBot::Pluggable::Store-&gt;new( option =&gt; "value" );
  my $namespace = "MyModule";
  for ( $store-&gt;keys($namespace) ) {
    my $value = $store-&gt;get($namespace, $_);
    $store-&gt;set( $namespace, $_, "$value and your momma." );
  }</code></pre><p>Store classes should subclass this and provide some persistent way of storing things.</p><h2>METHODS</h2>
<dl> 
<dt><b>new()</b></dt> 
<dd>Standard &quot;new&quot; method, blesses a hash into the right class and puts any key/value pairs passed to it into the blessed hash. If called with an hash argument as its first argument, new_from_hashref will be run with the hash as its only argument. See &quot;new_from_hashref&quot; for the possible keys and values. You can also pass a string and it will try to call new_from_hashref with a hash reference { type =&gt; $string }. Calls load() to load any internal variables, then &quot;init&quot;, which you can also override in your module.</dd> 
<dt>new_from_hashref( $hashref )</dt> 
<dd>Intended to be called as class method to dynamically create a store object. It expects a hash reference as its only argument. The only required hash element is a string specified by <i>type</i>. This should be either a fully qualified classname or a colonless string that is appended to <i>Bot::BasicBot::Pluggable::Store</i>. All other arguments are passed down to the real object constructor.</dd> 
<dt><b>init()</b></dt> 
<dd>Called as part of new class construction, before load().</dd> 
<dt><b>load()</b></dt> 
<dd>Called as part of new class construction, after init().</dd> 
<dt><b>save()</b></dt> 
<dd>Subclass me. But, only if you want to. See ...Store::Storable.pm as an example.</dd> 
<dt>keys($namespace,[$regex])</dt> 
<dd>Returns a list of all store keys for the passed $namespace. <p>If you pass $regex then it will only pass the keys matching $regex</p> </dd> 
<dt>get($namespace, $variable)</dt> 
<dd>Returns the stored value of the $variable from $namespace.</dd> 
<dt>set($namespace, $variable, $value)</dt> 
<dd>Sets stored value for $variable to $value in $namespace. Returns store object.</dd> 
<dt>unset($namespace, $variable)</dt> 
<dd>Removes the $variable from the store. Returns store object.</dd> 
<dt><b>namespaces()</b></dt> 
<dd>Returns a list of all namespaces in the store.</dd> 
<dt><b>dump()</b></dt> 
<dd>Dumps the complete store to a huge Storable scalar. This is mostly so you can convert from one store to another easily, i.e.:  <pre>  my $from = Bot::BasicBot::Pluggable::Store::Storable-&gt;new();
  my $to   = Bot::BasicBot::Pluggable::Store::DBI-&gt;new( ... );
  $to-&gt;restore( $from-&gt;dump );
    </pre> <p>&quot;dump&quot; is written generally so you don't have to re-implement it in subclasses.</p> </dd> 
<dt>restore($data)</dt> 
<dd>Restores the store from a <b>dump()</b>.</dd>
</dl> <h2>AUTHOR</h2>
<p>Mario Domgoergen &lt;mdom@cpan.org&gt;</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Bot::BasicBot::Pluggable</p>
<p>Bot::BasicBot::Pluggable::Module</p>
