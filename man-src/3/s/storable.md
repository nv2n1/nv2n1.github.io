---
title: "Storable(3)"
name: "storable"
section: "3"
letter: "s"
url: "/docs/linux/man/3-storable/"
description: "Storable – persistence for Perl data structures"
---

<p>Storable – persistence for Perl data structures</p> <h2>SYNOPSIS</h2>
<pre><code>    use Storable;
    store \%table, 'file';
    $hashref = retrieve('file');
    use Storable qw(nstore store_fd nstore_fd freeze thaw dclone);
    # Network order
    nstore \%table, 'file';
    $hashref = retrieve('file');        # There is NO nretrieve()
    # Storing to and retrieving from an already opened file
    store_fd \@array, \*STDOUT;
    nstore_fd \%table, \*STDOUT;
    $aryref = fd_retrieve(\*SOCKET);
    $hashref = fd_retrieve(\*SOCKET);
    # Serializing to memory
    $serialized = freeze \%table;
    %table_clone = %{ thaw($serialized) };
    # Deep (recursive) cloning
    $cloneref = dclone($ref);
    # Advisory locking
    use Storable qw(lock_store lock_nstore lock_retrieve)
    lock_store \%table, 'file';
    lock_nstore \%table, 'file';
    $hashref = lock_retrieve('file');</code></pre><h2>DESCRIPTION</h2>
<p>The Storable package brings persistence to your Perl data structures containing SCALAR, ARRAY, HASH or REF objects, i.e. anything that can be conveniently stored to disk and retrieved at a later time.</p>
<p>It can be used in the regular procedural way by calling &quot;store&quot; with a reference to the object to be stored, along with the file name where the image should be written.</p>
<p>The routine returns &quot;undef&quot; for I/O problems or other internal error, a true value otherwise. Serious errors are propagated as a &quot;die&quot; exception.</p>
<p>To retrieve data stored to disk, use &quot;retrieve&quot; with a file name. The objects stored into that file are recreated into memory for you, and a <i>reference</i> to the root object is returned. In case an I/O error occurs while reading, &quot;undef&quot; is returned instead. Other serious errors are propagated via &quot;die&quot;.</p>
<p>Since storage is performed recursively, you might want to stuff references to objects that share a lot of common data into a single array or hash table, and then store that object. That way, when you retrieve back the whole thing, the objects will continue to share what they originally shared.</p>
<p>At the cost of a slight header overhead, you may store to an already opened file descriptor using the &quot;store_fd&quot; routine, and retrieve from a file via &quot;fd_retrieve&quot;. Those names aren't imported by default, so you will have to do that explicitly if you need those routines. The file descriptor you supply must be already opened, for read if you're going to retrieve and for write if you wish to store.</p>

<pre>    store_fd(\%table, *STDOUT) || die &quot;can't store to stdout\n&quot;;
    $hashref = fd_retrieve(*STDIN);
</pre>
<p>You can also store data in network order to allow easy sharing across multiple platforms, or when storing on a socket known to be remotely connected. The routines to call have an initial &quot;n&quot; prefix for <i>network</i>, as in &quot;nstore&quot; and &quot;nstore_fd&quot;. At retrieval time, your data will be correctly restored so you don't have to know whether you're restoring from native or network ordered data. Double values are stored stringified to ensure portability as well, at the slight risk of loosing some precision in the last decimals.</p>
<p>When using &quot;fd_retrieve&quot;, objects are retrieved in sequence, one object (i.e. one recursive tree) per associated &quot;store_fd&quot;.</p>
<p>If you're more from the object-oriented camp, you can inherit from Storable and directly store your objects by invoking &quot;store&quot; as a method. The fact that the root of the to-be-stored tree is a blessed reference (i.e. an object) is special-cased so that the retrieve does not provide a reference to that object but rather the blessed object reference itself. (Otherwise, you'd get a reference to that blessed object).</p> <h2>MEMORY STORE</h2>
<p>The Storable engine can also store data into a Perl scalar instead, to later retrieve them. This is mainly used to freeze a complex structure in some safe compact memory place (where it can possibly be sent to another process via some IPC, since freezing the structure also serializes it in effect). Later on, and maybe somewhere else, you can thaw the Perl scalar out and recreate the original complex structure in memory.</p>
<p>Surprisingly, the routines to be called are named &quot;freeze&quot; and &quot;thaw&quot;. If you wish to send out the frozen scalar to another machine, use &quot;nfreeze&quot; instead to get a portable image.</p>
<p>Note that freezing an object structure and immediately thawing it actually achieves a deep cloning of that structure:</p>

