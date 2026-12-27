---
title: "DBI::DBD::SqlEngine::HowTo(3)"
name: "dbi-dbd-sqlengine-howto"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbi-dbd-sqlengine-howto/"
description: "DBI::DBD::SqlEngine::HowTo – Guide to create DBI::DBD::SqlEngine based driver"
---

<p>DBI::DBD::SqlEngine::HowTo – Guide to create DBI::DBD::SqlEngine based driver</p> <h2>SYNOPSIS</h2>
<pre><code>  perldoc DBI::DBD::SqlEngine::HowTo
  perldoc DBI
  perldoc DBI::DBD
  perldoc DBI::DBD::SqlEngine::Developers
  perldoc SQL::Eval
  perldoc DBI::DBD::SqlEngine
  perldoc DBI::DBD::SqlEngine::HowTo
  perldoc SQL::Statement::Embed</code></pre><h2>DESCRIPTION</h2>
<p>This document provides a step-by-step guide, how to create a new &quot;DBI::DBD::SqlEngine&quot; based DBD. It expects that you carefully read the DBI documentation and that you're familiar with DBI::DBD and had read and understood DBD::ExampleP.</p>
<p>This document addresses experienced developers who are really sure that they need to invest time when writing a new DBI Driver. Writing a DBI Driver is neither a weekend project nor an easy job for hobby coders after work. Expect one or two man-month of time for the first start.</p>
<p>Those who are still reading, should be able to sing the rules of &quot;CREATING A NEW DRIVER&quot; in DBI::DBD.</p> <h2>CREATING DRIVER CLASSES</h2>
<p>Do you have an entry in DBI's DBD registry? DBI::DBD::SqlEngine expect having a unique prefix for every driver class in inheritance chain.</p>
<p>It's easy to get a prefix - just drop the DBI team a note (&quot;GETTING_HELP&quot; in DBI). If you want for some reason hide your work, take a look at Class::Method::Modifiers how to wrap a private prefix method around existing &quot;driver_prefix&quot;.</p>
<p>For this guide, a prefix of &quot;foo_&quot; is assumed.</p> <h3>Sample Skeleton</h3>
<pre>    package DBD::Foo;
    use strict;
    use warnings;
    use base qw(DBI::DBD::SqlEngine);
    use DBI ();
    our $VERSION = &quot;0.001&quot;;
    package DBD::Foo::dr;
    our @ISA = qw(DBI::DBD::SqlEngine::dr);
    our $imp_data_size = 0;
    package DBD::Foo::db;
    our @ISA = qw(DBI::DBD::SqlEngine::db);
    our $imp_data_size = 0;
    package DBD::Foo::st;
    our @ISA = qw(DBI::DBD::SqlEngine::st);
    our $imp_data_size = 0;
    package DBD::Foo::Statement;
    our @ISA = qw(DBI::DBD::SqlEngine::Statement);
    package DBD::Foo::Table;
    our @ISA = qw(DBI::DBD::SqlEngine::Table);
    1;
</pre>
<p>Tiny, eh? And all you have now is a DBD named foo which will is able to deal with temporary tables, as long as you use SQL::Statement. In DBI::SQL::Nano environments, this DBD can do nothing.</p> <h3>Deal with own attributes</h3>
<p>Before we start doing usable stuff with our DBI driver, we need to think about what we want to do and how we want to do it.</p>
<p>Do we need tunable knobs accessible by users? Do we need status information? All this is handled in attributes of the database handles (be careful when your DBD is running &quot;behind&quot; a DBD::Gofer proxy).</p>
<p>How come the attributes into the DBD and how are they fetchable by the user? Good question, but you should know because you've read the DBI documentation.</p>
<p>&quot;DBI::DBD::SqlEngine::db::FETCH&quot; and &quot;DBI::DBD::SqlEngine::db::STORE&quot; taking care for you - all they need to know is which attribute names are valid and mutable or immutable. Tell them by adding &quot;init_valid_attributes&quot; to your db class:</p>

