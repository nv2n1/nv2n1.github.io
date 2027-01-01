---

title: "uuid(1)"
name: "uuid"
section: "1"
letter: "u"
url: "/docs/linux/man/1-uuid/"
description: "uuid – generate, convert, and decode Universally Unique IDentifiers"
---

<p><code>uuid</code> – generate, convert, and decode Universally Unique IDentifiers</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>uuid</code></td> <td>[<code>-n</code> <var>count</var>] [<code>-o</code> <var>outfile</var>] [<code>-r</code>|<code>-F</code> <code>BIN</code>|<code>STR</code>|<code>SIV</code>] [<code>-v</code> <code>1</code>] [<code>-m1</code>]</td> </tr>
</table><table> <tr> <td><code>uuid</code></td> <td>[<code>-n</code> <var>count</var>] [<code>-o</code> <var>outfile</var>] [<code>-r</code>|<code>-F</code> <code>BIN</code>|<code>STR</code>|<code>SIV</code>] <code>-v</code> <code>3</code> <var>uuid</var>|<code>nil</code>|<code>max</code>|<code>ns:</code>{<code>DNS</code>|<code>URL</code>|<code>OID</code>|<code>X500</code>} <var>data</var></td> </tr>
</table><table> <tr> <td><code>uuid</code></td> <td>[<code>-n</code> <var>count</var>] [<code>-o</code> <var>outfile</var>] [<code>-r</code>|<code>-F</code> <code>BIN</code>|<code>STR</code>|<code>SIV</code>] <code>-v</code> <code>4</code></td> </tr>
</table><table> <tr> <td><code>uuid</code></td> <td>[<code>-n</code> <var>count</var>] [<code>-o</code> <var>outfile</var>] [<code>-r</code>|<code>-F</code> <code>BIN</code>|<code>STR</code>|<code>SIV</code>] <code>-v</code> <code>5</code> <var>uuid</var>|<code>nil</code>|<code>max</code>|<code>ns:</code>{<code>DNS</code>|<code>URL</code>|<code>OID</code>|<code>X500</code>} <var>data</var></td> </tr>
</table><table> <tr> <td><code>uuid</code></td> <td>[<code>-n</code> <var>count</var>] [<code>-o</code> <var>outfile</var>] [<code>-r</code>|<code>-F</code> <code>BIN</code>|<code>STR</code>|<code>SIV</code>] <code>-v</code> <code>6</code></td> </tr>
</table><table> <tr> <td><code>uuid</code></td> <td>[<code>-n</code> <var>count</var>] [<code>-o</code> <var>outfile</var>] [<code>-r</code>|<code>-F</code> <code>BIN</code>|<code>STR</code>|<code>SIV</code>] <code>-v</code> <code>7</code></td> </tr>
</table><table> <tr> <td><code>uuid</code></td> <td><code>-d</code> [<code>-o</code> <var>outfile</var>] [<code></code><code>-F</code> <code>STR</code>|<code>SIV</code>] <var>uuid</var></td> </tr>
</table><table> <tr> <td><code>uuid</code></td> <td><code>-d</code> [<code>-o</code> <var>outfile</var>] [<code>-r</code>|<code>-F</code> <code>BIN</code>|<code>STR</code>|<code>SIV</code>] <b>-</b></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>By default, generates a UUID (Universally Unique Identifier), of a version specified by <code>-v</code> (default <b>1</b>) in the canonical <code>STR</code>ing format. <br/> With <code>-d</code>, decodes <var>uuid</var> (or reads it in from the standard input stream if &quot;<b>-</b>&quot;), yielding something akin to</p> <pre>encode: STR:     92a3d3de-6bbf-11ef-9f5b-774ebb537938
        SIV:     194917928982963228599463962120788605240
decode: variant: DCE 1.1, ISO/IEC 11578:1996
        version: 1 (time and node based)
        content: time:  2024-09-05 19:46:41.491043.0 UTC
                 clock: 8027 (usually random)
                 node:  77:4e:bb:53:79:38 (local multicast)</pre><p>or</p><pre>encode: STR:     7e017d98-cecc-41f6-8030-552d23cd38e6
        SIV:     167490467173639937831846401373276813542