<pre>    dclone(.) = thaw(freeze(.))
</pre>
<p>Storable provides you with a &quot;dclone&quot; interface which does not create that intermediary scalar but instead freezes the structure in some internal memory space and then immediately thaws it out.</p> <h2>ADVISORY LOCKING</h2>
<p>The &quot;lock_store&quot; and &quot;lock_nstore&quot; routine are equivalent to &quot;store&quot; and &quot;nstore&quot;, except that they get an exclusive lock on the file before writing. Likewise, &quot;lock_retrieve&quot; does the same as &quot;retrieve&quot;, but also gets a shared lock on the file before reading.</p>
<p>As with any advisory locking scheme, the protection only works if you systematically use &quot;lock_store&quot; and &quot;lock_retrieve&quot;. If one side of your application uses &quot;store&quot; whilst the other uses &quot;lock_retrieve&quot;, you will get no protection at all.</p>
<p>The internal advisory locking is implemented using Perl's <b>flock()</b> routine. If your system does not support any form of <b>flock()</b>, or if you share your files across NFS, you might wish to use other forms of locking by using modules such as LockFile::Simple which lock a file using a filesystem entry, instead of locking the file descriptor.</p> <h2>SPEED</h2>
<p>The heart of Storable is written in C for decent speed. Extra low-level optimizations have been made when manipulating perl internals, to sacrifice encapsulation for the benefit of greater speed.</p> <h2>CANONICAL REPRESENTATION</h2>
<p>Normally, Storable stores elements of hashes in the order they are stored internally by Perl, i.e. pseudo-randomly. If you set $Storable::canonical to some &quot;TRUE&quot; value, Storable will store hashes with the elements sorted by their key. This allows you to compare data structures by comparing their frozen representations (or even the compressed frozen representations), which can be useful for creating lookup tables for complicated queries.</p>
<p>Canonical order does not imply network order; those are two orthogonal settings.</p> <h2>CODE REFERENCES</h2>
<p>Since Storable version 2.05, CODE references may be serialized with the help of B::Deparse. To enable this feature, set $Storable::Deparse to a true value. To enable deserialization, $Storable::Eval should be set to a true value. Be aware that deserialization is done through &quot;eval&quot;, which is dangerous if the Storable file contains malicious data. You can set $Storable::Eval to a subroutine reference which would be used instead of &quot;eval&quot;. See below for an example using a Safe compartment for deserialization of CODE references.</p>
<p>If $Storable::Deparse and/or $Storable::Eval are set to false values, then the value of $Storable::forgive_me (see below) is respected while serializing and deserializing.</p> <h2>FORWARD COMPATIBILITY</h2>
<p>This release of Storable can be used on a newer version of Perl to serialize data which is not supported by earlier Perls. By default, Storable will attempt to do the right thing, by croak()ing if it encounters data that it cannot deserialize. However, the defaults can be changed as follows:</p>
<dl> 
<dt>utf8 data</dt> 
<dd>Perl 5.6 added support for Unicode characters with code points &gt; 255, and Perl 5.8 has full support for Unicode characters in hash keys. Perl internally encodes strings with these characters using utf8, and Storable serializes them as utf8. By default, if an older version of Perl encounters a utf8 value it cannot represent, it will croak(). To change this behaviour so that Storable deserializes utf8 encoded values as the string of bytes (effectively dropping the <i>is_utf8</i> flag) set $Storable::drop_utf8 to some &quot;TRUE&quot; value. This is a form of data loss, because with $drop_utf8 true, it becomes impossible to tell whether the original data was the Unicode string, or a series of bytes that happen to be valid utf8.</dd> 
<dt>restricted hashes</dt> 
<dd>Perl 5.8 adds support for restricted hashes, which have keys restricted to a given set, and can have values locked to be read only. By default, when Storable encounters a restricted hash on a perl that doesn't support them, it will deserialize it as a normal hash, silently discarding any placeholder keys and leaving the keys and all values unlocked. To make Storable croak() instead, set $Storable::downgrade_restricted to a &quot;FALSE&quot; value. To restore the default set it back to some &quot;TRUE&quot; value. <p>The cperl PERL_PERTURB_KEYS_TOP hash strategy has a known problem with restricted hashes.</p> </dd> 
<dt>huge objects</dt> 
<dd>On 64bit systems some data structures may exceed the 2G (i.e. I32_MAX) limit. On 32bit systems also strings between I32 and U32 (2G-4G). Since Storable 3.00 (not in perl5 core) we are able to store and retrieve these objects, even if perl5 itself is not able to handle them. These are strings longer then 4G, arrays with more then 2G elements and hashes with more then 2G elements. cperl forbids hashes with more than 2G elements, but this fail in cperl then. perl5 itself at least until 5.26 allows it, but cannot iterate over them. Note that creating those objects might cause out of memory exceptions by the operating system before perl has a chance to abort.</dd> 
<dt>files from future versions of Storable</dt> 
<dd>Earlier versions of Storable would immediately croak if they encountered a file with a higher internal version number than the reading Storable knew about. Internal version numbers are increased each time new data types (such as restricted hashes) are added to the vocabulary of the file format. This meant that a newer Storable module had no way of writing a file readable by an older Storable, even if the writer didn't store newer data types. <p>This version of Storable will defer croaking until it encounters a data type in the file that it does not recognize. This means that it will continue to read files generated by newer Storable modules which are careful in what they write out, making it easier to upgrade Storable modules in a mixed environment.</p> <p>The old behaviour of immediate croaking can be re-instated by setting $Storable::accept_future_minor to some &quot;FALSE&quot; value.</p> </dd>
</dl>
<p>All these variables have no effect on a newer Perl which supports the relevant feature.</p> <h2>ERROR REPORTING</h2>
<p>Storable uses the &quot;exception&quot; paradigm, in that it does not try to workaround failures: if something bad happens, an exception is generated from the caller's perspective (see Carp and croak()). Use eval {} to trap those exceptions.</p>
<p>When Storable croaks, it tries to report the error via the logcroak() routine from the &quot;Log::Agent&quot; package, if it is available.</p>
<p>Normal errors are reported by having <b>store()</b> or <b>retrieve()</b> return &quot;undef&quot;. Such errors are usually I/O errors (or truncated stream errors at retrieval).</p>
<p>When Storable throws the &quot;Max. recursion depth with nested structures exceeded&quot; error we are already out of stack space. Unfortunately on some earlier perl versions cleaning up a recursive data structure recurses into the free calls, which will lead to stack overflows in the cleanup. This data structure is not properly cleaned up then, it will only be destroyed during global destruction.</p> <h2>WIZARDS ONLY</h2> <h3>Hooks</h3>
<p>Any class may define hooks that will be called during the serialization and deserialization process on objects that are instances of that class. Those hooks can redefine the way serialization is performed (and therefore, how the symmetrical deserialization should be conducted).</p>
<p>Since we said earlier:</p>

