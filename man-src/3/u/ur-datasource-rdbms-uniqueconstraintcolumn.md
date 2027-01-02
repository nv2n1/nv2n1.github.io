---
title: "UR::DataSource::RDBMS::UniqueConstraintColumn(3)"
name: "ur-datasource-rdbms-uniqueconstraintcolumn"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ur-datasource-rdbms-uniqueconstraintcolumn/"
description: "UR::DataSource::RDBMS::UniqueConstraintColumn – metadata about a data source's unique constraints"
---

<p>UR::DataSource::RDBMS::UniqueConstraintColumn – metadata about a data source's unique constraints</p> <h2>DESCRIPTION</h2>
<p>This class represents instances of unique constraints in a data source. They are maintained by 'ur update classes' and stored in the namespace's MetaDB.</p>
<p>Multi-column unique constraints are represented by instances having the same table_name and constraint_name, but different column_names.</p>
