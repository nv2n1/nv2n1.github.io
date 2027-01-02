---
title: "MongoDB::Upgrading(3)"
name: "mongodb-upgrading"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongodb-upgrading/"
description: "MongoDB::Upgrading – Deprecations and behavior changes from v1 to v2"
---

<p>MongoDB::Upgrading – Deprecations and behavior changes from v1 to v2</p> <h2>VERSION</h2>
<p>version v2.2.2</p> <h2>DESCRIPTION</h2>
<p>The v2 driver represents an evolutionary rather than revolutionary release, but with enough differences to justify a major version bump.</p>
<p>The most significant change in v2 is a switch away from the embedded BSON encoder/decoder to an external library, BSON and an optional optimization addon, BSON::XS. Many applications will continue to work unmodified, but some may need changes.</p>
<p>This document is intended to help developers update their code to take into account API changes from the v1 driver to the v2 driver.</p> <h2>RATIONALE</h2>
<p>API Changes are never something to do lightly. Changes in the v2 driver were deemed necessary to achieve certain goals, all of which echo themes of the v1 driver release:</p>
<ul> <li>consistency – particularly with regards to Perl &lt;-&gt; BSON data conversion, the v2 driver provides a complete, consistently-designed set of BSON type wrappers, and significantly improved round-trip capabilities.</li> <li>server compatibility – as the MongoDB server deprecates or removes functionality, the driver must be updated to match so that users don't develop apps around features that are going away.</li> <li>portability – the switch to an external library that has both pure-Perl and XS optimized versions allows the MongoDB driver to support environments without a C compiler available.</li>
</ul> <h2>INSTALLATION AND DEPENDENCY CHANGES</h2> <h3>Installing v2 over v1</h3>
<p>Because the v2 driver is pure-Perl capable (see below), its Perl installation directory is different. If upgrading, you need to be sure that the old version doesn't shadow the new one.</p>
<p>That's easy with &quot;cpanm&quot;:</p>

<pre>    cpanm --uninst-shadows MongoDB
</pre>
<p>For the traditional CPAN client, you'll need to configure the &quot;make_install_arg&quot; config argument like this:</p>

<pre>    $ perl -MCPAN -e shell
    cpan&gt; o conf make_install_arg UNINST=1
    cpan&gt; o conf commit
    cpan&gt; install MongoDB