<pre>    dclone(.) = thaw(freeze(.))
</pre>
<p>everything we say about hooks should also hold for deep cloning. However, hooks get to know whether the operation is a mere serialization, or a cloning.</p>
<p>Therefore, when serializing hooks are involved,</p>

<pre>    dclone(.) &lt;&gt; thaw(freeze(.))
</pre>
<p>Well, you could keep them in sync, but there's no guarantee it will always hold on classes somebody else wrote. Besides, there is little to gain in doing so: a serializing hook could keep only one attribute of an object, which is probably not what should happen during a deep cloning of that same object.</p>
<p>Here is the hooking interface:</p>
<dl> 
<dt>&quot;STORABLE_freeze&quot; <i>obj</i>, <i>cloning</i></dt> 
<dd>The serializing hook, called on the object during serialization. It can be inherited, or defined in the class itself, like any other method. <p>Arguments: <i>obj</i> is the object to serialize, <i>cloning</i> is a flag indicating whether we're in a <b>dclone()</b> or a regular serialization via <b>store()</b> or <b>freeze()</b>.</p> <p>Returned value: A LIST &quot;($serialized, $ref1, $ref2, ...)&quot; where $serialized is the serialized form to be used, and the optional $ref1, $ref2, etc... are extra references that you wish to let the Storable engine serialize.</p> <p>At deserialization time, you will be given back the same LIST, but all the extra references will be pointing into the deserialized structure.</p> <p>The <b>first time</b> the hook is hit in a serialization flow, you may have it return an empty list. That will signal the Storable engine to further discard that hook for this class and to therefore revert to the default serialization of the underlying Perl data. The hook will again be normally processed in the next serialization.</p> <p>Unless you know better, serializing hook should always say:</p>  <pre>    sub STORABLE_freeze {
        my ($self, $cloning) = @_;
        return if $cloning;         # Regular default serialization
        ....
    }
    </pre> <p>in order to keep reasonable <b>dclone()</b> semantics.</p> </dd> 
