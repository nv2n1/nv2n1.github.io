---
title: "Test::Lintian::Prepare(3)"
name: "test-lintian-prepare"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-lintian-prepare/"
description: "Test::Lintian::Prepare – routines to prepare the work directories"
---

<p>Test::Lintian::Prepare -- routines to prepare the work directories</p> <h2>SYNOPSIS</h2>
<pre><code>  use Test::Lintian::Prepare qw(prepare);</code></pre><h2>DESCRIPTION</h2>
<p>The routines in this module prepare the work directories in which the tests are run. To do so, they use the specifications in the test set.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>prepare(SPEC_PATH, SOURCE_PATH, TEST_SET, REBUILD)</dt> 
<dd>Populates a work directory SOURCE_PATH with data from the test located in SPEC_PATH. The optional parameter REBUILD forces a rebuild if true.</dd> 
<dt>filleval(SPEC_PATH, EVAL_PATH, TEST_SET, REBUILD)</dt> 
<dd>Populates a evaluation directory EVAL_PATH with data from the test located in SPEC_PATH. The optional parameter REBUILD forces a rebuild if true.</dd> 
<dt>combine_fields</dt> 
 
<dt>deb822_section_to_hash</dt> 
 
<dt>write_hash_to_deb822_section</dt> 
 
<dt>fill_hash_from_hash</dt> 

</dl> <h2>AUTHOR</h2>
<p>Originally written by Felix Lechner &lt;felix.lechner@lease-up.com&gt; for Lintian.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-lintian/">lintian</a></b>(1)</p>
