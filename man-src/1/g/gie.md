---
title: "gie(1)"
name: "gie"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gie/"
description: "gie – The Geospatial Integrity Investigation Environment"
---

<p>gie – The Geospatial Integrity Investigation Environment</p> <h2>SYNOPSIS</h2>
<pre><code>gie [ -hovql [ args ] ] file[s]</code></pre><h2>DESCRIPTION</h2>
<p>gie, the Geospatial Integrity Investigation Environment, is a regression testing environment for the PROJ transformation library. Its primary design goal is to be able to perform regression testing of code that are a part of PROJ, while not requiring any other kind of tooling than the same C compiler already employed for compiling the library.</p> <dl> 
<dt><b>-h, --help</b></dt> 
<dd>Print usage information</dd>
</dl><dl> 
<dt><b>-o &lt;file&gt;, --output &lt;file&gt;</b></dt> 
<dd>Specify output file name</dd>
</dl><dl> 
<dt><b>-v, --verbose</b></dt> 
<dd>Verbose: Provide non-essential informational output. Repeat <b>-v</b> for more verbosity (e.g. <b>-vv</b>)</dd>
</dl><dl> 
<dt><b>-q, --quiet</b></dt> 
<dd>Quiet: Opposite of verbose. In quiet mode not even errors are reported. Only interaction is through the return code (0 on success, non-zero indicates number of FAILED tests)</dd>
</dl><dl> 
<dt><b>-l, --list</b></dt> 
<dd>List the PROJ internal system error codes</dd>
</dl><dl> 
<dt><b>--version</b></dt> 
<dd>Print version number</dd>
</dl><p>Tests for gie are defined in simple text files. Usually having the extension <b>.gie</b>. Test for gie are written in the purpose-build command language for gie. The basic functionality of the gie command language is implemented through just 3 command verbs: <b>operation</b>, which defines the PROJ operation to test, <b>accept</b>, which defines the input coordinate to read, and <b>expect</b>, which defines the result to expect.</p>
<p>A sample test file for gie that uses the three above basic commands looks like:</p> 
<pre>&lt;gie&gt;
--------------------------------------------
Test output of the UTM projection
--------------------------------------------
operation  +proj=utm  +zone=32  +ellps=GRS80
--------------------------------------------
accept     12  55
expect     691_875.632_14   6_098_907.825_05
&lt;/gie&gt;
</pre>
<p>Parsing of a gie file starts at <b>&lt;gie&gt;</b> and ends when <b>&lt;/gie&gt;</b> is reached. Anything before <b>&lt;gie&gt;</b> and after <b>&lt;/gie&gt;</b> is not considered. Test cases are created by defining an <b>operation</b> which <b>accept</b> an input coordinate and <b>expect</b> an output coordinate.</p>
<p>Because gie tests are wrapped in the <b>&lt;gie&gt;</b>/<b>&lt;/gie&gt;</b> tags it is also possible to add test cases to custom made init files. The tests will be ignore by PROJ when reading the init file with <i>+init</i> and gie ignores anything not wrapped in <b>&lt;gie&gt;</b>/<b>&lt;/gie&gt;</b>.</p>
<p>gie tests are defined by a set of commands like <b>operation</b>, <b>accept</b> and <b>expect</b> in the example above. Together the commands make out the gie command language. Any line in a gie file that does not start with a command is ignored. In the example above it is seen how this can be used to add comments and styling to gie test files in order to make them more readable as well as documenting what the purpose of the various tests are.</p>
<p>Below the gie command language is explained in details.</p> <h2>EXAMPLES</h2> <dl> 
<dt>1.</dt> 
<dd>Run all tests in a file with all debug information turned on</dd>
</dl>
<pre>gie -vvvv corner-cases.gie
</pre>
<dl> 
<dt>2.</dt> 
<dd>Run all tests in several files</dd>
</dl>
<pre>gie foo bar
</pre>
<h2>GIE COMMAND LANGUAGE</h2> <dl> 
<dt><b>operation &lt;+args&gt;</b></dt> 
<dd>Define a PROJ operation to test. Example:</dd>
</dl> 
<pre>operation proj=utm zone=32 ellps=GRS80
# test 4D function
accept    12 55 0 0
expect    691875.63214  6098907.82501  0  0
# test 2D function
accept    12 56
expect    687071.4391   6210141.3267
</pre>
<dl> 
<dt><b>accept &lt;x y [z [t]]&gt;</b></dt> 
<dd>Define the input coordinate to read. Takes test coordinate. The coordinate can be defined by either 2, 3 or 4 values, where the first two values are the x- and y-components, the 3rd is the z-component and the 4th is the time component. The number of components in the coordinate determines which version of the operation is tested (2D, 3D or 4D). Many coordinates can be accepted for one <b>operation</b>. For each <b>accept</b> an accompanying <b>expect</b> is needed. <p>Note that gie accepts the underscore (<b>_</b>) as a thousands separator. It is not required (in fact, it is entirely ignored by the input routine), but it significantly improves the readability of the very long strings of numbers typically required in projected coordinates.</p> <p>See <b>operation</b> for an example.</p> </dd>
</dl><dl> 
<dt><b>expect &lt;x y [z [t]]&gt; | &lt;error code&gt;</b></dt> 
<dd>Define the expected coordinate that will be returned from accepted coordinate passed though an operation. The expected coordinate can be defined by either 2, 3 or 4 components, similarly to <b>accept</b>. Many coordinates can be expected for one <b>operation</b>. For each <b>expect</b> an accompanying <b>accept</b> is needed. <p>See <b>operation</b> for an example.</p> <p>In addition to expecting a coordinate it is also possible to expect a PROJ error code in case an operation can't be created. This is useful when testing that errors are caught and handled correctly. Below is an example of that tests that the pipeline operator fails correctly when a non-invertible pipeline is constructed.</p> </dd>
</dl> 
<pre>operation   proj=pipeline step
            proj=urm5 n=0.5 inv