</pre> <h3>BSON library</h3>
<p>The MongoDB driver uses a newer version of the BSON library. Previously, BSON was already required for BSON::Decimal128, so this is a version bump rather than an entirely new dependency.</p> <h3>Minimum Perl version</h3>
<p>The MongoDB driver now requires Perl v5.10.1 or later. This provides better pure-Perl support, several core dependencies, and many fewer bugs involving Unicode and threads. While threads are discouraged, threads under Perl v5.8 were so broken that driver tests were regularly failing.</p> <h3>Pure-perl capable</h3>
<p>The MongoDB driver can now be installed without needing a compiler. If a compiler is detected, additional XS-based dependencies will be added to the prerequisites list for improved performance. You can also specify &quot;PUREPERL_ONLY=1&quot; as a &quot;Makefile.PL&quot; argument to disable compiler detection.</p> <h2>BSON BEHAVIOR CHANGES</h2>
<p>For detailed information on handling MongoDB data types in Perl, see MongoDB::DataTypes. The following sections provide an overview of major changes from past versions.</p> <h3>MongoDB::BSON is removed</h3>
<p>Code that customized behavior by instantiating this class will need to use BSON instead. Options are generally similar, though BSON provides much more flexibility.</p> <h3>New type wrapper classes</h3>
<p>The BSON module provides a complete set of classes mapping to every BSON type. When decoding, these types will be returned for types that don't map by default to Perl types.</p>
<p>Code that uses &quot;ref&quot; to check documents returned from the database for legacy types (e.g. MongoDB::BSON::Regexp) will need to be updated for the new type wrappers.</p> <h3>Legacy type wrappers</h3>
<p>All the legacy type wrappers have been updated to be subclasses of their corresponding BSON library equivalents. For example, MongoDB::BSON::Regexp is a subclass of BSON::Regex. Most of them are empty subclasses -- the BSON-library versions provide the same API -- but some have some additional constructor argument behaviors for backwards compatibility.</p>
<p>The BSON library knows how to encode legacy types, so code that uses legacy types for encoding values should be able to work without modification.</p>
<p>The legacy type wrappers will be removed in a future major version release of the driver.</p> <h3>Default date type decoding</h3>
<p>The legacy driver defaulted to decoding the BSON date type as a DateTime object. Unfortunately, that type is very heavy-weight and slow to construct; it's a poor choice as a default as it inflicts that cost whether or not users ultimately need or want objects of that type.</p>
<p>The previously-deprecated &quot;dt_type&quot; configuration argument has been removed from MongoDB::MongoClient and the default date type of the BSON library is BSON::Time, which is extremely lightweight and provides convenience methods to convert to various popular time classes. It also works well with Time::HiRes for recording datetimes with millisecond precision.</p>
<p>Code that relied on date types being DateTime objects will need to convert via the &quot;as_datetime&quot; method of BSON::Time.</p> <h3>More consistent string/number heuristics</h3>
<p>Depending on their history of use, non-reference Perl scalars may have both string and number representations internally and the MongoDB driver wasn't always clear on how it treated them. Moreover, this treatment could vary slightly by Perl version. The heuristics are now standardized as follows:</p>
<ul> <li>If the value has a valid double representation, it will be encoded to BSON as a double.</li> <li>Otherwise, if the value has a valid integer interpretation, it will be encoded as either Int32 or Int64; the smallest type that the value fits will be used; a value that overflows will error.</li> <li>Otherwise, the value will be encoded as a UTF-8 string.</li>
</ul>
<p>The BSON library provides the &quot;prefer_numeric&quot; attribute to more aggressively coerce number-like strings that don't already have a numeric representation into a numeric form.</p>
<p>This is essentially the same as the legacy heuristic but some edge cases have been made consistent.</p> <h3>Type helper functions</h3>
<p>To make it easy to use type wrappers (and to avoid unintentionally using a deprecated one), the BSON::Types module has a standard set of type helper functions:</p>

<pre>    use BSON::Types ':all';
    $int32    = bson_int32(42);
    $time     = bson_time(); # now
    $ordered  = bson_doc( first =&gt; &quot;John&quot;, last =&gt; &quot;Doe );
</pre> <h2>NON-BSON BEHAVIOR CHANGES</h2> <h3>run_command requires an ordered document</h3>
<p>The MongoDB database uses the first key of the document provided to &quot;run_command&quot; as the name of the command. Due to Perl's hash order randomization, use of a hash reference with more than one key as an argument to &quot;run_command&quot; is not reliable. This restriction is now enforced. The argument must be a BSON::Doc object, a Tie::IxHash object, an array reference with an even number of keys, or a hash reference with a single key.</p> <h2>DEPRECATIONS</h2> <h3>Count method on collections</h3>
<p>The &quot;count&quot; method is deprecated.</p>
<p>The reasons for this change are as follows:</p>
<ul> <li>The performance and correctness characteristics of the &quot;count&quot; method could vary widely depending on whether or not a predicate is used.</li> <li>The &quot;count&quot; method could be incorrect on sharded clusters during document migration between shards.</li>
</ul>
<p>Many users are unaware of these considerations in the use of &quot;count&quot;. As any change to &quot;count&quot; could surprise users with unexpected differences in either performance or correctness, the &quot;count&quot; method has been replaced with two new API methods, which more directly convey performance and correctness expectations:</p>
<ul> <li>&quot;estimated_document_count&quot; takes no predicate; it does not work in transactions; performance is O(1).</li> <li>&quot;count_documents&quot; takes a predicate (even if &quot;empty&quot;, meaning count all documents); in can be used with or without transactions; performance is O(N) in the worst case.</li>
</ul>
<p><b>NOTE</b>: When upgrading from the deprecated &quot;count&quot; method, some legacy operators are not supported and must be replaced:</p>

<pre>    +-------------+--------------------------------+
    | Legacy      | Modern Replacement             |
    +=============+================================+
    | $where      | $expr (Requires MongoDB 3.6+)  |
    +-------------+--------------------------------+
    | $near       | $geoWithin with $center        |
    +-------------+--------------------------------+
    | $nearSphere | $geoWithin with $centerSphere  |
    +-------------+--------------------------------+