<dt>&quot;STORABLE_thaw&quot; <i>obj</i>, <i>cloning</i>, <i>serialized</i>, ...</dt> 
<dd>The deserializing hook called on the object during deserialization. But wait: if we're deserializing, there's no object yet... right? <p>Wrong: the Storable engine creates an empty one for you. If you know Eiffel, you can view &quot;STORABLE_thaw&quot; as an alternate creation routine.</p> <p>This means the hook can be inherited like any other method, and that <i>obj</i> is your blessed reference for this particular instance.</p> <p>The other arguments should look familiar if you know &quot;STORABLE_freeze&quot;: <i>cloning</i> is true when we're part of a deep clone operation, <i>serialized</i> is the serialized string you returned to the engine in &quot;STORABLE_freeze&quot;, and there may be an optional list of references, in the same order you gave them at serialization time, pointing to the deserialized objects (which have been processed courtesy of the Storable engine).</p> <p>When the Storable engine does not find any &quot;STORABLE_thaw&quot; hook routine, it tries to load the class by requiring the package dynamically (using the blessed package name), and then re-attempts the lookup. If at that time the hook cannot be located, the engine croaks. Note that this mechanism will fail if you define several classes in the same file, but perlmod warned you.</p> <p>It is up to you to use this information to populate <i>obj</i> the way you want.</p> <p>Returned value: none.</p> </dd> 
<dt>&quot;STORABLE_attach&quot; <i>class</i>, <i>cloning</i>, <i>serialized</i></dt> 
<dd>While &quot;STORABLE_freeze&quot; and &quot;STORABLE_thaw&quot; are useful for classes where each instance is independent, this mechanism has difficulty (or is incompatible) with objects that exist as common process-level or system-level resources, such as singleton objects, database pools, caches or memoized objects. <p>The alternative &quot;STORABLE_attach&quot; method provides a solution for these shared objects. Instead of &quot;STORABLE_freeze&quot; --&gt; &quot;STORABLE_thaw&quot;, you implement &quot;STORABLE_freeze&quot; --&gt; &quot;STORABLE_attach&quot; instead.</p> <p>Arguments: <i>class</i> is the class we are attaching to, <i>cloning</i> is a flag indicating whether we're in a <b>dclone()</b> or a regular de-serialization via <b>thaw()</b>, and <i>serialized</i> is the stored string for the resource object.</p> <p>Because these resource objects are considered to be owned by the entire process/system, and not the &quot;property&quot; of whatever is being serialized, no references underneath the object should be included in the serialized string. Thus, in any class that implements &quot;STORABLE_attach&quot;, the &quot;STORABLE_freeze&quot; method cannot return any references, and &quot;Storable&quot; will throw an error if &quot;STORABLE_freeze&quot; tries to return references.</p> <p>All information required to &quot;attach&quot; back to the shared resource object <b>must</b> be contained <b>only</b> in the &quot;STORABLE_freeze&quot; return string. Otherwise, &quot;STORABLE_freeze&quot; behaves as normal for &quot;STORABLE_attach&quot; classes.</p> <p>Because &quot;STORABLE_attach&quot; is passed the class (rather than an object), it also returns the object directly, rather than modifying the passed object.</p> <p>Returned value: object of type &quot;class&quot;</p> </dd>
</dl> <h3>Predicates</h3>
<p>Predicates are not exportable. They must be called by explicitly prefixing them with the Storable package name.</p>
<dl> 
<dt>&quot;Storable::last_op_in_netorder&quot;</dt> 
<dd>The Storable::last_op_in_netorder() predicate will tell you whether network order was used in the last store or retrieve operation. If you don't know how to use this, just forget about it.</dd> 
<dt>&quot;Storable::is_storing&quot;</dt> 
<dd>Returns true if within a store operation (via STORABLE_freeze hook).</dd> 
<dt>&quot;Storable::is_retrieving&quot;</dt> 
<dd>Returns true if within a retrieve operation (via STORABLE_thaw hook).</dd>
</dl> <h3>Recursion</h3>
<p>With hooks comes the ability to recurse back to the Storable engine. Indeed, hooks are regular Perl code, and Storable is convenient when it comes to serializing and deserializing things, so why not use it to handle the serialization string?</p>
<p>There are a few things you need to know, however:</p>
<dl> 
<dt>•</dt> 
<dd>From Storable 3.05 to 3.13 we probed for the stack recursion limit for references, arrays and hashes to a maximal depth of ~1200-35000, otherwise we might fall into a stack-overflow. On JSON::XS this limit is 512 btw. With references not immediately referencing each other there's no such limit yet, so you might fall into such a stack-overflow segfault. <p>This probing and the checks we performed have some limitations:</p> </dd>
</dl> <ul> <li>the stack size at build time might be different at run time, eg. the stack size may have been modified with <b><a href="/docs/linux/man/1-ulimit/">ulimit</a></b>(1). If it's larger at run time Storable may fail the <b>freeze()</b> or <b>thaw()</b> unnecessarily. If it's larger at build time Storable may segmentation fault when processing a deep structure at run time.</li> <li>the stack size might be different in a thread.</li> <li>array and hash recursion limits are checked separately against the same recursion depth, a frozen structure with a large sequence of nested arrays within many nested hashes may exhaust the processor stack without triggering Storable's recursion protection.</li>
</ul> <p>So these now have simple defaults rather than probing at build-time.</p>
<p>You can control the maximum array and hash recursion depths by modifying $Storable::recursion_limit and $Storable::recursion_limit_hash respectively. Either can be set to -1 to prevent any depth checks, though this isn't recommended.</p>
<p>If you want to test what the limits are, the <i>stacksize</i> tool is included in the &quot;Storable&quot; distribution.</p> <ul> <li>You can create endless loops if the things you serialize via <b>freeze()</b> (for instance) point back to the object we're trying to serialize in the hook.</li> <li>Shared references among objects will not stay shared: if we're serializing the list of object [A, C] where both object A and C refer to the SAME object B, and if there is a serializing hook in A that says freeze(B), then when deserializing, we'll get [A', C'] where A' refers to B', but C' refers to D, a deep clone of B'. The topology was not preserved.</li> <li>The maximal stack recursion limit for your system is returned by stack_depth() and stack_depth_hash(). The hash limit is usually half the size of the array and ref limit, as the Perl hash API is not optimal.</li>
</ul>
<p>That's why &quot;STORABLE_freeze&quot; lets you provide a list of references to serialize. The engine guarantees that those will be serialized in the same context as the other objects, and therefore that shared objects will stay shared.</p>
<p>In the above [A, C] example, the &quot;STORABLE_freeze&quot; hook could return:</p>

