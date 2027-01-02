---
title: "DBIx::Class::Storage::DBI::ODBC::Firebird(3)"
name: "dbix-class-storage-dbi-odbc-firebird"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-storage-dbi-odbc-firebird/"
description: "DBIx::Class::Storage::DBI::ODBC::Firebird – Driver for using the Firebird RDBMS through ODBC"
---

<p>DBIx::Class::Storage::DBI::ODBC::Firebird – Driver for using the Firebird RDBMS through ODBC</p> <h2>DESCRIPTION</h2>
<p>Most functionality is provided by DBIx::Class::Storage::DBI::Firebird::Common, see that driver for details.</p>
<p>To build the ODBC driver for Firebird on Linux for unixODBC, see:</p>
<p>&lt;http://www.firebirdnews.org/?p=1324&gt;</p>
<p>This driver does not suffer from the nested statement handles across commits issue that the DBD::InterBase or the DBD::Firebird based driver does. This makes it more suitable for long running processes such as under Catalyst.</p> <h2>FURTHER QUESTIONS?</h2>
<p>Check the list of additional DBIC resources.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This module is free software copyright by the DBIx::Class (DBIC) authors. You can redistribute it and/or modify it under the same terms as the DBIx::Class library.</p>
