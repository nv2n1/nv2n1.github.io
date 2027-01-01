---
title: "DBD::SQLite::Cookbook(3)"
name: "dbd-sqlite-cookbook"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbd-sqlite-cookbook/"
description: "DBD::SQLite::Cookbook – The DBD::SQLite Cookbook"
---

<p>DBD::SQLite::Cookbook – The DBD::SQLite Cookbook</p> <h2>DESCRIPTION</h2>
<p>This is the DBD::SQLite cookbook.</p>
<p>It is intended to provide a place to keep a variety of functions and formals for use in callback APIs in DBD::SQLite.</p> <h2>AGGREGATE FUNCTIONS</h2> <h3>Variance</h3>
<p>This is a simple aggregate function which returns a variance. It is adapted from an example implementation in pysqlite.</p>

<pre>  package variance;
  
  sub new { bless [], shift; }
  
  sub step {
      my ( $self, $value ) = @_;
  
      push @$self, $value;
  }
  
  sub finalize {
      my $self = $_[0];
  
      my $n = @$self;
  
      # Variance is NULL unless there is more than one row
      return undef unless $n || $n == 1;
  
      my $mu = 0;
      foreach my $v ( @$self ) {
          $mu += $v;
      }
      $mu /= $n;
  
      my $sigma = 0;
      foreach my $v ( @$self ) {
          $sigma += ($v - $mu)**2;
      }
      $sigma = $sigma / ($n - 1);
  
      return $sigma;
  }
  
  # NOTE: If you use an older DBI (&lt; 1.608),
  # use $dbh-&gt;func(..., &quot;create_aggregate&quot;) instead.
  $dbh-&gt;sqlite_create_aggregate( &quot;variance&quot;, 1, 'variance' );
</pre>
<p>The function can then be used as:</p>

<pre>  SELECT group_name, variance(score)
  FROM results
  GROUP BY group_name;
</pre> <h3>Variance (Memory Efficient)</h3>
<p>A more efficient variance function, optimized for memory usage at the expense of precision:</p>

<pre>  package variance2;
  
  sub new { bless {sum =&gt; 0, count=&gt;0, hash=&gt; {} }, shift; }
  
  sub step {
      my ( $self, $value ) = @_;
      my $hash = $self-&gt;{hash};
  
      # by truncating and hashing, we can comsume many more data points
      $value = int($value); # change depending on need for precision
                            # use sprintf for arbitrary fp precision
      if (exists $hash-&gt;{$value}) {
          $hash-&gt;{$value}++;
      } else {
          $hash-&gt;{$value} = 1;
      }
      $self-&gt;{sum} += $value;
      $self-&gt;{count}++;
  }
  
  sub finalize {
      my $self = $_[0];
  
      # Variance is NULL unless there is more than one row
      return undef unless $self-&gt;{count} &gt; 1;
  
      # calculate avg
      my $mu = $self-&gt;{sum} / $self-&gt;{count};
  
      my $sigma = 0;
      while (my ($h, $v) = each %{$self-&gt;{hash}}) {
          $sigma += (($h - $mu)**2) * $v;
      }
      $sigma = $sigma / ($self-&gt;{count} - 1);
  
      return $sigma;
  }
</pre>
<p>The function can then be used as:</p>

<pre>  SELECT group_name, variance2(score)
  FROM results
  GROUP BY group_name;
</pre> <h3>Variance (Highly Scalable)</h3>
<p>A third variable implementation, designed for arbitrarily large data sets:</p>

<pre>  package variance3;
  
  sub new { bless {mu=&gt;0, count=&gt;0, S=&gt;0}, shift; }
  
  sub step {
      my ( $self, $value ) = @_;
      $self-&gt;{count}++;
      my $delta = $value - $self-&gt;{mu};
      $self-&gt;{mu} += $delta/$self-&gt;{count};
      $self-&gt;{S} += $delta*($value - $self-&gt;{mu});
  }
  
  sub finalize {
      my $self = $_[0];
      return $self-&gt;{S} / ($self-&gt;{count} - 1);
  }
</pre>
<p>The function can then be used as:</p>

<pre>  SELECT group_name, variance3(score)
  FROM results
  GROUP BY group_name;
</pre> <h2>SUPPORT</h2>
<p>Bugs should be reported via the CPAN bug tracker at</p>
<p>&lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=DBD-SQLite&gt;</p> <h2>TO DO</h2>
<ul> <li>Add more and varied cookbook recipes, until we have enough to turn them into a separate CPAN distribution.</li> <li>Create a series of tests scripts that validate the cookbook recipes.</li>
</ul> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2009 - 2012 Adam Kennedy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