<pre>    (&quot;something&quot;, $self-&gt;{B})
</pre>
<p>and the B part would be serialized by the engine. In &quot;STORABLE_thaw&quot;, you would get back the reference to the B' object, deserialized for you.</p>
<p>Therefore, recursion should normally be avoided, but is nonetheless supported.</p> <h3>Deep Cloning</h3>
<p>There is a Clone module available on CPAN which implements deep cloning natively, i.e. without freezing to memory and thawing the result. It is aimed to replace Storable's <b>dclone()</b> some day. However, it does not currently support Storable hooks to redefine the way deep cloning is performed.</p> <h2>Storable magic</h2>
<p>Yes, there's a lot of that :-) But more precisely, in UNIX systems there's a utility called &quot;file&quot;, which recognizes data files based on their contents (usually their first few bytes). For this to work, a certain file called <i>magic</i> needs to taught about the <i>signature</i> of the data. Where that configuration file lives depends on the UNIX flavour; often it's something like <i>/usr/share/misc/magic</i> or <i>/etc/magic</i>. Your system administrator needs to do the updating of the <i>magic</i> file. The necessary signature information is output to STDOUT by invoking <b>Storable::show_file_magic()</b>. Note that the GNU implementation of the &quot;file&quot; utility, version 3.38 or later, is expected to contain support for recognising Storable files out-of-the-box, in addition to other kinds of Perl files.</p>
<p>You can also use the following functions to extract the file header information from Storable images:</p>
<dl> 
<dt>$info = Storable::file_magic( $filename )</dt> 
<dd>If the given file is a Storable image return a hash describing it. If the file is readable, but not a Storable image return &quot;undef&quot;. If the file does not exist or is unreadable then croak. <p>The hash returned has the following elements:</p> </dd>
</dl> <dl> 
<dt>&quot;version&quot;</dt> 
<dd>This returns the file format version. It is a string like &quot;2.7&quot;. <p>Note that this version number is not the same as the version number of the Storable module itself. For instance Storable v0.7 create files in format v2.0 and Storable v2.15 create files in format v2.7. The file format version number only increment when additional features that would confuse older versions of the module are added.</p> <p>Files older than v2.0 will have the one of the version numbers &quot;-1&quot;, &quot;0&quot; or &quot;1&quot;. No minor number was used at that time.</p> </dd> 
<dt>&quot;version_nv&quot;</dt> 
<dd>This returns the file format version as number. It is a string like &quot;2.007&quot;. This value is suitable for numeric comparisons. <p>The constant function &quot;Storable::BIN_VERSION_NV&quot; returns a comparable number that represents the highest file version number that this version of Storable fully supports (but see discussion of $Storable::accept_future_minor above). The constant &quot;Storable::BIN_WRITE_VERSION_NV&quot; function returns what file version is written and might be less than &quot;Storable::BIN_VERSION_NV&quot; in some configurations.</p> </dd> 
<dt>&quot;major&quot;, &quot;minor&quot;</dt> 
<dd>This also returns the file format version. If the version is &quot;2.7&quot; then major would be 2 and minor would be 7. The minor element is missing for when major is less than 2.</dd> 
<dt>&quot;hdrsize&quot;</dt> 
<dd>The is the number of bytes that the Storable header occupies.</dd> 
<dt>&quot;netorder&quot;</dt> 
<dd>This is TRUE if the image store data in network order. This means that it was created with <b>nstore()</b> or similar.</dd> 
<dt>&quot;byteorder&quot;</dt> 
<dd>This is only present when &quot;netorder&quot; is FALSE. It is the $Config{byteorder} string of the perl that created this image. It is a string like &quot;1234&quot; (32 bit little endian) or &quot;87654321&quot; (64 bit big endian). This must match the current perl for the image to be readable by Storable.</dd> 
<dt>&quot;intsize&quot;, &quot;longsize&quot;, &quot;ptrsize&quot;, &quot;nvsize&quot;</dt> 
<dd>These are only present when &quot;netorder&quot; is FALSE. These are the sizes of various C datatypes of the perl that created this image. These must match the current perl for the image to be readable by Storable. <p>The &quot;nvsize&quot; element is only present for file format v2.2 and higher.</p> </dd> 
<dt>&quot;file&quot;</dt> 
<dd>The name of the file.</dd>
</dl> 
<dl> 
<dt>$info = Storable::read_magic( $buffer )</dt> 
 
