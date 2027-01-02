---
title: "DBIx::Class::TimeStamp(3)"
name: "dbix-class-timestamp"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-timestamp/"
description: "DBIx::Class::TimeStamp – DBIx::Class extension to update and create date and time based fields"
---

<p>DBIx::Class::TimeStamp – DBIx::Class extension to update and create date and time based fields</p> <h2>DESCRIPTION</h2>
<p>Works in conjunction with InflateColumn::DateTime to automatically set update and create date and time based fields in a table.</p> <h2>SYNOPSIS</h2>
<pre><code> package My::Schema;
 __PACKAGE__-&gt;load_components(qw( TimeStamp ... Core ));
 
 __PACKAGE__-&gt;add_columns(
    id =&gt; { data_type =&gt; 'integer' },
    t_created =&gt; { data_type =&gt; 'datetime', set_on_create =&gt; 1 },
    t_updated =&gt; { data_type =&gt; 'datetime',
        set_on_create =&gt; 1, set_on_update =&gt; 1 },
 );</code></pre><p>Now, any update or create actions will update the specified columns with the current time, using the DateTime inflator.</p><p>This is effectively trigger emulation to get consistent behavior across databases that either implement them poorly or not at all.</p><h2>METHODS</h2> <h3>get_timestamp</h3>
<p>Returns a DateTime object pointing to now. Override this method if you have different time accounting functions, or want to do anything special.</p>
<p>The date and time objects in the database are expected to be inflated. As such you can be pretty flexible with what you want to return here.</p> <h2>AUTHOR</h2>
<p>J. Shirley &lt;jshirley@gmail.com&gt;</p> <h2>CONTRIBUTORS</h2>
<p>Florian Ragwitz (Porting to DBIx::Class::DynamicDefault)</p>
<p>LTJake/bricas</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2009 J. Shirley, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
