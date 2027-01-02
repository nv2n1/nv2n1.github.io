---
title: "Jifty::DBI::Filter::Truncate(3)"
name: "jifty-dbi-filter-truncate"
section: "3"
letter: "j"
url: "/docs/linux/man/3-jifty-dbi-filter-truncate/"
description: "Jifty::DBI::Filter::Truncate – Filter used to enforce max_length column trait"
---

<p>Jifty::DBI::Filter::Truncate – Filter used to enforce max_length column trait</p> <h2>DESCRIPTION</h2>
<p>You do not need to use this filter explicitly. This filter is used internally to enforce the &quot;max_length&quot; in Jifty::DBI::Schema restrictions on columns:</p>

<pre>  column name =&gt;
      type is 'text',
      max_length is 10;
</pre>
<p>In this case, the filter would be automatically added to the column named &quot;name&quot; and any value put into the column longer than 10 characters would be truncated to 10 characters.</p> <h2>METHODS</h2> <h3>encode</h3>
<p>This method performs the work of performing truncation, when necessary.</p> <h2>LICENSE</h2>
<p>Jifty::DBI is Copyright 2005-2007 Best Practical Solutions, LLC. Jifty::DBI is distributed under the same terms as Perl itself.</p>
