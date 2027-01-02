---
title: "Data::ObjectDriver::Driver::MultiPartition(3)"
name: "data-objectdriver-driver-multipartition"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-objectdriver-driver-multipartition/"
description: "Data::ObjectDriver::Driver::MultiPartition – Search thru partitioned objects without the partition_key"
---

<p>Data::ObjectDriver::Driver::MultiPartition – Search thru partitioned objects without the partition_key</p> <h2>DESCRIPTION</h2>
<p><i>Data::ObjectDriver::Driver::MultiPartition</i> is used internally by <i>Data::ObjectDriver::Driver::SimplePartition</i> to do very simple search across partition, if the terms of the query cannot be used to determine the partition.</p>
<p>It's just a basic support. For instance 'limit' arg isn't supported except if its value is 1.</p>
