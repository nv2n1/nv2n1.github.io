---
title: "UR::DataSource::CSV(3)"
name: "ur-datasource-csv"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ur-datasource-csv/"
description: "UR::DataSource::CSV – Parent class for data sources using DBD::CSV"
---

<p>UR::DataSource::CSV – Parent class for data sources using DBD::CSV</p> <h2>DESCRIPTION</h2>
<p>UR::DataSource::CSV is a subclass of UR::DataSource::RDBMS and can be used for interacting with CSV files. Because of the limitations of the underlying modules (such as SQL::Statement only supporting one join at a time), this module is deprecated.</p>
<p>UR::DataSource::File implements a non-SQL interface for data files, and is the proper way to use a file as a data source for class data.</p>