decode: variant: DCE 1.1, ISO/IEC 11578:1996
        version: 4 (random data based)
        content: 7E:01:7D:98:CE:CC:01:F6:00:30:55:2D:23:CD:38:E6
                 (no semantics: random data only)</pre> <p>A UUID is a 128-bit (16-byte) number whose format (method of generation) makes it very likely that it will be unique, both spatially and temporally. This makes them well-suited for identifying anything from ephemera like database queries to databases themselves.</p>
<p>The three principal <code>-F</code>ormats are:</p> <dl> 
<dt><code>STR</code>ing</dt> 
<dd><code>01234567-890a-bcde-f012-3456789abcde</code> (hexadecimal string broken up by dashes)</dd> 
<dt><code>SIV</code> (Single Integer Value)</dt> 
<dd>128-bit decimal integer</dd> 
<dt><code>BIN</code>ary or &quot;raw&quot;</dt> 
<dd>the 16 bytes of the UUID in big endian order (most significant first)</dd>
</dl> <p>UUIDs come in a few <code>-v</code>ersions:</p> <dl> 
<dt><b>1</b></dt> 
<dd>based on the current time (to the precision of 100ns), and the host's MAC address (this implementation uses the MAC address of the first NIC it finds, unless <code>-m</code>, in which case random data is substituted for the MAC)</dd> 
<dt><b>6</b></dt> 
<dd>very similar, but the most significant (slowest-changing) parts of the timestamp are stored first, which improves locality in some database applications  </dd> 
<dt><b>7</b></dt> 
<dd>contains the current <i>UNIX</i> time — versions <b>1</b> and <b>6</b> encode a UUID time which is off by like 400 years — (to the precision of 1ms), then 10 bytes of random data. <br/> <i>This version should be preferred to 1 and 6.</i>  </dd> 
<dt><b>3</b></dt> 
<dd>hashes the &quot;namespace&quot; (first argument, either a <code>STR</code>ing-format UUID or a well-known name (see below)) and the &quot;name&quot; (second argument, arbitrary data) with the <a href="/docs/linux/man/3-md5/">MD5</a>(3) digest, and uses that directly (a few branding bytes are replaced to identify the format)</dd> 
<dt><b>5</b></dt> 
<dd>the same as version <b>3</b>, but uses the first 16 bytes of the <a href="/docs/linux/man/3-sha1/">SHA1</a>(3) digest  </dd> 
<dt><b>4</b></dt> 
<dd>just random data</dd>
</dl> <p>The namespaces understood when generating version 3 and 5 UUIDs are:</p> <dl> 
<dt><var>uuid</var></dt> 
<dd>(any valid <code>STR</code>ingified UUID)</dd> 
<dt><code>nil</code></dt> 
<dd><code>00000000-0000-0000-0000-000000000000</code> — the special all-zero UUID</dd> 
<dt><code>max</code></dt> 
<dd><code>ffffffff-ffff-ffff-ffff-ffffffffffff</code> — the special all-bits-set/sorts-after-everything sentinel UUID</dd> 
<dt><code>ns:DNS</code></dt> 
<dd><code>6ba7b810-9dad-11d1-80b4-00c04fd430c8</code> — for fully-qualified domain names</dd> 
<dt><code>ns:URL</code></dt> 
<dd><code>6ba7b811-9dad-11d1-80b4-00c04fd430c8</code> — for URLs</dd> 
<dt><code>ns:OID</code></dt> 
<dd><code>6ba7b812-9dad-11d1-80b4-00c04fd430c8</code> — for ISO OIDs</dd> 
<dt><code>ns:X500</code></dt> 
<dd><code>6ba7b814-9dad-11d1-80b4-00c04fd430c8</code> — for X.500 Distinguished Names</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><code>-n</code> <var>count</var></dt> 
<dd>Generate <var>count</var> UUIDs. Defaults to <b>1</b>.</dd> 
<dt><code>-o</code> <var>outfile</var></dt> 
<dd>Write to <var>outfile</var>.</dd> 
<dt><code>-F</code> <code>BIN</code>|<code>STR</code>|<code>SIV</code></dt> 
<dd>Produce output in the given format. Defaults to <code>STR</code>.</dd> 
<dt><code>-r</code></dt> 
<dd><code>-F</code> <code>BIN</code></dd> 
<dt><code>-v</code> <code>1</code>|<code>3</code>|<code>4</code>|<code>5</code>|<code>6</code>|<code>7</code></dt> 
<dd>Version to generate. Defaults to <code>1</code>.</dd> 
<dt><code>-m</code></dt> 
<dd><code>-v</code> <code>1</code>|<code>6</code> only: ignore the current host's MAC addresses, use random data instead (this may still happen if the if a MAC can't be determined or all MACs are multicast).</dd> 
<dt><code>-1</code></dt> 
<dd><code>-v</code> <code>1</code> only, <var>count</var> &gt;1 only: generate each UUID independently. Version 1 UUIDs have a field that increases monotonically within a session; thus, for example, in <pre><code>$</code> <code></code></pre><p>uuid <code>-n</code> <var>4</var> 366ab5a3-6bc4-11ef-a31a-0026b986fdd4 366ab5ce-6bc4-11ef-a31b-0026b986fdd4 366ab5f8-6bc4-11ef-a31c-0026b986fdd4 366ab621-6bc4-11ef-a31d-0026b986fdd4 ^^^^</p> the highlighted column <i>starts</i> random, but then increments. <code>-1</code> generates each UUID de novo.  </dd> 
<dt><code>-d</code></dt> 
<dd>Decode and parse <var>uuid</var>. <code>-F</code> sets which format to <i>read</i>. <code>-F</code> <code>BIN</code> is only available when reading from the standard input stream (&quot;<b>-</b>&quot;).</dd>
</dl> <h2>EXAMPLES</h2>
<p>A web site can be uniquely identified with a version 5 (SHA-1), namespace <code>ns:DNS</code> UUID, and a web-page — <code>ns:URL</code> (note that this information cannot be extracted, and only serves as a way to avoid collisions for otherwise-identical names):</p> <pre><code>$</code> <code></code></pre><p>uuid <code>-v</code> <code>5 ns:DNS</code> <var>hinfo.network.</var>
f50b485f-ac66-591d-b95f-2c946c5a5668
<code>$</code> <code></code>uuid <code>-v</code> <code>5 ns:URL</code> <var>https://hinfo.network</var>
8cebc56f-51d0-5323-a031-1b9258de14f8
<code>$</code> <code></code>uuid <code>-d</code> <var>8cebc56f-51d0-5323-a031-1b9258de14f8</var>
encode: STR: f50b485f-ac66-591d-b95f-2c946c5a5668 SIV: 325719442146270326702531202385345926760
decode: variant: DCE 1.1, ISO/IEC 11578:1996 version: 5 (name based, SHA-1) content: F5:0B:48:5F:AC:66:09:1D:39:5F:2C:94:6C:5A:56:68 (not decipherable: truncated SHA-1 message digest only)</p>
 <pre><code>$</code> <code></code></pre><p>uuid <code>-v</code> <code>7</code>
0191c41a-9de1-7f96-b8cb-88e4348ee74c
<code>$</code> <code></code>uuid <code>-d</code> <var>0191c41a-9de1-7f96-b8cb-88e4348ee74c</var>
encode: STR: 0191c41a-9de1-7f96-b8cb-88e4348ee74c SIV: 2086088501348764349551890213853128524
decode: variant: DCE 1.1, ISO/IEC 11578:1996 version: 7 (UNIX time + random data) content: time: 2024-09-05 21:32:44.385 UTC random: 0F:96:38:CB:88:E4:34:8E:E7:4C</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-uuid/">uuid</a>(3), OSSP::<a href="/docs/linux/man/3-uuid/">uuid</a>(3)</p> <h2>STANDARDS</h2>
<p><a href="https://datatracker.ietf.org/doc/html/rfc9562">RFC 9562: Universally Unique IDentifiers (UUIDs)</a> supersedes all previous standards with an unbecoming brevity.</p>
<p>There are many Versions, but only one useful Variant.</p>
