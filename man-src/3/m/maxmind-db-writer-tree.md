---
title: "MaxMind::DB::Writer::Tree(3)"
name: "maxmind-db-writer-tree"
section: "3"
letter: "m"
url: "/docs/linux/man/3-maxmind-db-writer-tree/"
description: "MaxMind::DB::Writer::Tree – DEPRECATED Tree representing a MaxMind DB database in memory - then write it to a file"
---

<p>MaxMind::DB::Writer::Tree – DEPRECATED Tree representing a MaxMind DB database in memory - then write it to a file</p> <h2>VERSION</h2>
<p>version 0.300004</p> <h2>SYNOPSIS</h2>
<pre><code>    use MaxMind::DB::Writer::Tree;
    my %types = (
        color =&gt; 'utf8_string',
        dogs  =&gt; [ 'array', 'utf8_string' ],
        size  =&gt; 'uint16',
    );
    my $tree = MaxMind::DB::Writer::Tree-&gt;new(
        ip_version            =&gt; 6,
        record_size           =&gt; 24,
        database_type         =&gt; 'My-IP-Data',
        languages             =&gt; ['en'],
        description           =&gt; { en =&gt; 'My database of IP data' },
        map_key_type_callback =&gt; sub { $types{ $_[0] } },
    );
    $tree-&gt;insert_network(
        '8.8.8.0/24',
        {
            color =&gt; 'blue',
            dogs  =&gt; [ 'Fido', 'Ms. Pretty Paws' ],
            size  =&gt; 42,
        },
    );
    open my $fh, '&gt;:raw', '/path/to/my-ip-data.mmdb';
    $tree-&gt;write_tree($fh);</code></pre><h2>DESCRIPTION</h2>