</pre> <h3>Authentication</h3>
<p>The MONGODB-CR authentication mechanism was deprecated in MongoDB server 3.6 and removed in MongoDB server 4.0. The Perl driver is deprecating MONGODB-CR, but will not remove it until it no longer supports older servers.</p> <h3>Query options</h3>
<p>The following query options are deprecated:</p>
<ul> <li>maxScan -- deprecated in MongoDB server 4.0</li> <li>modifiers -- the old &quot;$&quot; prefixed modifiers have been replaced with explicit, equivalent options for &quot;find&quot;</li> <li>snapshot -- deprecated in MongoDB server 4.0</li>
</ul> <h3>MD5 checksum for GridFS files</h3>
<p>The &quot;md5&quot; field of GridFS documents is deprecated. Use of a checksum like MD5 has been redundant since MongoDB added write concern and MD5 itself is no longer considered a secure digest function. A future release will remove the use of MD5 entirely. In the meantime, users can disable MD5 digesting with the &quot;disable_md5&quot; option in MongoDB::GridFSBucket.</p>
<p>Users who wish to continue storing a digest are encouraged to compute their own digest using a function of their choice and store it under a user-defined key in the &quot;metadata&quot; field of the file document.</p> <h3>Classes</h3>
<p>These classes are superseded by type wrappers from BSON, as described earlier.</p>
<ul> <li>MongoDB::BSON::Binary</li> <li>MongoDB::BSON::Regexp</li> <li>MongoDB::Code</li> <li>MongoDB::DBRef</li> <li>MongoDB::OID</li> <li>MongoDB::Timestamp</li>
</ul> <h2>REMOVED FEATURES</h2>
<p>Features deprecated in the v1 release have now been removed. Additionally, &quot;MongoDB::BSON&quot; has been removed in favor of BSON, as described earlier.</p> <h3>Configuration options</h3>
<ul> <li>&quot;dt_type&quot;</li> <li>&quot;query_timeout&quot;</li> <li>&quot;sasl&quot;</li> <li>&quot;sasl_mechanism&quot;</li> <li>&quot;timeout&quot;</li> <li>$MongoDB::BSON::char</li> <li>$MongoDB::BSON::looks_like_number</li>
</ul> <h3>Classes</h3>
<ul> <li>&quot;MongoDB::BSON&quot;</li> <li>&quot;MongoDB::GridFS&quot;</li> <li>&quot;MongoDB::GridFS::File&quot;</li>
</ul> <h3>Functions/Methods</h3>
<ul> <li>From &quot;MongoDB&quot; - &quot;force_double&quot;, &quot;force_int&quot;</li> <li>From &quot;MongoDB::BulkWrite&quot; and &quot;MongoDB::BulkWriteView&quot; - &quot;insert&quot;, &quot;update&quot;, &quot;remove&quot;, &quot;remove_one&quot;</li> <li>From &quot;MongoDB::Collection&quot; - &quot;insert&quot;, &quot;batch_insert&quot;, &quot;remove&quot;, &quot;update&quot;, &quot;save&quot;, &quot;query&quot;, &quot;find_and_modify&quot;, &quot;get_collection&quot;, &quot;ensure_index&quot;, &quot;drop_indexes&quot;, &quot;drop_index&quot;, &quot;get_index&quot;, &quot;validate&quot;</li> <li>From &quot;MongoDB::Database&quot; - &quot;eval&quot;, &quot;last_error&quot;, &quot;get_gridfs&quot;</li> <li>From &quot;MongoDB::CommandResult&quot; - &quot;result&quot;</li> <li>From &quot;MongoDB::Cursor&quot; - &quot;slave_okay&quot;, &quot;count&quot;</li>
</ul> <h2>AUTHORS</h2>
<ul> <li>David Golden &lt;david@mongodb.com&gt;</li> <li>Rassi &lt;rassi@mongodb.com&gt;</li> <li>Mike Friedman &lt;friedo@friedo.com&gt;</li> <li>Kristina Chodorow &lt;k.chodorow@gmail.com&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2020 by MongoDB, Inc.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
