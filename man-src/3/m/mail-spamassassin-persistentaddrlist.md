---
title: "Mail::SpamAssassin::PersistentAddrList(3)"
name: "mail-spamassassin-persistentaddrlist"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-spamassassin-persistentaddrlist/"
description: "Mail::SpamAssassin::PersistentAddrList – persistent address list base class"
---

<p>Mail::SpamAssassin::PersistentAddrList – persistent address list base class</p> <h2>SYNOPSIS</h2>
<pre><code>  my $factory = PersistentAddrListSubclass-&gt;new();
  $spamtest-&gt;set_persistent_addr_list_factory ($factory);
  ... call into SpamAssassin classes...</code></pre><p>SpamAssassin will call:</p><pre><code>  my $addrlist = $factory-&gt;new_checker($spamtest);
  $entry = $addrlist-&gt;get_addr_entry ($addr);
  ...</code></pre><h2>DESCRIPTION</h2>
<p>All persistent address list implementations, used by the auto-welcomelist code to track known-good email addresses, use this as a base class.</p>
<p>See &quot;Mail::SpamAssassin::DBBasedAddrList&quot; for an example.</p> <h2>METHODS</h2>
<dl> 
<dt>$factory = PersistentAddrListSubclass-&gt;<b>new()</b>;</dt> 
<dd>This creates a factory object, which SpamAssassin will call to create a new checker object for the persistent address list.</dd> 
<dt>my $addrlist = $factory-&gt;<b>new_checker()</b>;</dt> 
<dd>Create a new address-list checker object from the factory. Called by the SpamAssassin classes.</dd> 
<dt>$entry = $addrlist-&gt;get_addr_entry ($addr);</dt> 
<dd>Given an email address $addr, return an entry object with the details of that address. <p>The entry object is a reference to a hash, which must contain at least two keys: &quot;count&quot;, which is the count of times that address has been encountered before; and &quot;totscore&quot;, which is the total of all scores for messages associated with that address. From these two fields, an average score will be calculated, and the score for the current message will be regressed towards that mean message score.</p> <p>The hash can contain whatever other data your back-end needs to store, under other keys.</p> <p>The method should never return &quot;undef&quot;, or a hash that does not contain a &quot;count&quot; key and a &quot;totscore&quot; key.</p> </dd> 
<dt>$entry = $addrlist-&gt;add_score($entry, $score);</dt> 
<dd>This method should add the given score to the welcomelist database for the given entry, and then return the new entry.</dd> 
<dt>$entry = $addrlist-&gt;remove_entry ($entry);</dt> 
<dd>This method should remove the given entry from the welcomelist database.</dd> 
<dt>$entry = $addrlist-&gt;finish ();</dt> 
<dd>Clean up, if necessary. Called by SpamAssassin when it has finished checking, or adding to, the auto-welcomelist database.</dd>
</dl>