expect      failure pjd_err_malformed_pipeline
</pre>
<p>See <b>gie --list</b> for a list of error codes that can be expected.</p><dl> 
<dt><b>tolerance &lt;tolerance&gt;</b></dt> 
<dd>The <b>tolerance</b> command controls how much accepted coordinates can deviate from the expected coordinate. This is handy to test that an operation meets a certain numerical tolerance threshold. Some operations are expected to be accurate within millimeters where others might only be accurate within a few meters. <b>tolerance</b> should</dd>
</dl> 
<pre>operation       proj=merc
# test coordinate as returned by ```echo 12 55 | proj +proj=merc``
tolerance       1 cm
accept          12 55
expect          1335833.89 7326837.72
# test that the same coordinate with a 50 m false easting as determined
# by ``echo 12 55 |proj +proj=merc +x_0=50`` is still within a 100 m
# tolerance of the unaltered coordinate from proj=merc
tolerance       100 m
accept          12 55
expect          1335883.89  7326837.72
</pre>
<p>The default tolerance is 0.5 mm. See <b>proj -lu</b> for a list of possible units.</p><dl> 
<dt><b>roundtrip &lt;n&gt; &lt;tolerance&gt;</b></dt> 
<dd>Do a roundtrip test of an operation. <b>roundtrip</b> needs a <b>operation</b> and a <b>accept</b> command to function. The accepted coordinate is passed to the operation first in it's forward mode, then the output from the forward operation is passed back to the inverse operation. This procedure is done <b>n</b> times. If the resulting coordinate is within the set tolerance of the initial coordinate, the test is passed. <p>Example with the default 100 iterations and the default tolerance:</p> </dd>
</dl> 
<pre>operation       proj=merc
accept          12 55
roundtrip
</pre>
<p>Example with count and default tolerance:</p> 
<pre>operation       proj=merc
accept          12 55
roundtrip       10000
</pre>
<p>Example with count and tolerance:</p> 
<pre>operation       proj=merc
accept          12 55
roundtrip       10000 5 mm
</pre>
<dl> 
<dt><b>direction &lt;direction&gt;</b></dt> 
<dd>The <b>direction</b> command specifies in which direction an operation is performed. This can either be <b>forward</b> or <b>inverse</b>. An example of this is seen below where it is tested that a symmetrical transformation pipeline returns the same results in both directions.</dd>
</dl> 
<pre>operation proj=pipeline zone=32 step
          proj=utm  ellps=GRS80 step
          proj=utm  ellps=GRS80 inv
