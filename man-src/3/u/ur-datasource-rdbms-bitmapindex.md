---
title: "UR::DataSource::RDBMS::BitmapIndex(3)"
name: "ur-datasource-rdbms-bitmapindex"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ur-datasource-rdbms-bitmapindex/"
description: "UR::DataSource::RDBMS::BitmapIndex – metadata about a data source's bitmap indexes"
---

<p>UR::DataSource::RDBMS::BitmapIndex – metadata about a data source's bitmap indexes</p> <h2>DESCRIPTION</h2>
<p>This class represents instances of bitmap indexes in a data source. They are maintained by 'ur update classes' and stored in the namespace's MetaDB.</p>
<p>The existence of bitmap indexes in a datasource affects SQL generation during a Context commit. Oracle's implementation requires a table covered by a bitmap index to be locked while it is being updated.</p>
