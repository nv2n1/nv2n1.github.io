---
title: "osm2pgsql-test-style(1)"
name: "osm2pgsql-test-style"
section: "1"
letter: "o"
url: "/docs/linux/man/1-osm2pgsql-test-style/"
description: "osm2pgsql-test-style – osm2pgsql style testing"
---

<p>osm2pgsql-test-style – osm2pgsql style testing</p> <h2>SYNOPSIS</h2>
<pre><code>osm2pgsql-test-style [-h] [--osm2pgsql-binary OSM2PGSQL_BINARY] [--test-data-dir TEST_DATA_DIR] [--style-data-dir STYLE_DATA_DIR] [--test-db TEST_DB] [--template-test-db TEMPLATE_TEST_DB] [--keep-test-db] [--test-tablespace {yes,no,auto}] [--test-proj {yes,no,auto}] features [features ...]</code></pre><h2>DESCRIPTION</h2>
<p>Test runner for BDD-style integration tests.</p>
<p>See osm2pgsql manual for more information on osm2pgsql style testing.</p>

<dl> 
<dt><b>features</b></dt> 
<dd>Feature files or paths  </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>--osm2pgsql-binary</b> <i>OSM2PGSQL_BINARY</i></dt> 
<dd>osm2pgsql binary to use for testing (default: osm2pgsql)  </dd> 
<dt><b>--test-data-dir</b> <i>TEST_DATA_DIR</i></dt> 
<dd>(optional) directory to search for test data  </dd> 
<dt><b>--style-data-dir</b> <i>STYLE_DATA_DIR</i></dt> 
<dd>(optional) directory to search for style files  </dd> 
<dt><b>--test-db</b> <i>TEST_DB</i></dt> 
<dd>Name of database to use for testing (default: osm2pgsql-test)  </dd> 
<dt><b>--template-test-db</b> <i>TEMPLATE_TEST_DB</i></dt> 
<dd>Name of database to use for creating the template db (default: osm2pgsql-test-template)  </dd> 
<dt><b>--keep-test-db</b></dt> 
<dd>Keep the test database around after tests are done  </dd> 
<dt><b>--test-tablespace</b> <i>{yes,no,auto}</i></dt> 
<dd>Include tests requiring a tablespace  </dd> 
<dt><b>--test-proj</b> <i>{yes,no,auto}</i></dt> 
<dd>Include tests requiring the proj library</dd>
</dl> <h2>SEE ALSO</h2>
<p>* osm2pgsql website (https://osm2pgsql.org) * osm2pgsql manual (https://osm2pgsql.org/doc/manual.html)</p>