<p>This is the main class you'll use to write MaxMind DB database files &lt;http://maxmind.github.io/MaxMind-DB/&gt;. This class represents the database in memory. Once you've created the full tree you can write to a file.</p> <h2>API</h2>
<p>This class provides the following methods:</p> <h3>MaxMind::DB::Writer::Tree-&gt;<b>new()</b></h3>
<p>This creates a new tree object. The constructor accepts the following parameters:</p>
<ul> <li>ip_version <p>The IP version for the database. It must be 4 or 6.</p> <p>This parameter is required.</p> </li> <li>record_size <p>This is the record size in <i>bits</i>. This should be one of 24, 28, 32 (in theory any number divisible by 4 up to 128 will work but the available readers all expect 24-32).</p> <p>This parameter is required.</p> </li> <li>database_type <p>This is a string containing the database type. This can be anything, really. MaxMind uses strings like &quot;GeoIP2-City&quot;, &quot;GeoIP2-Country&quot;, etc.</p> <p>This parameter is required.</p> </li> <li>languages <p>This should be an array reference of languages used in the database, like &quot;en&quot;, &quot;zh-TW&quot;, etc. This is useful as metadata for database readers and end users.</p> <p>This parameter is optional.</p> </li> <li>description <p>This is a hashref where the keys are language names and the values are descriptions of the database in that language. For example, you might have something like:</p>  <pre>    {
        en =&gt; 'My IP data',
        fr =&gt; q{Mon Data d'IP},
    }
    </pre> <p>This parameter is required.</p> </li> <li>map_key_type_callback <p>This is a subroutine reference that is called in order to determine how to store each value in a map (hash) data structure. See &quot;DATA TYPES&quot; below for more details.</p> <p>This parameter is required.</p> </li> <li>merge_record_collisions <p>By default, when an insert collides with a previous insert, the new data simply overwrites the old data where the two networks overlap.</p> <p>If this is set to true, then on a collision, the writer will merge the old data with the new data. The merge strategy employed is controlled by the &quot;merge_strategy&quot; attribute, described below.</p> <p>This parameter is optional. It defaults to false unless &quot;merge_strategy&quot; is set to something other than &quot;none&quot;.</p> <p>This parameter is deprecated. New code should just set &quot;merge_strategy&quot; directly.</p> <p><b>This parameter is deprecated. Use </b><b>&quot;merge_strategy&quot;</b><b> instead.</b></p> </li> <li>merge_strategy <p>Controls what merge strategy is employed.</p> </li>
</ul> <ul> <li>none <p>No merging will be done. &quot;merge_record_collisions&quot; must either be not set or set to false.</p> </li> <li>toplevel <p>If both data structures are hashrefs then the data from the top level keys in the new data structure are copied over to the existing data structure, potentially replacing any existing values for existing keys completely.</p> </li> <li>recurse <p>Recursively merges the new data structure with the old data structure. Hash values and array elements are either - in the case of simple values - replaced with the new values, or - in the case of complex structures - have their values recursively merged.</p> <p>For example if this data is originally inserted for an IP range:</p>  <pre>  {
      families =&gt; [ {
          husband =&gt; 'Fred',
          wife    =&gt; 'Wilma',
      }, ],
      year =&gt; 1960,
  }
    </pre> <p>And then this subsequent data is inserted for a range covered by the previous IP range:</p>  <pre>    {
        families =&gt; [ {
            wife    =&gt; 'Wilma',
            child   =&gt; 'Pebbles',
        }, {
            husband =&gt; 'Barney',
            wife    =&gt; 'Betty',
            child   =&gt; 'Bamm-Bamm',
        }, ],
        company =&gt; 'Hanna-Barbera Productions',
    }
    </pre> <p>Then querying within the range will produce the results:</p>  <pre>    {
        families =&gt; [ {
            husband =&gt; 'Fred',
            wife    =&gt; 'Wilma',    # note replaced value
            child   =&gt; 'Pebbles',
        }, {
            husband =&gt; 'Barney',
            wife    =&gt; 'Betty',
            child   =&gt; 'Bamm-Bamm',
        }, ],
        year =&gt; 1960,
        company =&gt; 'Hanna-Barbera Productions',
    }
    </pre> </li> <li>add-only-if-parent-exists <p>With this merge strategy, data will only be inserted when there is already a record for the network (or sub-network). Similarly, when merging the data record with an existing data record, no new hash or array references will be created within the data record for the new data. For instance, if the original data record is &quot;{parent_a =&quot; {sibling =&gt; 1}}&gt; and &quot;{parent_a =&quot; {child_a =&gt; 1}, parent_b =&gt; {child_b =&gt; 1}}&gt; is inserted, only &quot;child_a&quot;, not &quot;child_b&quot;, will appear in the merged record.</p> <p>This option is intended to be used when inserting data that supplements existing data but that is not independently useful.</p> </li>
</ul> <p>In all merge strategies attempting to merge two differing data structures causes an exception.</p>
<p>This parameter is optional. If &quot;merge_record_collisions&quot; is true, this defaults to &quot;toplevel&quot;; otherwise, it defaults to &quot;none&quot;.</p> <dl> 
<dt>•</dt> 
<dd>alias_ipv6_to_ipv4 <p>If this is true then the final database will map some IPv6 ranges to the IPv4 range. These ranges are:</p> </dd>
</dl> <ul> <li>::ffff:0:0/96 <p>This is the IPv4-mapped IPv6 range</p> </li> <li>2001::/32 <p>This is the Teredo range. Note that lookups for Teredo ranges will find the Teredo server's IPv4 address, not the client's IPv4.</p> </li> <li>2002::/16 <p>This is the 6to4 range</p> </li>
</ul> <p>When aliasing is enabled, insertions into the aliased locations will throw an exception. Inserting a network containing them does not throw an exception, but no information will be stored for the aliased locations.</p>
<p>To insert an IPv4 address, insert it using IPv4 notation or insert directly into ::/96.</p>
<p>Aliased nodes are <i>not</i> followed when merging nodes. Only merges into the original IPv4 location, ::/96, will be followed.</p>
<p>This parameter is optional. It defaults to false.</p> <dl> 
<dt>•</dt> 
<dd>remove_reserved_networks <p>If this is true, reserved networks may not be inserted.</p> <p>Attempts to insert these networks or any inside them will be silently ignored. Inserting a network containing them does not throw an exception, but no information will be stored for the reserved sections.</p> <p>Reserved networks that are globally routable to an individual device, such as Teredo, may still be added.</p> <p>This parameter is optional. It defaults to true.</p> </dd>
</dl> <h3>$tree-&gt;insert_network( $network, $data, $additional_args )</h3>
<p>This method expects two parameters. The first is a network in CIDR notation. The second can be any Perl data structure (except a coderef, glob, or filehandle).</p>
<p>The $data payload is encoded according to the MaxMind DB database format spec &lt;http://maxmind.github.io/MaxMind-DB/&gt;. The short overview is that anything that can be encoded in JSON can be stored in an MMDB file. It can also handle unsigned 64-bit and 128-bit integers if they are passed as Math::UInt128 objects.</p>
<p>$additional_args is a hash reference containing additional arguments that change the behavior of the insert. The following arguments are supported:</p>
<ul> <li>&quot;merge_strategy&quot; <p>When set, the tree's default merge strategy will be overridden for the insertion with this merge strategy.</p> </li> <li>&quot;force_overwrite&quot; <p>This make the merge strategy for the insert &quot;none&quot;.</p> <p><b>This option is deprecated.</b></p> </li> <li>&quot;insert_only_if_parent_exists&quot; <p>This make the merge strategy for the insert &quot;add-only-if-parent-exists&quot;.</p> <p><b>This option is deprecated.</b></p> </li>
</ul>
<p><i>Insert Order, Merging, and Overwriting</i></p>
<p>When &quot;merge_strategy&quot; is <i>none</i>, the last insert &quot;wins&quot;. This means that if you insert &quot;1.2.3.255/32&quot; and then &quot;1.2.3.0/24&quot;, the data for &quot;1.2.3.255/24&quot; will overwrite the data you previously inserted for &quot;1.2.3.255/232&quot;. On the other hand, if you insert &quot;1.2.3.255/32&quot; last, then the tree will be split so that the &quot;1.2.3.0 - 1.2.3.254&quot; range has different data than 1.2.3.255.</p>
<p>In this scenario, if you want to make sure that no data is overwritten then you need to sort your input by network prefix length.</p>
<p>When &quot;merge_strategy&quot; is not <i>none</i>, then records will be merged based on the particular strategy. For instance, the &quot;1.2.3.255/32&quot; network will end up with its data plus the data provided for the &quot;1.2.3.0/24&quot; network, while &quot;1.2.3.0 - 1.2.3.254&quot; will have the expected data. The merge strategy can be changed on a per-insert basis by using the &quot;merge_strategy&quot; argument when inserting a network as discussed above.</p> <h3>$tree-&gt;insert_range( $first_ip, $last_ip, $data, $additional_args )</h3>
<p>This method is similar to insert_network(), except that it takes an IP range rather than a network. The first parameter is the first IP address in the range. The second is the last IP address in the range. The third is a Perl data structure containing the data to be inserted. The final parameter are additional arguments, as outlined for insert_network().</p> <h3>$tree-&gt;remove_network( $network )</h3>
<p>This method removes the network from the database. It takes one parameter, the network in CIDR notation.</p> <h3>$tree-&gt;write_tree($fh)</h3>
<p>Given a filehandle, this method writes the contents of the tree as a MaxMind DB database to that filehandle.</p> <h3>$tree-&gt;iterate($object)</h3>
<p>This method iterates over the tree by calling methods on the passed object. The object must have at least one of the following three methods: &quot;process_empty_record&quot;, &quot;process_node_record&quot;, &quot;process_data_record&quot;.</p>
<p>The iteration is done in depth-first order, which means that it visits each network in order.</p>
<p>Each method on the object is called with the following position parameters:</p>
<ul> <li>The node number as a 64-bit number.</li> <li>A boolean indicating whether or not this is the right or left record for the node. True for right, false for left.</li> <li>The first IP number in the node's network as a 128-bit number.</li> <li>The prefix length for the node's network.</li> <li>The first IP number in the record's network as a 128-bit number.</li> <li>The prefix length for the record's network.</li>
</ul>
<p>If the record is a data record, the final argument will be the Perl data structure associated with the record.</p>
<p>The record's network is what matches with a given data structure for data records.</p>
<p>For node (and alias) records, the final argument will be the number of the node that this record points to.</p>
<p>For empty records, there are no additional arguments.</p> <h3>$tree-&gt;freeze_tree($filename)</h3>
<p>Given a file name, this method freezes the tree to that file. Unlike the write_tree() method, this method does write out a MaxMind DB file. Instead, it writes out something that can be quickly thawed via the &quot;MaxMind::DB::Writer::Tree-&gt;new_from_frozen_tree&quot; constructor. This is useful if you want to pass the in-memory representation of the tree between processes.</p> <h3>$tree-&gt;<b>ip_version()</b></h3>
<p>Returns the tree's IP version, as passed to the constructor.</p> <h3>$tree-&gt;<b>record_size()</b></h3>
<p>Returns the tree's record size, as passed to the constructor.</p> <h3>$tree-&gt;<b>merge_record_collisions()</b></h3>
<p>Returns a boolean indicating whether the tree will merge colliding records, as determined by the merge strategy.</p>
<p><b>This is deprecated.</b></p> <h3>$tree-&gt;<b>merge_strategy()</b></h3>
<p>Returns the merge strategy used when two records collide.</p> <h3>$tree-&gt;<b>map_key_type_callback()</b></h3>
<p>Returns the callback used to determine the type of a map's values, as passed to the constructor.</p> <h3>$tree-&gt;<b>database_type()</b></h3>
<p>Returns the tree's database type, as passed to the constructor.</p> <h3>$tree-&gt;<b>languages()</b></h3>
<p>Returns the tree's languages, as passed to the constructor.</p> <h3>$tree-&gt;<b>description()</b></h3>
<p>Returns the tree's description hashref, as passed to the constructor.</p> <h3>$tree-&gt;<b>alias_ipv6_to_ipv4()</b></h3>
<p>Returns a boolean indicating whether the tree will alias some IPv6 ranges to their corresponding IPv4 ranges when the tree is written to disk.</p> <h3>MaxMind::DB::Writer::Tree-&gt;<b>new_from_frozen_tree()</b></h3>
<p>This method constructs a tree from a file containing a frozen tree.</p>
<p>This method accepts the following parameters:</p>
<ul> <li>filename <p>The filename containing the frozen tree.</p> <p>This parameter is required.</p> </li> <li>map_key_type_callback <p>This is a subroutine reference that is called in order to determine how to store each value in a map (hash) data structure. See &quot;DATA TYPES&quot; below for more details.</p> <p>This needs to be passed because subroutine references cannot be reliably serialized and restored between processes.</p> <p>This parameter is required.</p> </li> <li>database_type <p>Override the &quot;&lt;database_type&quot;&gt; of the frozen tree. This accepts a string of the same form as the &quot;&lt;new()&quot;&gt; constructor.</p> <p>This parameter is optional.</p> </li> <li>description <p>Override the &quot;&lt;description&quot;&gt; of the frozen tree. This accepts a hashref of the same form as the &quot;&lt;new()&quot;&gt; constructor.</p> <p>This parameter is optional.</p> </li> <li>merge_strategy <p>Override the &quot;&lt;merge_strategy&quot;&gt; setting for the frozen tree.</p> <p>This parameter is optional.</p> </li>
</ul> <h3>Caveat for Freeze/Thaw</h3>
<p>The frozen tree is more or less the raw C data structures written to disk. As such, it is very much not portable, and your ability to thaw a tree on a machine not identical to the one on which it was written is not guaranteed.</p>
<p>In addition, there is no guarantee that the freeze/thaw format will be stable across different versions of this module.</p> <h2>DATA TYPES</h2>
<p>The MaxMind DB file format is strongly typed. Because Perl is not strongly typed, you will need to explicitly specify the types for each piece of data. Currently, this class assumes that your top-level data structure for an IP address will always be a map (hash). You can then provide a &quot;map_key_type_callback&quot; subroutine that will be called as the data is serialized. This callback is given a key name and is expected to return that key's data type.</p>
<p>Let's use the following structure as an example:</p>

<pre>    {
        names =&gt; {
            en =&gt; 'United States',
            es =&gt; 'Estados Unidos',
        },
        population    =&gt; 319_000_000,
        fizzle_factor =&gt; 65.7294,
        states        =&gt; [ 'Alabama', 'Alaska', ... ],
    }
</pre>
<p>Given this data structure, our &quot;map_key_type_callback&quot; might look something like this:</p>

<pre>    my %types = (
        names         =&gt; 'map',
        en            =&gt; 'utf8_string',
        es            =&gt; 'utf8_string',
        population    =&gt; 'uint32',
        fizzle_factor =&gt; 'double',
        states        =&gt; [ 'array', 'utf8_string' ],
    );
    sub {
        my $key = shift;
        return $type{$key};
    }
</pre>
<p>If the callback returns &quot;undef&quot;, the serialization code will throw an error. Note that for an array we return a 2 element arrayref where the first element is 'array' and the second element is the type of content in the array.</p>
<p>The valid types are:</p>
<ul> <li>utf8_string</li> <li>uint16</li> <li>uint32</li> <li>uint64</li> <li>uint128</li> <li>int32</li> <li>double <p>64 bits of precision.</p> </li> <li>float <p>32 bits of precision.</p> </li> <li>boolean</li> <li>map</li> <li>array</li>
</ul> <h2>SUPPORT</h2>
<p>Bugs may be submitted through &lt;https://github.com/maxmind/MaxMind-DB-Writer-perl/issues&gt;.</p> <h2>AUTHORS</h2>
<ul> <li>Olaf Alders &lt;oalders@maxmind.com&gt;</li> <li>Greg Oschwald &lt;goschwald@maxmind.com&gt;</li> <li>Dave Rolsky &lt;drolsky@maxmind.com&gt;</li> <li>Mark Fowler &lt;mfowler@maxmind.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2023 by MaxMind, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