<pre>    sub init_valid_attributes {
        my $dbh = $_[0];
        $dbh-&gt;SUPER::init_valid_attributes ();
        $dbh-&gt;{foo_valid_attrs} = {
            foo_version         =&gt; 1,   # contains version of this driver
            foo_valid_attrs     =&gt; 1,   # contains the valid attributes of foo drivers
            foo_readonly_attrs  =&gt; 1,   # contains immutable attributes of foo drivers
            foo_bar             =&gt; 1,   # contains the bar attribute
            foo_baz             =&gt; 1,   # contains the baz attribute
            foo_manager         =&gt; 1,   # contains the manager of the driver instance
            foo_manager_type    =&gt; 1,   # contains the manager class of the driver instance
        };
        $dbh-&gt;{foo_readonly_attrs} = {
            foo_version         =&gt; 1,   # ensure no-one modifies the driver version
            foo_valid_attrs     =&gt; 1,   # do not permit one to add more valid attributes ...
            foo_readonly_attrs  =&gt; 1,   # ... or make the immutable mutable
            foo_manager         =&gt; 1,   # manager is set internally only
        };
        return $dbh;
    }
</pre>
<p>Woooho - but now the user cannot assign new managers? This is intended, overwrite &quot;STORE&quot; to handle it!</p>

<pre>    sub STORE ($$$) {
        my ( $dbh, $attrib, $value ) = @_;
        $dbh-&gt;SUPER::STORE( $attrib, $value );
        # we're still alive, so no exception is thrown ...
        # by DBI::DBD::SqlEngine::db::STORE
        if ( $attrib eq &quot;foo_manager_type&quot; ) {
            $dbh-&gt;{foo_manager} = $dbh-&gt;{foo_manager_type}-&gt;new();
            # ... probably correct some states based on the new
            # foo_manager_type - see DBD::Sys for an example
        }
    }
</pre>
<p>But ... my driver runs without a manager until someone first assignes a &quot;foo_manager_type&quot;. Well, no - there're two places where you can initialize defaults:</p>

<pre>    sub init_default_attributes {
        my ($dbh, $phase) = @_;
        $dbh-&gt;SUPER::init_default_attributes($phase);
        if( 0 == $phase ) {
            # init all attributes which have no knowledge about
            # user settings from DSN or the attribute hash
            $dbh-&gt;{foo_manager_type} = &quot;DBD::Foo::Manager&quot;;
        }
        elsif( 1 == $phase ) {
            # init phase with more knowledge from DSN or attribute
            # hash
            $dbh-&gt;{foo_manager} = $dbh-&gt;{foo_manager_type}-&gt;new();
        }
        return $dbh;
    }
</pre>
<p>So far we can prevent the users to use our database driver as data storage for anything and everything. We care only about the real important stuff for peace on earth and alike attributes. But in fact, the driver still can't do anything. It can do less than nothing - meanwhile it's not a stupid storage area anymore.</p> <h3>User comfort</h3>
<p>&quot;DBI::DBD::SqlEngine&quot; since 0.05 consolidates all persistent meta data of a table into a single structure stored in &quot;$dbh-&gt;{sql_meta}&quot;. While DBI::DBD::SqlEngine provides only readonly access to this structure, modifications are still allowed.</p>
<p>Primarily DBI::DBD::SqlEngine provides access via the setters &quot;new_sql_engine_meta&quot;, &quot;get_sql_engine_meta&quot;, &quot;get_single_table_meta&quot;, &quot;set_single_table_meta&quot;, &quot;set_sql_engine_meta&quot; and &quot;clear_sql_engine_meta&quot;. Those methods are easily accessible by the users via the &quot;$dbh-&gt;func ()&quot; interface provided by DBI. Well, many users don't feel comfortize when calling</p>

<pre>    # don't require extension for tables cars
    $dbh-&gt;func (&quot;cars&quot;, &quot;f_ext&quot;, &quot;.csv&quot;, &quot;set_sql_engine_meta&quot;);
</pre>
<p>DBI::DBD::SqlEngine will inject a method into your driver to increase the user comfort to allow:</p>

<pre>    # don't require extension for tables cars
    $dbh-&gt;foo_set_meta (&quot;cars&quot;, &quot;f_ext&quot;, &quot;.csv&quot;);
</pre>
<p>Better, but here and there users likes to do:</p>

<pre>    # don't require extension for tables cars
    $dbh-&gt;{foo_tables}-&gt;{cars}-&gt;{f_ext} = &quot;.csv&quot;;
</pre>
<p>This interface is provided when derived DBD's define following in &quot;init_valid_attributes&quot; (re-capture &quot;Deal with own attributes&quot;):</p>

