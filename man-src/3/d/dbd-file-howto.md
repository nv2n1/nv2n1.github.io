---
title: "DBD::File::HowTo(3)"
name: "dbd-file-howto"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbd-file-howto/"
description: "DBD::File::HowTo – Guide to create DBD::File based driver"
---

<p>DBD::File::HowTo – Guide to create DBD::File based driver</p> <h2>SYNOPSIS</h2>
<pre><code>  perldoc DBD::File::HowTo
  perldoc DBI
  perldoc DBI::DBD
  perldoc DBD::File::Developers
  perldoc DBI::DBD::SqlEngine::Developers
  perldoc DBI::DBD::SqlEngine
  perldoc SQL::Eval
  perldoc DBI::DBD::SqlEngine::HowTo
  perldoc SQL::Statement::Embed
  perldoc DBD::File
  perldoc DBD::File::HowTo
  perldoc DBD::File::Developers</code></pre><h2>DESCRIPTION</h2>
<p>This document provides a step-by-step guide, how to create a new &quot;DBD::File&quot; based DBD. It expects that you carefully read the DBI documentation and that you're familiar with DBI::DBD and had read and understood DBD::ExampleP.</p>
<p>This document addresses experienced developers who are really sure that they need to invest time when writing a new DBI Driver. Writing a DBI Driver is neither a weekend project nor an easy job for hobby coders after work. Expect one or two man-month of time for the first start.</p>
<p>Those who are still reading, should be able to sing the rules of &quot;CREATING A NEW DRIVER&quot; in DBI::DBD.</p>
<p>Of course, DBD::File is a DBI::DBD::SqlEngine and you surely read DBI::DBD::SqlEngine::HowTo before continuing here.</p> <h2>CREATING DRIVER CLASSES</h2>
<p>Do you have an entry in DBI's DBD registry? For this guide, a prefix of &quot;foo_&quot; is assumed.</p> <h3>Sample Skeleton</h3>
<pre>    package DBD::Foo;
    use strict;
    use warnings;
    use base qw(DBD::File);
    use DBI ();
    our $VERSION = &quot;0.001&quot;;
    package DBD::Foo::dr;
    our @ISA = qw(DBD::File::dr);
    our $imp_data_size = 0;
    package DBD::Foo::db;
    our @ISA = qw(DBD::File::db);
    our $imp_data_size = 0;
    package DBD::Foo::st;
    our @ISA = qw(DBD::File::st);
    our $imp_data_size = 0;
    package DBD::Foo::Statement;
    our @ISA = qw(DBD::File::Statement);
    package DBD::Foo::Table;
    our @ISA = qw(DBD::File::Table);
    1;
</pre>
<p>Tiny, eh? And all you have now is a DBD named foo which will be able to deal with temporary tables, as long as you use SQL::Statement. In DBI::SQL::Nano environments, this DBD can do nothing.</p> <h3>Start over</h3>
<p>Based on DBI::DBD::SqlEngine::HowTo, we're now having a driver which could do basic things. Of course, it should now derive from DBD::File instead of DBI::DBD::SqlEngine, shouldn't it?</p>
<p>DBD::File extends DBI::DBD::SqlEngine to deal with any kind of files. In principle, the only extensions required are to the table class:</p>

<pre>    package DBD::Foo::Table;
    sub bootstrap_table_meta {
        my ($self, $dbh, $meta, $table) = @_;
        # initialize all $meta attributes which might be relevant for
        # file2table
        return $self-&gt;SUPER::bootstrap_table_meta ($dbh, $meta, $table);
        }
    sub init_table_meta {
        my ($self, $dbh, $meta, $table) = @_;
        # called after $meta contains the results from file2table
        # initialize all missing $meta attributes
        $self-&gt;SUPER::init_table_meta ($dbh, $meta, $table);
        }
</pre>
<p>In case &quot;DBD::File::Table::open_file&quot; doesn't open the files as the driver needs that, override it!</p>

<pre>    sub open_file {
        my ($self, $meta, $attrs, $flags) = @_;
        # ensure that $meta-&gt;{f_dontopen} is set
        $self-&gt;SUPER::open_file ($meta, $attrs, $flags);
        # now do what ever needs to be done
        }
</pre>
<p>Combined with the methods implemented using the SQL::Statement::Embed guide, the table is full working and you could try a start over.</p> <h3>User comfort</h3>
<p>&quot;DBD::File&quot; since 0.39 consolidates all persistent meta data of a table into a single structure stored in &quot;$dbh-&gt;{f_meta}&quot;. With &quot;DBD::File&quot; version 0.41 and &quot;DBI::DBD::SqlEngine&quot; version 0.05, this consolidation moves to DBI::DBD::SqlEngine. It's still the &quot;$dbh-&gt;{$drv_prefix . &quot;_meta&quot;}&quot; attribute which cares, so what you learned at this place before, is still valid.</p>

<pre>    sub init_valid_attributes {
        my $dbh = $_[0];
        $dbh-&gt;SUPER::init_valid_attributes ();
        $dbh-&gt;{foo_valid_attrs} = { ... };
        $dbh-&gt;{foo_readonly_attrs} = { ...  };
        $dbh-&gt;{foo_meta} = &quot;foo_tables&quot;;
        return $dbh;
        }
</pre>
<p>See updates at &quot;User comfort&quot; in DBI::DBD::SqlEngine::HowTo.</p> <h3>Testing</h3>
<p>Now you should have your own DBD::File based driver. Was easy, wasn't it? But does it work well? Prove it by writing tests and remember to use dbd_edit_mm_attribs from DBI::DBD to ensure testing even rare cases.</p> <h2>AUTHOR</h2>
<p>This guide is written by Jens Rehsack. DBD::File is written by Jochen Wiedmann and Jeff Zucker.</p>
<p>The module DBD::File is currently maintained by</p>
<p>H.Merijn Brand &lt; hmbrand at cpan.org &gt; and Jens Rehsack &lt; rehsack at googlemail.com &gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2010-2026 by H.Merijn Brand &amp; Jens Rehsack</p>
<p>All rights reserved.</p>
<p>You may freely distribute and/or modify this module under the terms of either the GNU General Public License (GPL) or the Artistic License, as specified in the Perl README file.</p>
