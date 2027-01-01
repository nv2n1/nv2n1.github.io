---
title: "nbdinfo(1)"
name: "nbdinfo"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbdinfo/"
description: "nbdinfo – display information and metadata about NBD servers and exports"
---

<p>nbdinfo – display information and metadata about NBD servers and exports</p> <h2>SYNOPSIS</h2>
<pre><code> nbdinfo [--json] NBD</code></pre><p>"NBD" is an NBD URI or subprocess:</p><pre><code> NBD := nbd://... | nbd+unix:// (or other URI formats)
      | [ CMD ARGS ... ]
 nbdinfo --size [--json] NBD
 nbdinfo --uri [--json] NBD
 nbdinfo --is read-only|rotational NBD
 nbdinfo --isnt read-only|rotational NBD
 nbdinfo --can cache|connect|... NBD
 nbdinfo --cannot cache|connect|... NBD
 nbdinfo --map [--totals] [--json] NBD
 nbdinfo -L|--list [--json] NBD
 nbdinfo --help
 nbdinfo --version</code></pre><h2>DESCRIPTION</h2>
<p>nbdinfo displays information and metadata about an NBD server.</p>
<p>The single required parameter can be the NBD URI of the server (see https://github.com/NetworkBlockDevice/nbd/blob/master/doc/uri.md):</p>

<pre> $ nbdinfo nbd://localhost
 protocol: newstyle-fixed without TLS, using structured packets
 export=&quot;&quot;:
         export-size: 1048576 (1M)
         content: data
         uri: nbd://localhost:10809/
         is_rotational: false
         is_read_only: false
         can_cache: true
         can_df: true
         can_fast_zero: true
         can_flush: true
         can_fua: true
         can_multi_conn: true
         can_trim: true
         can_zero: true
         block_size_minimum: 1
         block_size_preferred: 4096 (4K)
         block_size_maximum: 33554432 (32M)
</pre>
<p>For an NBD server on a local Unix domain socket you would use a command such as this (with similar output to above):</p>

<pre> $ nbdinfo &quot;nbd+unix:///?socket=/tmp/unixsock&quot;
</pre>
<p>Or you can run the NBD server as a subprocess (see section &quot;Subprocess&quot; below):</p>

<pre> $ nbdinfo -- [ qemu-nbd -r -f qcow2 file.qcow2 ]
</pre> <h3>JSON output</h3>
<p>To display the output as JSON (eg. for scripting with <b><a href="/docs/linux/man/1-jq/">jq</a></b>(1)) add the <i>--json</i> parameter:</p>

<pre> $ nbdinfo --json nbd://localhost | jq .
 {
   &quot;protocol&quot;: &quot;newstyle-fixed&quot;,
   &quot;TLS&quot;: false,
   &quot;structured&quot;: true,
   &quot;extended&quot;: false,
   &quot;exports&quot;: [
     {
       &quot;export-name&quot;: &quot;&quot;,
       &quot;content&quot;: &quot;DOS/MBR boot sector; partition 1 : ID=0xc, start-CHS (0x3ff,254,63), end-CHS (0x3ff,254,63), startsector 2048, 4148704 sectors&quot;,
       &quot;uri&quot;: &quot;nbd://localhost:10809/&quot;,
       &quot;is_rotational&quot;: false,
       &quot;is_read_only&quot;: true,
       &quot;can_cache&quot;: true,
       &quot;can_df&quot;: true,
       &quot;can_fast_zero&quot;: false,
       &quot;can_flush&quot;: false,
       &quot;can_fua&quot;: false,
       &quot;can_multi_conn&quot;: true,
       &quot;can_trim&quot;: false,
       &quot;can_zero&quot;: false,
       &quot;block_size_minimum&quot;: 1,
       &quot;block_size_preferred&quot;: 4096,
       &quot;block_size_maximum&quot;: 33554432,
       &quot;export-size&quot;: 2125119488,
       &quot;export-size-str&quot;: &quot;2075312K&quot;
     }
   ]
 }
</pre> <h3>Size</h3>
<p>To display only the size in bytes of the NBD export (useful for scripting) use the <i>--size</i> parameter:</p>

<pre> $ nbdinfo --size nbd://localhost
 1048576
</pre>

<pre> $ nbdinfo --size [ nbdkit null 1M ]
 1048576
</pre> <h3>URI</h3>
<p>To display the canonical URI:</p>

<pre> $ nbdinfo --uri nbd://localhost
 nbd://localhost:10809/
</pre> <h3>Test for flags</h3>
<p>Use one of the <i>--can</i>, <i>--is</i> or <i>--has</i> options below to test NBD flags. The command does not print anything. Instead it exits with success (exit code 0) if true, or failure (exit code 2) if false. (Other exit codes indicate an error querying the flag).</p>
<p><i>--cannot</i>, <i>--isnt</i> and <i>--hasnt</i> negate the test.</p>
<p>You can use it in shell scripts like this:</p>

<pre> if nbdinfo --is read-only nbd://localhost ||
    nbdinfo --cannot trim nbd://localhost
 then
     error &quot;the device must support writing and trimming&quot;
 fi
</pre>
<dl> 
<dt>nbdinfo --is read-only URI</dt> 
<dd>Test if the server export is read-only.</dd> 
<dt>nbdinfo --can write URI</dt> 
<dd>For convenience this is the opposite of <i>--is read-only</i>.</dd> 
<dt>nbdinfo --can read URI</dt> 
<dd>All NBD servers must support read, so this always exits with success (unless there is a failure connecting to the URI).</dd> 
<dt>nbdinfo --can connect URI</dt> 
<dd>Test if we can connect to the NBD URI. This tests the NBD handshake as far as NBD options processing, but does not guarantee that the export can be opened.</dd> 
<dt>nbdinfo --is tls URI</dt> 
<dd>Test if the NBD URI connection is using TLS.</dd> 
<dt>nbdinfo --has structured-reply URI</dt> 
<dd>Test if server has support for structured replies (a prerequisite for supporting block status commands).</dd> 
<dt>nbdinfo --has extended-headers URI</dt> 
<dd>Test if server supports extended headers (a prerequisite for supporting 64-bit commands; implies structured replies as well).</dd> 
<dt>nbdinfo --is rotational URI</dt> 
<dd>Test if the server export is backed by something which behaves like a rotating disk: accessing nearby blocks may be faster than random access and requests should be sorted to improve performance. Many servers do not or cannot report this accurately.</dd> 
<dt>nbdinfo --can block-status-payload URI</dt> 
<dd>Test if the server export has support for passing a client payload to limit the response to a block status command.</dd> 
<dt>nbdinfo --can cache URI</dt> 
 
<dt>nbdinfo --can df URI</dt> 
 
<dt>nbdinfo --can fast-zero URI</dt> 
 
<dt>nbdinfo --can flush URI</dt> 
 
<dt>nbdinfo --can fua URI</dt> 
 
<dt>nbdinfo --can multi-conn URI</dt> 
 
<dt>nbdinfo --can trim URI</dt> 
 
<dt>nbdinfo --can zero URI</dt> 
<dd>Test other properties of the NBD server export.</dd>
</dl>
<p>In fact <i>--can</i>/<i>--is</i>/<i>--has</i>, and <i>--cannot</i>/<i>--isnt</i>/<i>--hasnt</i> are synonyms, you can use them interchangeably.</p> <h3>Map</h3>
<p>To show a map of which areas of the disk are allocated and sparse, use the <i>--map</i> option:</p>

<pre> $ nbdinfo --map nbd://localhost/
       0  1048576  0  data
 1048576  1048576  3  hole,zero
</pre>
<p>The fields are: start, size, type, description (optional).</p>
<p>The type field is an integer showing the raw value from the NBD protocol. For some maps nbdinfo knows how to translate the type into a printable description.</p>
<p>To get parseable JSON output, add <i>--json</i>:</p>

<pre> $ nbdinfo --map --json nbd://localhost/
 [{ &quot;offset&quot;: 0, &quot;length&quot;: 1048576,
    &quot;type&quot;: 0, &quot;description&quot;: &quot;data&quot; },
  { &quot;offset&quot;: 1048576, &quot;length&quot;: 1048576,
    &quot;type&quot;: 3, &quot;description&quot;: &quot;hole,zero&quot; }]
</pre>
<p>By default this shows the &quot;base:allocation&quot; map, but you can show other maps too:</p>

<pre> $ nbdinfo --map=qemu:dirty-bitmap:bitmap nbd://localhost/
 0  1048576  1  dirty
</pre>
<p>For more information on NBD maps, see <i>Metadata querying</i> in the NBD protocol.</p> <h3>Map totals</h3>
<p>Using <i>--map --totals</i> performs the same operation as <i>--map</i> but displays a summary of the total size of each type of allocation, in bytes and as a percentage (of the virtual size of the export). This is useful for estimating how much real storage is used on the server, or might be required when copying a sparse image with <b>nbdcopy</b>(1).</p>
<p>In the example below, half (50.0%) of the disk is allocated data and half is unallocated:</p>

<pre> $ nbdinfo --map --totals nbd://localhost/
 1048576  50.0%  0  data
 1048576  50.0%  3  hole,zero
</pre>
<p>The fields are: total size in bytes, percentage of the virtual size, type, description (optional).</p>
<p>You can also get the same information in parseable form using <i>--json</i>:</p>

<pre> $ nbdinfo --map --totals --json nbd://localhost/
 [{ &quot;size&quot;: 1048576, &quot;percent&quot;: 50,
    &quot;type&quot;: 0, &quot;description&quot;: &quot;data&quot; },
  { &quot;size&quot;: 1048576, &quot;percent&quot;: 50,
    &quot;type&quot;: 3, &quot;description&quot;: &quot;hole,zero&quot; }]
</pre>
<p>As with the <i>--map</i> option, by default this shows the &quot;base:allocation&quot; map, but you can show the summary for other maps.</p> <h3>List all exports</h3>
<p>To list all the exports available on an NBD server use the <i>--list</i> (<i>-L</i>) option. To get parseable JSON output, add <i>--json</i>.</p>
<p>For example:</p>

<pre> $ nbdkit file dir=. --run 'nbdinfo --list &quot;$uri&quot;'
 protocol: newstyle-fixed without TLS
 export=&quot;Fedora-Workstation-Live-x86_64-29-1.2.iso&quot;:
     export-size: 1931476992 (1842M)
     uri: nbd://localhost:10809/Fedora-Workstation-Live-x86_64-29-1.2.iso
     [...]
 export=&quot;debian-10.4.0-amd64-DVD-1.iso&quot;:
     export-size: 3955556352 (3862848K)
     uri: nbd://localhost:10809/debian-10.4.0-amd64-DVD-1.iso
     [...]
</pre> <h3>Subprocess</h3>
<p>nbdinfo can also run an NBD server as a subprocess. This requires an NBD server which understands systemd socket activation, such as <b><a href="/docs/linux/man/8-qemu-nbd/">qemu-nbd</a></b>(8) or <b>nbdkit</b>(1). All the usual nbdinfo modes can be used.</p>
<p>For example, to give general information or display the map of a qcow2 file:</p>

<pre> nbdinfo -- [ qemu-nbd -r -f qcow2 file.qcow2 ]
</pre>

<pre> nbdinfo --map -- [ qemu-nbd -r -f qcow2 file.qcow2 ]
</pre>
<p>Note that &quot;[ ... ]&quot; are separate parameters, and must be surrounded by spaces. &quot;--&quot; separates nbdinfo parameters from subprocess parameters.</p> <h3>Alternative tools</h3>
<p>You could use &quot;qemu-img info&quot; (see <b><a href="/docs/linux/man/1-qemu-img/">qemu-img</a></b>(1)) to query a single export from an NBD server. &quot;qemu-nbd -L&quot; (see <b><a href="/docs/linux/man/8-qemu-nbd/">qemu-nbd</a></b>(8)) can list NBD exports. <b>nbdsh</b>(1) or the <b>libnbd</b>(3) API can be used for more complex queries.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Display brief command line help and exit.</dd> 
<dt><b>--can block-status-payload</b></dt> 
 
<dt><b>--can cache</b></dt> 
 
<dt><b>--can connect</b></dt> 
 
<dt><b>--can df</b></dt> 
 
<dt><b>--can fast-zero</b></dt> 
 
<dt><b>--can flush</b></dt> 
 
<dt><b>--can fua</b></dt> 
 
<dt><b>--can multi-conn</b></dt> 
 
<dt><b>--can read</b></dt> 
 
<dt><b>--can trim</b></dt> 
 
<dt><b>--can write</b></dt> 
 
<dt><b>--can zero</b></dt> 
<dd>Test properties of the NBD server export. The command does not print anything. Instead it exits with success (exit code 0) if true, or failure (exit code 2) if false. (Other exit codes indicate an error querying the flag). <p>For further information see the NBD protocol and the following libnbd functions: <b>nbd_can_block_status_payload</b>(3), <b>nbd_can_cache</b>(3), <b>nbd_can_df</b>(3), <b>nbd_can_fast_zero</b>(3), <b>nbd_can_flush</b>(3), <b>nbd_can_fua</b>(3), <b>nbd_can_multi_conn</b>(3), <b>nbd_can_trim</b>(3), <b>nbd_can_zero</b>(3), <b>nbd_is_read_only</b>(3).</p> </dd> 
<dt><b>--cannot</b> flag</dt> 
<dd>Test the negation of flag.</dd> 
<dt><b>--color</b></dt> 
 
<dt><b>--colour</b></dt> 
 
<dt><b>--no-color</b></dt> 
 
<dt><b>--no-colour</b></dt> 
<dd>Enable or disable ANSI colours in output. By default we use colours if the output seems to be a terminal, and disable them if not.</dd> 
<dt><b>--content</b></dt> 
 
<dt><b>--no-content</b></dt> 
<dd>Mostly the information displayed comes from the metadata sent by the NBD server during the handshake. However nbdinfo also downloads a small amount of data from the beginning of the export to try to probe the content with <b><a href="/docs/linux/man/1-file/">file</a></b>(1). <p>When <i>not</i> using <i>--list</i>, the default is <i>--content</i>, ie. probing the content. To prevent content probing, use <i>--no-content</i>.</p> <p>When using <i>--list</i>, the default is <i>--no-content</i> (since downloading from each export is expensive). To enable content probing use <i>--list --content</i>.</p> </dd> 
<dt><b>--has extended-headers</b></dt> 
 
<dt><b>--has structured-reply</b></dt> 
<dd>Test properties of the NBD server connection. The command does not print anything. Instead it exits with success (exit code 0) if true, or failure (exit code 2) if false. (Other exit codes indicate an error querying the flag). <p>For further information see the NBD protocol and the following libnbd functions: <b>nbd_get_extended_headers_negotiated</b>(3), <b>nbd_get_structured_replies_negotiated</b>(3).</p> </dd> 
<dt><b>--hasnt</b> flag</dt> 
<dd>Test the negation of flag.</dd> 
<dt><b>--is read-only</b></dt> 
 
<dt><b>--is rotational</b></dt> 
 
<dt><b>--is tls</b></dt> 
<dd>Test if the NBD server export is read-only and rotational, or whether the connection itself is using TLS. The command does not print anything. Instead it exits with success (exit code 0) if true, or failure (exit code 2) if false. (Other exit codes indicate an error querying the flag). <p>For further information see the NBD protocol and the following libnbd functions: <b>nbd_is_read_only</b>(3), <b>nbd_is_rotational</b>(3), <b>nbd_get_tls_negotiated</b>(3).</p> </dd> 
<dt><b>--isnt</b> flag</dt> 
<dd>Test the negation of flag.</dd> 
<dt><b>--json</b></dt> 
<dd>The output is displayed in JSON format.</dd> 
<dt><b>-L</b></dt> 
 
<dt><b>--list</b></dt> 
<dd>List all the exports on an NBD server. The export name in the NBD URI is ignored.</dd> 
<dt><b>--map</b></dt> 
 
<dt><b>--map=</b>MAP</dt> 
<dd>Display the map (usually whether parts of the disk are allocated or sparse) of the given export. This displays the &quot;base:allocation&quot; map by default, you can choose a different map with the optional parameter. <p>See the &quot;Map&quot; section above.</p> </dd> 
<dt><b>--map</b> <b>--totals</b></dt> 
 
<dt><b>--map=</b>MAP <b>--totals</b></dt> 
<dd>The same as <i>--map</i>, but displays a summary of the total size of each type of allocation. <p>See the &quot;Map totals&quot; section above.</p> </dd> 
<dt><b>--size</b></dt> 
<dd>Display only the size in bytes of the export.</dd> 
<dt><b>--uri</b></dt> 
<dd>Display only the canonical URI. If combined with <i>--json</i> then the output is a JSON-quoted string.</dd> 
<dt><b>-V</b></dt> 
 
<dt><b>--version</b></dt> 
<dd>Display the package name and version and exit.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>libnbd</b>(3), <b>nbdcopy</b>(1), <b>nbddiscard</b>(1), <b>nbddump</b>(1), <b>nbdfuse</b>(1), <b>nbdsh</b>(1), <b>nbdublk</b>(1), <b>nbdzero</b>(1), <b><a href="/docs/linux/man/1-file/">file</a></b>(1), <b><a href="/docs/linux/man/1-jq/">jq</a></b>(1), <b><a href="/docs/linux/man/1-qemu-img/">qemu-img</a></b>(1), <b><a href="/docs/linux/man/8-qemu-nbd/">qemu-nbd</a></b>(8).</p> <h2>AUTHORS</h2>
<p>Richard W.M. Jones</p>
<p>Eric Blake</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.</p>
<p>You should have received a copy of the GNU Lesser General Public License along with this library; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA</p>
