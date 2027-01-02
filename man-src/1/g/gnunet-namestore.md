---
title: "gnunet-namestore(1)"
name: "gnunet-namestore"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gnunet-namestore/"
description: "gnunet-namestore – manipulate GNU Name System (GNS) zone data"
---

<p><code>gnunet-namestore</code> – manipulate GNU Name System (GNS) zone data</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>gnunet-namestore</code></td> <td>[<code>-a</code> | <code>--add</code>] [<code>-c</code> <var>FILENAME</var> | <code>--config=</code><var>FILENAME</var>] [<code>-d</code> | <code>--delete</code>] [<code>-D</code> | <code>--display</code>] [<code>-e</code> <var>TIME</var> | <code>--expiration=</code><var>TIME</var>] [<code>-h</code> | <code>--help</code>] [<code>-i</code> <var>NICKNAME</var> | <code>--nick=</code><var>NICKNAME</var>] [<code>-L</code> <var>LOGLEVEL</var> | <code>--loglevel=</code><var>LOGLEVEL</var>] [<code>-m</code> | <code>--monitor</code>] [<code>-n</code> <var>NAME</var> | <code>--name=</code><var>NAME</var>] [<code>-O</code> | <code>--list-orphans</code>] [<code>-o</code> | <code>--omit-private</code>] [<code>-P</code> | <code>--purge-orphans</code>] [<code>-p</code> | <code>--public</code>] [<code>-s</code> | <code>--shadow</code>] [<code>-S</code> | <code>--from-stdin</code>] [<code>-T</code> | <code>--include-maintenance</code>] [<code>-t</code> <var>TYPE</var> | <code>--type=</code><var>TYPE</var>] [<code>-u</code> <var>URI</var> | <code>--uri=</code><var>URI</var>] [<code>-v</code> | <code>--version</code>] [<code>-V</code> <var>VALUE</var> | <code>--value=</code><var>VALUE</var>] [<code>-X</code> | <code>--purge-zone-records</code>] [<code>-z</code> <var>EGO</var> | <code>--zone=</code><var>EGO</var>] [<code>-Z</code> <var>KEY</var> | <code>--zone-to-name=</code><var>KEY</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>gnunet-namestore</code> can be used to manipulate records in a GNS zone.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-a</code> | <code>--add</code></dt> 
<dd>Desired operation is adding a record.</dd> 
<dt><code>-c</code> <var>FILENAME</var> | <code>--config=</code><var>FILENAME</var></dt> 
<dd>Use the configuration file FILENAME.</dd> 
<dt><code>-d</code> | <code>--delete</code></dt> 
<dd>Desired operation is deleting records under the given name that match the specified type (-t) and value (-V). If type or value are not specified, it means that all types (or values) should be assumed to match (and possibly multiple or all values under the given label will be deleted). Specifying a label (-n) is mandatory. Note that matching by expiration time or flags is (currently) not supported.</dd> 
<dt><code>-D</code> | <code>--display</code></dt> 
<dd>Desired operation is listing of matching records.</dd> 
<dt><code>-e</code> <var>TIME</var> | <code>--expiration=</code><var>TIME</var></dt> 
<dd>Specifies expiration time of record to add; format is relative time, i.e &quot;1 h&quot; or &quot;7 d 30 m&quot;. Supported units are &quot;ms&quot;, &quot;s&quot;, &quot;min&quot; or &quot;minutes&quot;, &quot;h&quot; (hours), &quot;d&quot; (days) and &quot;a&quot; (years).</dd> 
<dt><code>-h</code> | <code>--help</code></dt> 
<dd>Print short help on options.</dd> 
<dt><code>-i</code> <var>NICKNAME</var> | <code>--nick=</code><var>NICKNAME</var></dt> 
<dd>Set the desired NICKNAME for the zone. The nickname will be included in all (public) records and used as the suggested name for this zone.</dd> 
<dt><code>-L</code> <var>LOGLEVEL</var> | <code>--loglevel=</code><var>LOGLEVEL</var></dt> 
<dd>Use LOGLEVEL for logging. Valid values are DEBUG, INFO, WARNING and ERROR.</dd> 
<dt><code>-m</code> | <code>--monitor</code></dt> 
<dd>Monitor changes to the zone on an ongoing basis (in contrast to -D, which merely displays the current records).</dd> 
<dt><code>-n</code> <var>NAME</var> | <code>--name=</code><var>NAME</var></dt> 
<dd>Label or name of the record to add/delete/display.</dd> 
<dt><code>-O</code> | <code>--list-orphans</code></dt> 
<dd>List orphaned records.</dd> 
<dt><code>-o</code> | <code>--omit-private</code></dt> 
<dd>Filter private records. Use in combination with --display.</dd> 
<dt><code>-P</code> | <code>--purge-orphans</code></dt> 
<dd>Delete orphaned records from namestore.</dd> 
<dt><code>-p</code> | <code>--public</code></dt> 
<dd>Create a record that is public (shared with other users that know the label).</dd> 
<dt><code>-r</code> | <code>--recordline</code></dt> 
<dd>Changes the output format of zones and records to recordline.</dd> 
<dt><code>-s</code> | <code>--shadow</code></dt> 
<dd>Create a record that is a shadow record. Shadow records are only used once all other records of the same type under the same label have expired.</dd> 
<dt><code>-S</code> | <code>--from-stdin</code></dt> 
<dd>Read recordlines from stdin until EOF is encountered. The format uses : A record in a recordline follows the format <p>NAME.EGO: <br/> TYPE EXPIRATION [FLAGS] VALUE <br/> ... Multiple records may be provided for a name.</p> <p>EXPIRATION is given in microseconds without a unit (e.g. 3600000000 for 3600 seconds).</p> <p>FLAGS is a concatenation of record flags. Possible values for flags and their meaning are:</p> <p> <br/> p: Public <br/> s: Shadow <br/> S: Supplemental <br/> C: Critical <br/> r: Relative expiration</p> <p>TYPE and VALUE are used in the same way as for the &quot;-t&quot; and &quot;-V&quot; options. Example formats for recordlines can be output using the &quot;-D&quot; flag combined with &quot;--recordline&quot;. An example record set in recordline format can be found in the examples. It is possible to specify multiple record sets. Can only be used in combination with &quot;-a&quot; to add the parsed record sets. Existing record sets under names will be replaced.</p> </dd> 
<dt><code>-T</code> | <code>--include-maintenance</code></dt> 
<dd>Show maintenance records such as TOMBSTONEs. Use in combination with --display.</dd> 
<dt><code>-t</code> <var>TYPE</var> | <code>--type=</code><var>TYPE</var></dt> 
<dd>Type of the record to add/delete/display (&quot;A&quot;; &quot;AAAA&quot;; &quot;NS&quot;; &quot;PKEY&quot;; &quot;MX&quot;; etc.).</dd> 
<dt><code>-u</code> <var>URI</var> | <code>--uri=</code><var>URI</var></dt> 
<dd>Add PKEY record from gnunet://gns/-URI to our zone; the record type is always PKEY, if no expiration is given FOREVER is used</dd> 
<dt><code>-v</code> | <code>--version</code></dt> 
<dd>Print GNUnet version number.</dd> 
<dt><code>-V</code> <var>VALUE</var> | <code>--value=</code><var>VALUE</var></dt> 
<dd>Value to store or remove from the GNS zone. Specific format depends on the record type. A records expect a dotted decimal IPv4 address, AAAA records an IPv6 address, PKEY a public key in GNUnet's printable format, and CNAME and NS records should be a domain name.</dd> 
<dt><code>-X</code> | <code>--purge-zone-records</code></dt> 
<dd>Delete all records in a zone.</dd> 
<dt><code>-z</code> <var>EGO</var> | <code>--zone=</code><var>EGO</var></dt> 
<dd>Specifies the name of the ego controlling the private key for the zone. If not provided, we will attempt to use the default identity set for the &quot;namestore&quot;. Alternatively, a private key may be passed in Base32-encoding using the GNUNET_NAMESTORE_EGO_PRIVATE_KEY environment variable. The latter is useful to improve performance of tools like Ascension as it allows the command to skip IPC with the identity management subsystem.</dd> 
<dt><code>-Z</code> <var>KEY</var> | <code>--zone-to-name=</code><var>KEY</var></dt> 
<dd>Determine our GNS name for the given public key (reverse lookup of the KEY) in the given zone.</dd>
</dl> <h2>EXAMPLES</h2>
<p><code>gnunet-namestore</code> -z example -a -n www -t A -V &quot;1.2.3.4&quot; -e 1d -p</p>

<p><code>Add a public record for ego example with name www containing an IP address.</code></p>
<p><code>gnunet-namestore</code> -z example -D</p>

<p><code>Show all records for ego example</code></p><p>.</p><p><code>gnunet-namestore</code> -z example -D -r</p>

<p><code>Show all records for ego example in recordline format.</code></p>
<p><code>gnunet-namestore</code> --add --from-stdin &lt;&lt;EOF <br/> www.alice: <br/> A 3600000000 [pr] 1.2.3.4 <br/> TXT 3600000001 [pr] Hello World</p>
<p> <br/> www.bob: <br/> A 12345679000000 [pr] 4.3.2.1 <br/> EOF</p>

<p><code>Read record sets in recordline format from stdin.</code></p> <h2>SEE ALSO</h2>
<p>gnunet-gns(1), gnunet-namestore-gtk(1)</p>
<p>The full documentation for GNUnet is maintained as a Texinfo manual. If the <a href="/docs/linux/man/1-info/">info</a>(1) and gnunet programs are properly installed at your site, the command</p>

<p><code>info gnunet</code></p>
<p>should give you access to the complete handbook,</p>

<p><code>info gnunet-c-tutorial</code></p>
<p>will give you access to a tutorial for developers.</p>
<p>Depending on your installation, this information is also available in gnunet(7) and gnunet-c-tutorial(7).</p> <h2>BUGS</h2>
<p>Report bugs by using <a href="https://bugs.gnunet.org">https://bugs.gnunet.org</a> or by sending electronic mail to &lt;<a href="mailto:gnunet-developers@gnu.org">gnunet-developers@gnu.org</a>&gt;.</p>
