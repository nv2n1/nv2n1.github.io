---
title: "DBIx::Class::Helper::Row::OnColumnChange(3)"
name: "dbix-class-helper-row-oncolumnchange"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-helper-row-oncolumnchange/"
description: "DBIx::Class::Helper::Row::OnColumnChange – Do things when the values of a column change"
---

<p>DBIx::Class::Helper::Row::OnColumnChange – Do things when the values of a column change</p> <h2>SYNOPSIS</h2>
<pre><code> package MyApp::Schema::Result::Account;
 use parent 'DBIx::Class::Core';
 __PACKAGE__-&gt;load_components(qw(Helper::Row::OnColumnChange));
 __PACKAGE__-&gt;table('Account');
 __PACKAGE__-&gt;add_columns(
    id =&gt; {
       data_type         =&gt; 'integer',
       is_auto_increment =&gt; 1,
    },
    amount =&gt; {
       data_type          =&gt; 'float',
       keep_storage_value =&gt; 1,
    },
 );
 sub on_column_change_allow_override_args { 1 }
 __PACKAGE__-&gt;before_column_change(
   amount =&gt; {
      method   =&gt; 'bank_transfer',
      txn_wrap =&gt; 1,
   }
 );
 sub bank_transfer {
   my ($self, $old_value, $new_value) = @_;
   my $delta = abs($old_value - $new_value);
   if ($old_value &lt; $new_value) {
      Bank-&gt;subtract($delta)
   } else {
      Bank-&gt;add($delta)
   }
 }
 1;</code></pre><p>or with DBIx::Class::Candy:</p><pre><code> package MyApp::Schema::Result::Account;
 use DBIx::Class::Candy -components =&gt; ['Helper::Row::OnColumnChange'];
 table 'Account';
 column id =&gt; {
    data_type         =&gt; 'integer',
    is_auto_increment =&gt; 1,
 };
 column amount =&gt; {
    data_type          =&gt; 'float',
    keep_storage_value =&gt; 1,
 };
 sub on_column_change_allow_override_args { 1 }
 before_column_change amount =&gt; {
    method   =&gt; 'bank_transfer',
    txn_wrap =&gt; 1,
 };
 sub bank_transfer {
   my ($self, $old_value, $new_value) = @_;
   my $delta = abs($old_value - $new_value);
   if ($old_value &lt; $new_value) {
      Bank-&gt;subtract($delta)
   } else {
      Bank-&gt;add($delta)
   }
 }
 1;</code></pre><h2>DESCRIPTION</h2>
<p>This module codifies a pattern that I've used in a number of projects, namely that of doing <b>something</b> when a column changes it's value in the database. It leverages DBIx::Class::Helper::Row::StorageValues for passing in the $old_value, which do not have to use. If you leave the &quot;keep_storage_value&quot; out of the column definition it will just pass &quot;undef&quot; in as the $old_value. Also note the &quot;txn_wrap&quot; option. This allows you to specify that you want the call to &quot;update&quot; and the call to the method you requested to be wrapped in a transaction. If you end up calling more than one method due to multiple column change methods and more than one specify &quot;txn_wrap&quot; it will still only wrap once.</p>
<p>I've gone to great lengths to ensure that order is preserved, so &quot;before&quot; and &quot;around&quot; changes are called in order of definition and &quot;after&quot; changes are called in reverse order.</p>
<p>To be clear, the change methods only get called if the value will be changed after &quot;update&quot; runs. It correctly looks at the current value of the column as well as the arguments passed to &quot;update&quot;.</p> <h2>CANDY EXPORTS</h2>
<p>If used in conjunction with DBIx::Class::Candy this component will export:</p>
<dl> 
<dt>before_column_change</dt> 
 
<dt>around_column_change</dt> 
 
<dt>after_column_change</dt> 

</dl> <h2>NO SURPRISE RACE CONDITIONS</h2>
<p>One thing that should be made totally clear is that the column change callbacks are in effect <b>only once</b> in a given update. If you expect to be able to do something weird like calling one of the callbacks which changes a value with an accessor which calls a callback etc etc, you probably just need to write some code to do that yourself. This helper is specifically made with the aim of reacting to changes immediately before they hit the database.</p> <h2>METHODS</h2> <h3>before_column_change</h3>
<pre> __PACKAGE__-&gt;before_column_change(
   col_name =&gt; {
      method   =&gt; 'method', # &lt;-- anything that can be called as a method
      txn_wrap =&gt; 1,        # &lt;-- true if you want it to be wrapped in a txn
   }
 );
</pre>
<p>Note: the arguments passed to &quot;method&quot; will be &quot;$self, $old_value, $new_value&quot;.</p> <h3>after_column_change</h3>
<pre> __PACKAGE__-&gt;after_column_change(
   col_name =&gt; {
      method   =&gt; 'method', # &lt;-- anything that can be called as a method
      txn_wrap =&gt; 1,        # &lt;-- true if you want it to be wrapped in a txn
   }
 );
</pre>
<p>Note: the arguments passed to &quot;method&quot; will be &quot;$self, $new_value, $new_value&quot;. (Because the old value has been changed.)</p> <h3>around_column_change</h3>
<pre> __PACKAGE__-&gt;around_column_change(
   col_name =&gt; {
      method   =&gt; 'method', # &lt;-- anything that can be called as a method
      txn_wrap =&gt; 1,        # &lt;-- true if you want it to be wrapped in a txn
   }
 );
</pre>
<p>Note: the arguments passed to &quot;method&quot; will be &quot;$self, $next, $old_value, $new_value&quot;.</p>
<p>Around is subtly different than the other two callbacks. You <b>must</b> call $next in your method or it will not work at all. A silly example of how this is done could be:</p>

<pre> sub around_change_name {
   my ($self, $next, $old, $new) = @_;
   my $govt_records = $self-&gt;govt_records;
   $next-&gt;();
   $govt_records-&gt;update({ name =&gt; $new });
 }
</pre>
<p>Note: the above code implies a weird database schema. I haven't actually seen a time when I've needed around yet, but it seems like there is a use-case.</p>
<p>Also Note: you don't get to change the args to $next. If you think you should be able to, you probably don't understand what this component is for. That or you know something I don't (equally likely.)</p> <h3>on_column_change_allow_override_args</h3>
<p>This is a method that allows a user to circumvent a strange bug in the initial implementation. Basically, if the user wanted, she could use &quot;before_column_change&quot; to override the value of a given column before &quot;update&quot; gets called, thus replacing the value. Unfortunately this worked in the case of accessors setting the value, but not if the user had used an argument to &quot;update&quot;. To be clear, if you want the following to actually replace the value:</p>

<pre> __PACKAGE__-&gt;before_column_change(
    name =&gt; {
       method   =&gt; sub {
          my ($self, $old, $new) = @_;
          $self-&gt;name(uc $new);
       },
    },
 );
</pre>
<p>you will need to define this in your result class:</p>

<pre> sub on_column_change_allow_override_args { 1 }
</pre>
<p>If for some reason you need the old style, a default of false is already set. If you are painted in the corner and need both, you can create an accessor and set it yourself to change the behavior:</p>

<pre> __PACKAGE__-&gt;mk_group_accessors(inherited =&gt; 'on_column_change_allow_override_args');
 ...
 $obj-&gt;on_column_change_allow_override_args(1); # works the new way
</pre> <h2>AUTHOR</h2>
<p>Arthur Axel &quot;fREW&quot; Schmidt &lt;frioux+cpan@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Arthur Axel &quot;fREW&quot; Schmidt.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