tolerance 0.1 mm
accept 12 55 0 0
expect 12 55 0 0
# Now the inverse direction (still same result: the pipeline is symmetrical)
direction inverse
expect 12 55 0 0
</pre>
<p>The default direction is &quot;forward&quot;.</p><dl> 
<dt><b>ignore &lt;error code&gt;</b></dt> 
<dd>This is especially useful in test cases that rely on a grid that is not guaranteed to be available. Below is an example of that situation.</dd>
</dl> 
<pre>operation proj=hgridshift +grids=nzgd2kgrid0005.gsb ellps=GRS80
tolerance 1 mm
ignore    pjd_err_failed_to_load_grid
accept    172.999892181021551 -45.001620431954613
expect    173                 -45
</pre>
<p>See <b>gie --list</b> for a list of error codes that can be ignored.</p><dl> 
<dt><b>require_grid &lt;grid_name&gt;</b></dt> 
<dd>Checks the availability of the grid &lt;grid_name&gt;. If it is not found, then all <b>accept</b>/<b>expect</b> pairs until the next <b>operation</b> will be skipped. <b>require_grid</b> can be repeated several times to specify several grids whose presence is required.</dd>
</dl><dl> 
<dt><b>echo &lt;text&gt;</b></dt> 
<dd>Add user defined text to the output stream. See the example below.</dd>
</dl> 
<pre>&lt;gie&gt;
echo ** Mercator projection tests **
operation +proj=merc
accept  0   0
expect  0   0
&lt;/gie&gt;
</pre>
<p>which returns</p> 
<pre>-------------------------------------------------------------------------------
Reading file 'test.gie'
** Mercator projection test **
-------------------------------------------------------------------------------
total:  1 tests succeeded,  0 tests skipped,  0 tests failed.
-------------------------------------------------------------------------------
</pre>
<dl> 
<dt><b>skip</b></dt> 
<dd>Skip any test after the first occurrence of <b>skip</b>. In the example below only the first test will be performed. The second test is skipped. This feature is mostly relevant for debugging when writing new test cases.</dd>
</dl> 
<pre>&lt;gie&gt;
operation proj=merc
accept  0   0
expect  0   0
skip
accept  0   1
expect  0   110579.9
&lt;/gie&gt;
</pre>
<h2>STRICT MODE</h2>
<p>Added in version 7.1.</p>

<p>A stricter variant of normal gie syntax can be used by wrapping gie commands between <b>&lt;gie-strict&gt;</b> and <b>&lt;/gie-strict&gt;</b>. In strict mode, comment lines must start with a sharp character. Unknown commands will be considered as an error. A command can still be split on several lines, but intermediate lines must end with the space character followed by backslash to mark the continuation.</p> 
<pre>&lt;gie-strict&gt;
# This is a comment. The following line with multiple repeated characters too
-------------------------------------------------
# A command on several lines must use &quot; \&quot; continuation
operation proj=hgridshift +grids=nzgd2kgrid0005.gsb \
          ellps=GRS80
tolerance 1 mm
ignore    pjd_err_failed_to_load_grid
accept    172.999892181021551 -45.001620431954613
expect    173                 -45
&lt;/gie-strict&gt;
</pre>
<h2>BACKGROUND</h2>
<p>More importantly than being an acronym for &quot;Geospatial Integrity Investigation Environment&quot;, gie were also the initials, user id, and USGS email address of Gerald Ian Evenden (1935--2016), the geospatial visionary, who, already in the 1980s, started what was to become the PROJ of today.</p>
<p>Gerald's clear vision was that map projections are <i>just special functions</i>. Some of them rather complex, most of them of two variables, but all of them <i>just special functions</i>, and not particularly more special than the <b>sin()</b>, <b>cos()</b>, <b>tan()</b>, and <b>hypot()</b> already available in the C standard library.</p>
<p>And hence, according to Gerald, <i>they should not be particularly much harder</i> <i>to use</i>, for a programmer, than the <b>sin()</b>'s, <b>tan()</b>'s and <b>hypot()</b>'s so readily available.</p>
<p>Gerald's ingenuity also showed in the implementation of the vision, where he devised a comprehensive, yet simple, system of key-value pairs for parameterising a map projection, and the highly flexible <b>PJ</b> struct, storing run-time compiled versions of those key-value pairs, hence making a map projection function call, <b>pj_fwd(PJ, point)</b>, as easy as a traditional function call like <b>hypot(x,y)</b>.</p>
<p>While today, we may have more formally well defined metadata systems (most prominent the OGC WKT2 representation), nothing comes close being as easily readable (&quot;human compatible&quot;) as Gerald's key-value system. This system in particular, and the PROJ system in general, was Gerald's great gift to anyone using and/or communicating about geodata.</p>
<p>It is only reasonable to name a program, keeping an eye on the integrity of the PROJ system, in honour of Gerald.</p>
<p>So in honour, and hopefully also in the spirit, of Gerald Ian Evenden (1935--2016), this is the Geospatial Integrity Investigation Environment.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-proj/">proj</a>(1)</b>, <b><a href="/docs/linux/man/1-cs2cs/">cs2cs</a>(1)</b>, <b>cct(1)</b>, <b><a href="/docs/linux/man/1-geod/">geod</a>(1)</b>, <b>projinfo(1)</b>, <b>projsync(1)</b></p> <h2>BUGS</h2>
<p>A list of known bugs can be found at &lt;https://github.com/OSGeo/PROJ/issues&gt; where new bug reports can be submitted to.</p> <h2>HOME PAGE</h2>
<p>&lt;https://proj.org/&gt;</p> <h2>Author</h2>
<p>Thomas Knudsen</p> <h2>Copyright</h2>
<p>1983-2026, PROJ contributors</p>
