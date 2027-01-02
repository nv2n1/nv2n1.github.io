---
title: "DBM::Deep::Engine(3)"
name: "dbm-deep-engine"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbm-deep-engine/"
description: "DBM::Deep::Engine – mediate mapping between DBM::Deep objects and storage medium"
---

<p>DBM::Deep::Engine – mediate mapping between DBM::Deep objects and storage medium</p> <h2>PURPOSE</h2>
<p>This is an internal-use-only object for DBM::Deep. It mediates the low-level mapping between the DBM::Deep objects and the storage medium.</p>
<p>The purpose of this documentation is to provide low-level documentation for developers. It is <b>not</b> intended to be used by the general public. This documentation and what it documents can and will change without notice.</p> <h2>OVERVIEW</h2>
<p>The engine exposes an API to the DBM::Deep objects (DBM::Deep, DBM::Deep::Array, and DBM::Deep::Hash) for their use to access the actual stored values. This API is the following:</p>
<ul> <li>new</li> <li>read_value</li> <li>get_classname</li> <li>make_reference</li> <li>key_exists</li> <li>delete_key</li> <li>write_value</li> <li>get_next_key</li> <li>setup</li> <li>clear</li> <li>begin_work</li> <li>commit</li> <li>rollback</li> <li>lock_exclusive</li> <li>lock_shared</li> <li>unlock</li>
</ul>
<p>They are explained in their own sections below. These methods, in turn, may provide some bounds-checking, but primarily act to instantiate objects in the Engine::Sector::* hierarchy and dispatch to them.</p> <h2>TRANSACTIONS</h2>
<p>Transactions in DBM::Deep are implemented using a variant of MVCC. This attempts to keep the amount of actual work done against the file low while still providing Atomicity, Consistency, and Isolation. Durability, unfortunately, cannot be done with only one file.</p> <h3>STALENESS</h3>
<p>If another process uses a transaction slot and writes stuff to it, then terminates, the data that process wrote is still within the file. In order to address this, there is also a transaction staleness counter associated within every write. Each time a transaction is started, that process increments that transaction's staleness counter. If, when it reads a value, the staleness counters aren't identical, DBM::Deep will consider the value on disk to be stale and discard it.</p> <h3>DURABILITY</h3>
<p>The fourth leg of ACID is Durability, the guarantee that when a commit returns, the data will be there the next time you read from it. This should be regardless of any crashes or powerdowns in between the commit and subsequent read. DBM::Deep does provide that guarantee; once the commit returns, all of the data has been transferred from the transaction shadow to the HEAD. The issue arises with partial commits - a commit that is interrupted in some fashion. In keeping with DBM::Deep's &quot;tradition&quot; of very light error-checking and non-existent error-handling, there is no way to recover from a partial commit. (This is probably a failure in Consistency as well as Durability.)</p>
<p>Other DBMSes use transaction logs (a separate file, generally) to achieve Durability. As DBM::Deep is a single-file, we would have to do something similar to what SQLite and BDB do in terms of committing using synchronized writes. To do this, we would have to use a much higher RAM footprint and some serious programming that makes my head hurt just to think about it.</p> <h2>METHODS</h2> <h3>read_value( $obj, $key )</h3>
<p>This takes an object that provides <b>_base_offset()</b> and a string. It returns the value stored in the corresponding Sector::Value's data section.</p> <h3>get_classname( $obj )</h3>
<p>This takes an object that provides <b>_base_offset()</b> and returns the classname (if any) associated with it.</p>
<p>It delegates to <b>Sector::Reference::get_classname()</b> for the heavy lifting.</p>
<p>It performs a staleness check.</p> <h3>make_reference( $obj, $old_key, $new_key )</h3>
<p>This takes an object that provides <b>_base_offset()</b> and two strings. The strings correspond to the old key and new key, respectively. This operation is equivalent to (given &quot;$db-&gt;{foo} = [];&quot;) &quot;$db-&gt;{bar} = $db-&gt;{foo}&quot;.</p>
<p>This returns nothing.</p> <h3>key_exists( $obj, $key )</h3>
<p>This takes an object that provides <b>_base_offset()</b> and a string for the key to be checked. This returns 1 for true and &quot;&quot; for false.</p> <h3>delete_key( $obj, $key )</h3>
<p>This takes an object that provides <b>_base_offset()</b> and a string for the key to be deleted. This returns the result of the Sector::Reference <b>delete_key()</b> method.</p> <h3>write_value( $obj, $key, $value )</h3>
<p>This takes an object that provides <b>_base_offset()</b>, a string for the key, and a value. This value can be anything storable within DBM::Deep.</p>
<p>This returns 1 upon success.</p> <h3>setup( $obj )</h3>
<p>This takes an object that provides <b>_base_offset()</b>. It will do everything needed in order to properly initialize all values for necessary functioning. If this is called upon an already initialized object, this will also reset the inode.</p>
<p>This returns 1.</p> <h3>begin_work( $obj )</h3>
<p>This takes an object that provides <b>_base_offset()</b>. It will set up all necessary bookkeeping in order to run all work within a transaction.</p>
<p>If $obj is already within a transaction, an error will be thrown. If there are no more available transactions, an error will be thrown.</p>
<p>This returns undef.</p> <h3>rollback( $obj )</h3>
<p>This takes an object that provides <b>_base_offset()</b>. It will revert all actions taken within the running transaction.</p>
<p>If $obj is not within a transaction, an error will be thrown.</p>
<p>This returns 1.</p> <h3>commit( $obj )</h3>
<p>This takes an object that provides <b>_base_offset()</b>. It will apply all actions taken within the transaction to the HEAD.</p>
<p>If $obj is not within a transaction, an error will be thrown.</p>
<p>This returns 1.</p> <h3>get_next_key( $obj, $prev_key )</h3>
<p>This takes an object that provides <b>_base_offset()</b> and an optional string representing the prior key returned via a prior invocation of this method.</p>
<p>This method delegates to &quot;DBM::Deep::Iterator-&gt;get_next_key()&quot;.</p> <h3><b>lock_exclusive()</b></h3>
<p>This takes an object that provides <b>_base_offset()</b>. It will guarantee that the storage has taken precautions to be safe for a write.</p>
<p>This returns nothing.</p> <h3><b>lock_shared()</b></h3>
<p>This takes an object that provides <b>_base_offset()</b>. It will guarantee that the storage has taken precautions to be safe for a read.</p>
<p>This returns nothing.</p> <h3><b>unlock()</b></h3>
<p>This takes an object that provides <b>_base_offset()</b>. It will guarantee that the storage has released the most recently-taken lock.</p>
<p>This returns nothing.</p> <h2>INTERNAL METHODS</h2>
<p>The following methods are internal-use-only to DBM::Deep::Engine and its child classes.</p> <h3><b>flush()</b></h3>
<p>This takes no arguments. It will do everything necessary to flush all things to disk. This is usually called during <b>unlock()</b> and <b>setup()</b>.</p>
<p>This returns nothing.</p> <h3>load_sector( $loc )</h3>
<p>This takes an id/location/offset and loads the sector based on the engine's defined sector type.</p> <h3>clear( $obj )</h3>
<p>This takes an object that provides <b>_base_offset()</b> and deletes all its elements, returning nothing.</p> <h3>cache / clear_cache</h3>
<p>This is the cache of loaded Reference sectors.</p> <h3>supports( $option )</h3>
<p>This returns a boolean depending on if this instance of DBM::Dep supports that feature. $option can be one of:</p>
<ul> <li>transactions</li> <li>singletons</li>
</ul>
<p>Any other value will return false.</p> <h2>ACCESSORS</h2>
<p>The following are readonly attributes.</p>
<ul> <li>storage</li> <li>sector_type</li> <li>iterator_class</li>
</ul>