<pre>    sub init_valid_attributes {
        my $dbh = $_[0];
        $dbh-&gt;SUPER::init_valid_attributes ();
        $dbh-&gt;{foo_valid_attrs} = {
            foo_version         =&gt; 1,   # contains version of this driver
            foo_valid_attrs     =&gt; 1,   # contains the valid attributes of foo drivers
            foo_readonly_attrs  =&gt; 1,   # contains immutable attributes of foo drivers
            foo_bar             =&gt; 1,   # contains the bar attribute
            foo_baz             =&gt; 1,   # contains the baz attribute
            foo_manager         =&gt; 1,   # contains the manager of the driver instance
            foo_manager_type    =&gt; 1,   # contains the manager class of the driver instance
            foo_meta            =&gt; 1,   # contains the public interface to modify table meta attributes
        };
        $dbh-&gt;{foo_readonly_attrs} = {
            foo_version         =&gt; 1,   # ensure no-one modifies the driver version
            foo_valid_attrs     =&gt; 1,   # do not permit one to add more valid attributes ...
            foo_readonly_attrs  =&gt; 1,   # ... or make the immutable mutable
            foo_manager         =&gt; 1,   # manager is set internally only
            foo_meta            =&gt; 1,   # ensure public interface to modify table meta attributes are immutable
        };
        $dbh-&gt;{foo_meta} = &quot;foo_tables&quot;;
        return $dbh;
    }
</pre>
<p>This provides a tied hash in &quot;$dbh-&gt;{foo_tables}&quot; and a tied hash for each table's meta data in &quot;$dbh-&gt;{foo_tables}-&gt;{$table_name}&quot;. Modifications on the table meta attributes are done using the table methods:</p>

<pre>    sub get_table_meta_attr { ... }
    sub set_table_meta_attr { ... }
</pre>
<p>Both methods can adjust the attribute name for compatibility reasons, e.g. when former versions of the DBD allowed different names to be used for the same flag:</p>

<pre>    my %compat_map = (
                       abc =&gt; 'foo_abc',
                       xyz =&gt; 'foo_xyz',
                     );
    __PACKAGE__-&gt;register_compat_map( \%compat_map );
</pre>
<p>If any user modification on a meta attribute needs reinitialization of the meta structure (in case of &quot;DBI::DBD::SqlEngine&quot; these are the attributes &quot;f_file&quot;, &quot;f_dir&quot;, &quot;f_ext&quot; and &quot;f_lockfile&quot;), inform DBI::DBD::SqlEngine by doing</p>

<pre>    my %reset_on_modify = (
                            foo_xyz =&gt; &quot;foo_bar&quot;,
                            foo_abc =&gt; &quot;foo_bar&quot;,
                          );
    __PACKAGE__-&gt;register_reset_on_modify( \%reset_on_modify );
</pre>
<p>The next access to the table meta data will force DBI::DBD::SqlEngine to re-do the entire meta initialization process.</p>
<p>Any further action which needs to be taken can handled in &quot;table_meta_attr_changed&quot;:</p>

<pre>    sub table_meta_attr_changed {
        my ($class, $meta, $attrib, $value) = @_;
        ...
        $class-&gt;SUPER::table_meta_attr_changed ($meta, $attrib, $value);
    }
</pre>
<p>This is done before the new value is set in $meta, so the attribute changed handler can act depending on the old value.</p> <h3>Dealing with Tables</h3>
<p>Let's put some life into it - it's going to be time for it.</p>
<p>This is a good point where a quick side step to SQL::Statement::Embed will help to shorten the next paragraph. The documentation in SQL::Statement::Embed regarding embedding in own DBD's works pretty fine with SQL::Statement and DBI::SQL::Nano.</p>
<p>Second look should go to DBI::DBD::SqlEngine::Developers to get a picture over the driver part of the table API. Usually there isn't much to do for an easy driver.</p> <h3>Testing</h3>
<p>Now you should have your first own DBD. Was easy, wasn't it? But does it work well? Prove it by writing tests and remember to use dbd_edit_mm_attribs from DBI::DBD to ensure testing even rare cases.</p> <h2>AUTHOR</h2>
<p>This guide is written by Jens Rehsack. DBI::DBD::SqlEngine is written by Jens Rehsack using code from DBD::File originally written by Jochen Wiedmann and Jeff Zucker.</p>
<p>The module DBI::DBD::SqlEngine is currently maintained by</p>
<p>H.Merijn Brand &lt; hmbrand at cpan.org &gt; and Jens Rehsack &lt; rehsack at googlemail.com &gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2010-2026 by H.Merijn Brand &amp; Jens Rehsack</p>
<p>All rights reserved.</p>
<p>You may freely distribute and/or modify this module under the terms of either the GNU General Public License (GPL) or the Artistic License, as specified in the Perl README file.</p>
