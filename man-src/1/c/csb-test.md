---
title: "csb-test(1)"
name: "csb-test"
section: "1"
letter: "c"
url: "/docs/linux/man/1-csb-test/"
description: "csb-test – CSB Test Runner Console"
---

<p>csb-test – CSB Test Runner Console</p> <h2>DESCRIPTION</h2>
<p>usage: csb-test [-h] [-t {unit,functional,custom,any,regression}]</p>
<dl> 
 
<dd>[-v VERBOSITY] [-u] [-g GENERATED_RESOURCES] [namespaces [namespaces ...]]</dd>
</dl>
<p>CSB Test Runner Console.</p> <h3>positional arguments:</h3>
<dl> 
<dt>namespaces</dt> 
<dd>An optional list of CSB test dotted namespaces, from which to load tests. '__main__' and '.' are interpreted as the current module. If a namespace ends with an asterisk '.*', all sub-packages will be scanned as well. Examples: &quot;csb.test.cases.bio.*&quot; &quot;csb.test.cases.bio.io&quot; &quot;csb.test.cases.bio.utils&quot; &quot;.&quot;)</dd>
</dl> <h3>optional arguments:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-t</b> {unit,functional,custom,any,regression}, <b>--type</b> {unit,functional,custom,any,regression}</dt> 
<dd>Type of tests to load from each namespace (default=any)</dd> 
<dt><b>-v</b> VERBOSITY, <b>--verbosity</b> VERBOSITY</dt> 
<dd>Verbosity level passed to unittest.TextTestRunner (default=1).</dd> 
<dt><b>-u</b>, <b>--update-files</b></dt> 
<dd>Force update of the test pickles in <i>/usr/lib/python3/dist-packages/csb/test/data</i></dd> 
<dt><b>-g</b> GENERATED_RESOURCES, <b>--generated-resources</b> GENERATED_RESOURCES</dt> 
<dd>Generate, store and load additional test resources in this directory (default=/usr/lib/python3/distpackages/csb/test/data)</dd>
</dl> <h2>AUTHOR</h2>
<p>This manpage was written by Andreas Tille for the Debian distribution and can be used for any other usage of the program.</p>