<dt>$info = Storable::read_magic( $buffer, $must_be_file )</dt> 
<dd>The $buffer should be a Storable image or the first few bytes of it. If $buffer starts with a Storable header, then a hash describing the image is returned, otherwise &quot;undef&quot; is returned. <p>The hash has the same structure as the one returned by <b>Storable::file_magic()</b>. The &quot;file&quot; element is true if the image is a file image.</p> <p>If the $must_be_file argument is provided and is TRUE, then return &quot;undef&quot; unless the image looks like it belongs to a file dump.</p> <p>The maximum size of a Storable header is currently 21 bytes. If the provided $buffer is only the first part of a Storable image it should at least be this long to ensure that <b>read_magic()</b> will recognize it as such.</p> </dd>
</dl> <h2>EXAMPLES</h2>
<p>Here are some code samples showing a possible usage of Storable:</p>

<pre>    use Storable qw(store retrieve freeze thaw dclone);
    %color = ('Blue' =&gt; 0.1, 'Red' =&gt; 0.8, 'Black' =&gt; 0, 'White' =&gt; 1);
    store(\%color, 'mycolors') or die &quot;Can't store %a in mycolors!\n&quot;;
    $colref = retrieve('mycolors');
    die &quot;Unable to retrieve from mycolors!\n&quot; unless defined $colref;
    printf &quot;Blue is still %lf\n&quot;, $colref-&gt;{'Blue'};
    $colref2 = dclone(\%color);
    $str = freeze(\%color);
    printf &quot;Serialization of %%color is %d bytes long.\n&quot;, length($str);
    $colref3 = thaw($str);
</pre>
<p>which prints (on my machine):</p>

<pre>    Blue is still 0.100000
    Serialization of %color is 102 bytes long.
</pre>
<p>Serialization of CODE references and deserialization in a safe compartment:</p>

<pre>    use Storable qw(freeze thaw);
    use Safe;
    use strict;
    my $safe = Safe-&gt;new;
            # because of opcodes used in &quot;use strict&quot;:
    $safe-&gt;permit(qw(:default require));
    local $Storable::Deparse = 1;
    local $Storable::Eval = sub { $safe-&gt;reval($_[0]) };
    my $serialized = freeze(sub { 42 });
    my $code = thaw($serialized);
    $code-&gt;() == 42;
