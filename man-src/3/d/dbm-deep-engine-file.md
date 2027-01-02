---
title: "DBM::Deep::Engine::File(3)"
name: "dbm-deep-engine-file"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbm-deep-engine-file/"
description: "DBM::Deep::Engine::File – engine for use with DBM::Deep::Storage::File"
---

<p>DBM::Deep::Engine::File – engine for use with DBM::Deep::Storage::File</p> <h2>PURPOSE</h2>
<p>This is the engine for use with DBM::Deep::Storage::File.</p> <h2>EXTERNAL METHODS</h2> <h3><b>new()</b></h3>
<p>This takes a set of args. These args are described in the documentation for &quot;new&quot; in DBM::Deep.</p> <h2>INTERNAL METHODS</h2>
<p>The following methods are internal-use-only to DBM::Deep::Engine::File.</p> <h3><b>read_txn_slots()</b></h3>
<p>This takes no arguments.</p>
<p>This will return an array with a 1 or 0 in each slot. Each spot represents one available transaction. If the slot is 1, that transaction is taken. If it is 0, the transaction is available.</p> <h3>write_txn_slots( @slots )</h3>
<p>This takes an array of 1's and 0's. This array represents the transaction slots returned by &quot;<b>read_txn_slots()</b>&quot;. In other words, the following is true:</p>

<pre>  @x = read_txn_slots( write_txn_slots( @x ) );
</pre>
<p>(With the obviously missing object referents added back in.)</p> <h3><b>get_running_txn_ids()</b></h3>
<p>This takes no arguments.</p>
<p>This will return an array of taken transaction IDs. This wraps &quot;<b>read_txn_slots()</b>&quot;.</p> <h3>get_txn_staleness_counter( $trans_id )</h3>
<p>This will return the staleness counter for the given transaction ID. Please see &quot;STALENESS&quot; in DBM::Deep::Engine for more information.</p> <h3>inc_txn_staleness_counter( $trans_id )</h3>
<p>This will increment the staleness counter for the given transaction ID. Please see &quot;STALENESS&quot; in DBM::Deep::Engine for more information.</p> <h3><b>get_entries()</b></h3>
<p>This takes no arguments.</p>
<p>This returns a list of all the sectors that have been modified by this transaction.</p> <h3>add_entry( $trans_id, $location )</h3>
<p>This takes a transaction ID and a file location and marks the sector at that location as having been modified by the transaction identified by $trans_id.</p>
<p>This returns nothing.</p>
<p><b>NOTE</b>: Unlike all the other <b>_entries()</b> methods, there are several cases where &quot;$trans_id != $self-&gt;trans_id&quot; for this method.</p> <h3>reindex_entry( $old_loc, $new_loc )</h3>
<p>This takes two locations (old and new, respectively). If a location that has been modified by this transaction is subsequently reindexed due to a bucketlist overflowing, then the entries hash needs to be made aware of this change.</p>
<p>This returns nothing.</p> <h3><b>clear_entries()</b></h3>
<p>This takes no arguments. It will clear the entries list for the running transaction.</p>
<p>This returns nothing.</p> <h3><b>_write_file_header()</b></h3>
<p>This writes the file header for a new file. This will write the various settings that set how the file is interpreted.</p> <h3><b>_read_file_header()</b></h3>
<p>This reads the file header from an existing file. This will read the various settings that set how the file is interpreted.</p> <h3>_apply_digest( @stuff )</h3>
<p>This will apply the digest method (default to Digest::MD5::md5) to the arguments passed in and return the result.</p> <h3>_add_free_blist_sector( $offset, $size )</h3> <h3>_add_free_data_sector( $offset, $size )</h3> <h3>_add_free_index_sector( $offset, $size )</h3>
<p>These methods are all wrappers around <b>_add_free_sector()</b>, providing the proper chain offset ($multiple) for the sector type.</p> <h3>_add_free_sector( $multiple, $offset, $size )</h3>
<p><b>_add_free_sector()</b> takes the offset into the chains location, the offset of the sector, and the size of that sector. It will mark the sector as a free sector and put it into the list of sectors that are free of this type for use later.</p>
<p>This returns nothing.</p>
<p><b>NOTE</b>: $size is unused?</p> <h3>_request_blist_sector( $size )</h3> <h3>_request_data_sector( $size )</h3> <h3>_request_index_sector( $size )</h3>
<p>These methods are all wrappers around <b>_request_sector()</b>, providing the proper chain offset ($multiple) for the sector type.</p> <h3>_request_sector( $multiple $size )</h3>
<p>This takes the offset into the chains location and the size of that sector.</p>
<p>This returns the object with the sector. If there is an available free sector of that type, then it will be reused. If there isn't one, then a new one will be allocated.</p> <h3>ACCESSORS</h3>
<p>The following are readonly attributes.</p>
<ul> <li>byte_size</li> <li>hash_size</li> <li>hash_chars</li> <li>num_txns</li> <li>max_buckets</li> <li>blank_md5</li> <li>data_sector_size</li> <li>txn_bitfield_len</li>
</ul>
<p>The following are read/write attributes.</p>
<ul> <li>trans_id / set_trans_id( $new_id )</li> <li>trans_loc / set_trans_loc( $new_loc )</li> <li>chains_loc / set_chains_loc( $new_loc )</li>
</ul> <h3><b>_dump_file()</b></h3>
<p>This method takes no arguments. It's used to print out a textual representation of the DBM::Deep DB file. It assumes the file is not-corrupted.</p>
