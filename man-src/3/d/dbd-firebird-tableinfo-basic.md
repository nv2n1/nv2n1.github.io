---
title: "DBD::Firebird::TableInfo::Basic(3)"
name: "dbd-firebird-tableinfo-basic"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbd-firebird-tableinfo-basic/"
description: "DBD::Firebird::TableInfo::Basic – A base class for lowest-common denominator Firebird table_info() querying."
---

<p>DBD::Firebird::TableInfo::Basic – A base class for lowest-common denominator Firebird table_info() querying.</p> <h2>SYNOPSIS</h2>
<pre><code>    # Add support for a hypothetical IB derivative
    package DBD::Firebird::TableInfo::HypotheticalIBDerivative
    @ISA = qw(DBD::Firebird::TableInfo::Basic);
    # What table types are supported?
    sub supported_types {
        ('SYSTEM TABLE', 'TABLE', 'VIEW', 'SPECIAL TABLE TYPE');
    }
    sub table_info {
        my ($self, $dbh, $table, @types) = @_;
    }</code></pre><h2>INTERFACE</h2>
<dl> 
<dt><i>list_catalogs</i></dt> 
<dd> <pre>    $ti-&gt;list_catalogs($dbh);  # $dbh-&gt;table_info('%', '', '')
    </pre> <p>Returns a statement handle with an empty result set, as IB does not support the DBI concept of catalogs. (Rule 19a)</p> </dd> 
<dt><i>list_schema</i></dt> 
<dd> <pre>    $ti-&gt;list_schema($dbh);    # $dbh-&gt;table_info('', '%', '')
    </pre> <p>Returns a statement handle with an empty result set, as IB does not support the DBI concept of schema. (Rule 19b)</p> </dd> 
<dt><i>list_tables</i></dt> 
<dd> <pre>    $ti-&gt;list_tables($dbh, $table, @types); # $dbh-&gt;table_info('', '',
                                            #                  'FOO%',
                                            #                  'TABLE,VIEW');
    </pre> <p>Called in response to $dbh-&gt;table_info($cat, $schem, $table, $types). $cat and $schem are presently ignored.</p> <p>This is the workhorse method that must return an appropriate statement handle of tables given the requested $table pattern and @types. A blank $table pattern means &quot;any table,&quot; and an empty @types list means &quot;any type.&quot;</p> <p>@types is a list of user-supplied, requested types. &quot;DBD::Firebird::db::table_info&quot; will normalize the user-supplied types, stripping quote marks, uppercasing, and removing duplicates.</p> </dd> 
<dt><i>list_types</i></dt> 
<dd> <pre>    $tbl_info-&gt;list_types($dbh);  # $dbh-&gt;table_info('', '', '', '%')
    </pre> <p>Called in response to $dbh-&gt;table_info('', '', '', '%'), returning a statement handle with a TABLE_TYPE column populated with the results of <i>supported_types</i>. (Rule 19c)</p> <p>Normally not overridden. Override <i>supported_types</i>, instead.</p> </dd> 
<dt><i>supported_types</i></dt> 
<dd> <pre>    $tbl_info-&gt;supported_types($dbh);
    </pre> <p>Returns a list of supported DBI TABLE_TYPE entries. The default implementation supports 'TABLE', 'SYSTEM TABLE' and 'VIEW'.</p> <p>This method is called by the default implementation of &quot;list_types&quot;.</p> </dd>
</dl>