</pre> <h2>SECURITY WARNING</h2>
<p><b>Do not accept Storable documents from untrusted sources!</b> There is <b>no</b> way to configure Storable so that it can be used safely to process untrusted data. While there <i>are</i> various options that can be used to mitigate specific security issues these options do <i>not</i> comprise a complete safety net for the user, and processing untrusted data may result in segmentation faults, remote code execution, or privilege escalation. The following lists some known features which represent security issues that should be considered by users of this module.</p>
<p>Most obviously, the optional (off by default) CODE reference serialization feature allows transfer of code to the deserializing process. Furthermore, any serialized object will cause Storable to helpfully load the module corresponding to the class of the object in the deserializing module. For manipulated module names, this can load almost arbitrary code. Finally, the deserialized object's destructors will be invoked when the objects get destroyed in the deserializing process. Maliciously crafted Storable documents may put such objects in the value of a hash key that is overridden by another key/value pair in the same hash, thus causing immediate destructor execution.</p>
<p>To disable blessing objects while thawing/retrieving remove the flag &quot;BLESS_OK&quot; = 2 from $Storable::flags or set the 2nd argument for thaw/retrieve to 0.</p>
<p>To disable tieing data while thawing/retrieving remove the flag &quot;TIE_OK&quot; = 4 from $Storable::flags or set the 2nd argument for thaw/retrieve to 0.</p>
<p>With the default setting of $Storable::flags = 6, creating or destroying random objects, even renamed objects can be controlled by an attacker. See CVE-2015-1592 and its metasploit module.</p>
<p>If your application requires accepting data from untrusted sources, you are best off with a less powerful and more-likely safe serialization format and implementation. If your data is sufficiently simple, Cpanel::JSON::XS or Data::MessagePack are fine alternatives. For more complex data structures containing various Perl specific data types like regular expressions or aliased data Sereal is the best alternative and offers maximum interoperability. Note that Sereal is unsafe by default, but you can configure the encoder and decoder to mitigate any security issues.</p> <h2>WARNING</h2>
<p>If you're using references as keys within your hash tables, you're bound to be disappointed when retrieving your data. Indeed, Perl stringifies references used as hash table keys. If you later wish to access the items via another reference stringification (i.e. using the same reference that was used for the key originally to record the value into the hash table), it will work because both references stringify to the same string.</p>
<p>It won't work across a sequence of &quot;store&quot; and &quot;retrieve&quot; operations, however, because the addresses in the retrieved objects, which are part of the stringified references, will probably differ from the original addresses. The topology of your structure is preserved, but not hidden semantics like those.</p>
<p>On platforms where it matters, be sure to call binmode() on the descriptors that you pass to Storable functions.</p>
<p>Storing data canonically that contains large hashes can be significantly slower than storing the same data normally, as temporary arrays to hold the keys for each hash have to be allocated, populated, sorted and freed. Some tests have shown a halving of the speed of storing -- the exact penalty will depend on the complexity of your data. There is no slowdown on retrieval.</p> <h2>REGULAR EXPRESSIONS</h2>
<p>Storable now has experimental support for storing regular expressions, but there are significant limitations:</p>
<ul> <li>perl 5.8 or later is required.</li> <li>regular expressions with code blocks, ie &quot;/(?{ ... })/&quot; or &quot;/(??{ ... })/&quot; will throw an exception when thawed.</li> <li>regular expression syntax and flags have changed over the history of perl, so a regular expression that you freeze in one version of perl may fail to thaw or behave differently in another version of perl.</li> <li>depending on the version of perl, regular expressions can change in behaviour depending on the context, but later perls will bake that behaviour into the regexp.</li>
</ul>
<p>Storable will throw an exception if a frozen regular expression cannot be thawed.</p> <h2>BUGS</h2>
<p>You can't store GLOB, FORMLINE, etc.... If you can define semantics for those operations, feel free to enhance Storable so that it can deal with them.</p>
<p>The store functions will &quot;croak&quot; if they run into such references unless you set $Storable::forgive_me to some &quot;TRUE&quot; value. In that case, the fatal message is converted to a warning and some meaningless string is stored instead.</p>
<p>Setting $Storable::canonical may not yield frozen strings that compare equal due to possible stringification of numbers. When the string version of a scalar exists, it is the form stored; therefore, if you happen to use your numbers as strings between two freezing operations on the same data structures, you will get different results.</p>
<p>When storing doubles in network order, their value is stored as text. However, you should also not expect non-numeric floating-point values such as infinity and &quot;not a number&quot; to pass successfully through a <b>nstore()</b>/<b>retrieve()</b> pair.</p>
<p>As Storable neither knows nor cares about character sets (although it does know that characters may be more than eight bits wide), any difference in the interpretation of character codes between a host and a target system is your problem. In particular, if host and target use different code points to represent the characters used in the text representation of floating-point numbers, you will not be able be able to exchange floating-point data, even with <b>nstore()</b>.</p>
<p>&quot;Storable::drop_utf8&quot; is a blunt tool. There is no facility either to return <b>all</b> strings as utf8 sequences, or to attempt to convert utf8 data back to 8 bit and croak() if the conversion fails.</p>
<p>Prior to Storable 2.01, no distinction was made between signed and unsigned integers on storing. By default Storable prefers to store a scalars string representation (if it has one) so this would only cause problems when storing large unsigned integers that had never been converted to string or floating point. In other words values that had been generated by integer operations such as logic ops and then not used in any string or arithmetic context before storing.</p> <h3>64 bit data in perl 5.6.0 and 5.6.1</h3>
<p>This section only applies to you if you have existing data written out by Storable 2.02 or earlier on perl 5.6.0 or 5.6.1 on Unix or Linux which has been configured with 64 bit integer support (not the default) If you got a precompiled perl, rather than running Configure to build your own perl from source, then it almost certainly does not affect you, and you can stop reading now (unless you're curious). If you're using perl on Windows it does not affect you.</p>
<p>Storable writes a file header which contains the sizes of various C language types for the C compiler that built Storable (when not writing in network order), and will refuse to load files written by a Storable not on the same (or compatible) architecture. This check and a check on machine byteorder is needed because the size of various fields in the file are given by the sizes of the C language types, and so files written on different architectures are incompatible. This is done for increased speed. (When writing in network order, all fields are written out as standard lengths, which allows full interworking, but takes longer to read and write)</p>
<p>Perl 5.6.x introduced the ability to optional configure the perl interpreter to use C's &quot;long long&quot; type to allow scalars to store 64 bit integers on 32 bit systems. However, due to the way the Perl configuration system generated the C configuration files on non-Windows platforms, and the way Storable generates its header, nothing in the Storable file header reflected whether the perl writing was using 32 or 64 bit integers, despite the fact that Storable was storing some data differently in the file. Hence Storable running on perl with 64 bit integers will read the header from a file written by a 32 bit perl, not realise that the data is actually in a subtly incompatible format, and then go horribly wrong (possibly crashing) if it encountered a stored integer. This is a design failure.</p>
<p>Storable has now been changed to write out and read in a file header with information about the size of integers. It's impossible to detect whether an old file being read in was written with 32 or 64 bit integers (they have the same header) so it's impossible to automatically switch to a correct backwards compatibility mode. Hence this Storable defaults to the new, correct behaviour.</p>
<p>What this means is that if you have data written by Storable 1.x running on perl 5.6.0 or 5.6.1 configured with 64 bit integers on Unix or Linux then by default this Storable will refuse to read it, giving the error <i>Byte order is not compatible</i>. If you have such data then you should set $Storable::interwork_56_64bit to a true value to make this Storable read and write files with the old header. You should also migrate your data, or any older perl you are communicating with, to this current version of Storable.</p>
<p>If you don't have data written with specific configuration of perl described above, then you do not and should not do anything. Don't set the flag - not only will Storable on an identically configured perl refuse to load them, but Storable a differently configured perl will load them believing them to be correct for it, and then may well fail or crash part way through reading them.</p> <h2>CREDITS</h2>
<p>Thank you to (in chronological order):</p>

<pre>    Jarkko Hietaniemi &lt;jhi@iki.fi&gt;
    Ulrich Pfeifer &lt;pfeifer@charly.informatik.uni-dortmund.de&gt;
    Benjamin A. Holzman &lt;bholzman@earthlink.net&gt;
    Andrew Ford &lt;A.Ford@ford-mason.co.uk&gt;
    Gisle Aas &lt;gisle@aas.no&gt;
    Jeff Gresham &lt;gresham_jeffrey@jpmorgan.com&gt;
    Murray Nesbitt &lt;murray@activestate.com&gt;
    Marc Lehmann &lt;pcg@opengroup.org&gt;
    Justin Banks &lt;justinb@wamnet.com&gt;
    Jarkko Hietaniemi &lt;jhi@iki.fi&gt; (AGAIN, as perl 5.7.0 Pumpkin!)
    Salvador Ortiz Garcia &lt;sog@msg.com.mx&gt;
    Dominic Dunlop &lt;domo@computer.org&gt;
    Erik Haugan &lt;erik@solbors.no&gt;
    Benjamin A. Holzman &lt;ben.holzman@grantstreet.com&gt;
    Reini Urban &lt;rurban@cpan.org&gt;
    Todd Rinaldo &lt;toddr@cpanel.net&gt;
    Aaron Crane &lt;arc@cpan.org&gt;
</pre>
<p>for their bug reports, suggestions and contributions.</p>
<p>Benjamin Holzman contributed the tied variable support, Andrew Ford contributed the canonical order for hashes, and Gisle Aas fixed a few misunderstandings of mine regarding the perl internals, and optimized the emission of &quot;tags&quot; in the output streams by simply counting the objects instead of tagging them (leading to a binary incompatibility for the Storable image starting at version 0.6--older images are, of course, still properly understood). Murray Nesbitt made Storable thread-safe. Marc Lehmann added overloading and references to tied items support. Benjamin Holzman added a performance improvement for overloaded classes; thanks to Grant Street Group for footing the bill. Reini Urban took over maintenance from p5p, and added security fixes and huge object support.</p> <h2>AUTHOR</h2>
<p>Storable was written by Raphael Manfredi <i>&lt;Raphael_Manfredi@pobox.com&gt;</i> Maintenance is now done by cperl &lt;http://perl11.org/cperl&gt;</p>
<p>Please e-mail us with problems, bug fixes, comments and complaints, although if you have compliments you should send them to Raphael. Please don't e-mail Raphael with problems, as he no longer works on Storable, and your message will be delayed while he forwards it to us.</p> <h2>SEE ALSO</h2>
<p>Clone.</p>
