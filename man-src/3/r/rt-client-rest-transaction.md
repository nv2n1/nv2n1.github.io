---
title: "RT::Client::REST::Transaction(3)"
name: "rt-client-rest-transaction"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rt-client-rest-transaction/"
description: "RT::Client::REST::Transaction – transaction object representation."
---

<p>RT::Client::REST::Transaction – transaction object representation.</p> <h2>VERSION</h2>
<p>version 0.73</p> <h2>SYNOPSIS</h2>
<pre><code>  my $transactions = $ticket-&gt;transactions;
  my $count = $transactions-&gt;count;
  print "There are $count transactions.\n";
  my $iterator = $transactions-&gt;get_iterator;
  while (my $tr = &amp;$iterator) {
      print "Id: ", $tr-&gt;id, "; Type: ", $tr-&gt;type, "\n";
  }</code></pre><h2>DESCRIPTION</h2>
<p>A transaction is a second-class citizen, as it does not exist (at least from the current REST protocol implementation) by itself. At the moment, it is always associated with a ticket (see <b>parent_id</b> attribute). Thus, you will rarely retrieve a transaction by itself; instead, you should use transactions() method of RT::Client::REST::Ticket object to get an iterator for all (or some) transactions for that ticket.</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt><b>id</b></dt> 
<dd>Numeric ID of the transaction.</dd> 
<dt><b>creator</b></dt> 
<dd>Username of the user who created the transaction.</dd> 
<dt><b>parent_id</b></dt> 
<dd>Numeric ID of the object the transaction is associated with.</dd> 
<dt><b>type</b></dt> 
<dd>Type of the transactions. Please refer to RT::Client::REST documentation for the list of transaction types you can expect this field to contain. Note that there may be some transaction types not (dis)covered yet.</dd> 
<dt><b>old_value</b></dt> 
<dd>Old value.</dd> 
<dt><b>new_value</b></dt> 
<dd>New value.</dd> 
<dt><b>field</b></dt> 
<dd>Name of the field the transaction is describing (if any).</dd> 
<dt><b>attachments</b></dt> 
<dd>I have never seen it set to anything yet. (I will some day investigate this).</dd> 
<dt><b>created</b></dt> 
<dd>Time when the transaction was created.</dd> 
<dt><b>content</b></dt> 
<dd>Actual content of the transaction.</dd> 
<dt><b>description</b></dt> 
<dd>Human-readable description of the transaction as provided by RT.</dd> 
<dt><b>data</b></dt> 
<dd>Not sure what this is yet.</dd>
</dl> <h2>METHODS</h2>
<p><b>RT::Client::REST::Transaction</b> is a read-only object, so you cannot store() it. Also, because it is a second-class citizen, you cannot search() or count() it -- use transactions() method provided by RT::Client::REST::Ticket.</p>
<dl> 
<dt>retrieve</dt> 
<dd>To retrieve a transaction, attributes <b>id</b> and <b>parent_id</b> must be set.</dd>
</dl> <h2>INTERNAL METHODS</h2>
<dl> 
<dt><b>rt_type</b></dt> 
<dd>Returns 'transaction'.</dd>
</dl> <h2>SEE ALSO</h2>
<p>RT::Client::REST, RT::Client::REST::Ticket, RT::Client::REST::SearchResult.</p> <h2>AUTHOR</h2>
<p>Dean Hamstead &lt;dean@fragfest.com.au&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026, 2020 by Dmitri Tikhonov.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
