---
title: "Jifty::DBI::Filter(3)"
name: "jifty-dbi-filter"
section: "3"
letter: "j"
url: "/docs/linux/man/3-jifty-dbi-filter/"
description: "Jifty::DBI::Filter – base class for Jifty::DBI filters"
---

<p>Jifty::DBI::Filter – base class for Jifty::DBI filters</p> <h2>SYNOPSIS</h2>
<pre><code>  # To implement your own filter
  package MyApp::Filter::Uppercase;
  use base qw/ Jifty::DBI::Filter /;
  # Setup for DB storage, store in lowercase
  sub encode {
      my $self = shift;
      my $value_ref = $self-&gt;value_ref;
      return unless defined $$value_ref; # don't blow up on undef
      $$value_ref = lc $$value_ref;
  }
  # Setup for Perl code to use, always sees uppercase
  sub decode {
      my $self = shift;
      my $value_ref = $self-&gt;value_ref;
      return unless defined $$value_ref; # don't blow up on undef
      $$value_ref = uc $$value_ref;
  }
  # To use a filter
  use MyApp::Record schema {
      column filtered =&gt;
          type is 'text',
          filters are qw/ MyApp::Filter::Uppercase /;
  };</code></pre><h2>DESCRIPTION</h2>
<p>A filter allows Jifty::DBI models to tweak data prior to being stored and/or loaded. This is useful for marshalling and unmarshalling complex objects.</p> <h2>METHODS</h2> <h3>new</h3>
<p>Takes three arguments in a parameter hash:</p>
<dl> 
<dt>value_ref</dt> 
<dd>A reference to the current value you're going to be massaging. &quot;encode&quot; works in place, massaging whatever value_ref refers to.</dd> 
<dt>column</dt> 
<dd>A Jifty::DBI::Column object, whatever sort of column we're working with here.</dd> 
<dt>handle</dt> 
<dd>A Jifty::DBI::Handle object, because some filters (i.e. Jifty::DBI::Filter::Boolean) depend on what database system is being used.</dd>
</dl> <h3>encode</h3>
<p>&quot;encode&quot; takes data that users are handing to us and marshals it into a form suitable for sticking it in the database. This could be anything from flattening a DateTime object into an ISO date to making sure that data is utf8 clean.</p> <h3>decode</h3>
<p>&quot;decode&quot; takes data that the database is handing back to us and gets it into a form that's OK to hand back to the user. This could be anything from inflating an ISO date to a DateTime object to making sure that the string properly has the utf8 flag.</p> <h2>SEE ALSO</h2>
<p>Jifty::DBI::Filter::Date, Jifty::DBI::Filter::DateTime, Jifty::DBI::Filter:SaltHash, Jifty::DBI::Filter::Storable, Jifty::DBI::Filter::Time, Jifty::DBI::Filter::Truncate, Jifty::DBI::Filter::YAML, Jifty::DBI::Filter::base64, Jifty::DBI::Filter::utf8</p> <h2>LICENSE</h2>
<p>Jifty::DBI is Copyright 2005-2007 Best Practical Solutions, LLC. Jifty::DBI is distributed under the same terms as Perl itself.</p>
